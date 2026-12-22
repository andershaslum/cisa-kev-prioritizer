#!/usr/bin/env python3

import argparse
import sys
import os
import re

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
        print(f"Loaded {len(cves)} unique CVE(s):")
        for cve in sorted(cves):
            print(cve)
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
