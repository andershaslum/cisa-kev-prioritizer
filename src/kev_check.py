#!/usr/bin/env python3

import argparse
import sys
import os
import re
import urllib.request
import urllib.error
import json

def check_environment():
    """Verify the Python environment meets project requirements."""
    if sys.version_info < (3, 10):
        print("Error: This tool requires Python 3.10 or higher.", file=sys.stderr)
        sys.exit(1)

def load_cves_from_file(file_path):
    """Reads and parses CVE IDs from a local file."""
    cve_pattern = re.compile(r"^CVE-\d{4}-\d{4,}$", re.IGNORECASE)
    cves = set()

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                cve = line.upper()
                if cve_pattern.match(cve):
                    cves.add(cve)
                else:
                    print(f"Warning: Skipping invalid CVE ID format: '{line}'", file=sys.stderr)
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.", file=sys.stderr)
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied accessing '{file_path}'.", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)

    if not cves:
        print(f"Error: No valid CVE IDs found in '{file_path}'.", file=sys.stderr)
        sys.exit(1)

    return cves

def fetch_kev_catalog():
    """Downloads and returns the CISA KEV JSON catalog."""
    url = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.load(response)
            return {item['cveID']: item for item in data.get('vulnerabilities', [])}
    except urllib.error.URLError as e:
        print(f"Error: Failed to connect to CISA KEV catalog: {e}", file=sys.stderr)
        sys.exit(1)
    except (json.JSONDecodeError, KeyError) as e:
        print(f"Error: Failed to parse CISA KEV catalog: {e}", file=sys.stderr)
        sys.exit(1)

def match_cves(local_cves, kev_data):
    """Matches local CVEs against the KEV catalog and prints results."""
    found = False
    for cve in sorted(local_cves):
        if cve in kev_data:
            found = True
            kev_entry = kev_data[cve]
            print(f"MATCH: {cve}")
            print(f"  Project: {kev_entry.get('vendorProject')}")
            print(f"  Product: {kev_entry.get('product')}")
            print(f"  Vulnerability Name: {kev_entry.get('vulnerabilityName')}")
            print(f"  Date Added: {kev_entry.get('dateAdded')}")
            print(f"  Due Date: {kev_entry.get('dueDate')}")
            print(f"  Required Action: {kev_entry.get('requiredAction')}")
            print("-" * 20)
    
    if not found:
        print("No matches found in the CISA KEV catalog.")

def main():

    """Main CLI entry point."""
    check_environment()

    parser = argparse.ArgumentParser(
        description="Prioritize vulnerabilities against CISA KEV catalog."
    )
    parser.add_argument(
        "--version",
        action="version",
        version="v0.1.0"
    )
    parser.add_argument(
        "--file",
        help="Path to the local CVE file for processing."
    )

    args = parser.parse_args()

    if args.file:
        cves = load_cves_from_file(args.file)
        print("Fetching CISA KEV catalog...")
        kev_data = fetch_kev_catalog()
        match_cves(cves, kev_data)
    else:
        # Keep existing behavior if needed or handle as an error if file is required
        print("Error: The --file argument is required.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)
