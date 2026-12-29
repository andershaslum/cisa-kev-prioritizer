#!/usr/bin/env python3

import argparse
import sys
import os
import re
import urllib.request
import urllib.error
import json
import csv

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
    # Allow only HTTPS to prevent unexpected schemes such as file:// (B310).
    if not url.startswith("https://"):
        print("Error: Only HTTPS URLs are allowed.", file=sys.stderr)
        sys.exit(1)
    try:
        with urllib.request.urlopen(url, timeout=10) as response:  # nosec B310
            data = json.load(response)
            return {item['cveID']: item for item in data.get('vulnerabilities', [])}
    except urllib.error.URLError as e:
        print(f"Error: Failed to connect to CISA KEV catalog: {e}", file=sys.stderr)
        sys.exit(1)
    except (json.JSONDecodeError, KeyError) as e:
        print(f"Error: Failed to parse CISA KEV catalog: {e}", file=sys.stderr)
        sys.exit(1)

def export_results(matched_data, output_path):
    """Exports matched results to a CSV or TXT file."""
    ext = os.path.splitext(output_path)[1].lower()
    
    try:
        if ext == '.csv':
            with open(output_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=['cveID', 'vendor', 'product', 'dueDate', 'requiredAction'])
                writer.writeheader()
                for item in matched_data:
                    writer.writerow({
                        'cveID': item['cveID'],
                        'vendor': item['vendorProject'],
                        'product': item['product'],
                        'dueDate': item['dueDate'],
                        'requiredAction': item['requiredAction']
                    })
        elif ext == '.txt':
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"{'CVE ID':<15} | {'Vendor':<12} | {'Product':<12} | {'Due Date':<12} | {'Required Action'}\n")
                f.write("-" * 80 + "\n")
                for item in matched_data:
                    f.write(f"{item['cveID']:<15} | {item['vendorProject'][:20]:<10} | {item['product'][:20]:<10} | {item['dueDate']:<12} | {item['requiredAction']}\n")
        else:
            print(f"Error: Unsupported file extension '{ext}'. Use .csv or .txt.", file=sys.stderr)
            sys.exit(1)
    except (IOError, PermissionError) as e:
        print(f"Error: Failed to write to '{output_path}': {e}", file=sys.stderr)
        sys.exit(1)
    print(f"Results successfully saved to {output_path}")

def match_cves(local_cves, kev_data, output_file=None):
    """Matches local CVEs against the KEV catalog, sorts them, and displays/exports results."""
    matches = []
    for cve in local_cves:
        if cve in kev_data:
            matches.append(kev_data[cve])
    
    # Sort by dueDate ascending
    matches.sort(key=lambda x: x['dueDate'])
    
    # Print table to terminal
    print(f"{'CVE ID':<15} | {'Vendor':<6} | {'Product':<7} | {'Due Date':<12} | {'Required Action'}")
    print("-" * 80)
    for item in matches:
        print(f"{item['cveID']:<15} | {item.get('vendorProject', '')[:10]} | {item.get('product', '')[:10]:<10} | {item['dueDate']:<12} | {item['requiredAction'][:30]}")
    
    print(f"\nSummary: Scanned {len(local_cves)} unique CVEs, found {len(matches)} active KEV matches.")
    
    if output_file:
        export_results(matches, output_file)
        sys.exit(0)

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
    parser.add_argument(
        "-o", "--output",
        help="Path to save the prioritized results (supports .csv or .txt)."
    )

    args = parser.parse_args()

    if args.file:
        cves = load_cves_from_file(args.file)
        print("Fetching CISA KEV catalog...")
        kev_data = fetch_kev_catalog()
        match_cves(cves, kev_data, args.output)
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
