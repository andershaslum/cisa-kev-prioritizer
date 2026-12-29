# CISA KEV Vulnerability Prioritizer

A lightweight command-line tool that compares a local list of CVE IDs against the official CISA Known Exploited Vulnerabilities (KEV) catalog, so IT administrators, security analysts, and students can see which vulnerabilities to patch first. It only filters local data; it does not scan networks or modify systems.

## Features

- Reads CVE IDs from a local text file (one ID per line).
- Validates, uppercases, and deduplicates CVE IDs (`CVE-YYYY-NNNN` or longer numeric suffix); invalid lines are skipped with a warning.
- Fetches the official CISA KEV catalog JSON over HTTPS with a 10-second timeout.
- Matches local CVEs against KEV entries and sorts matches by `dueDate` (earliest first).
- Prints a prioritized table and a summary of unique CVEs scanned and KEV matches found.
- Optionally exports results to `.csv` or `.txt`.
- Reports errors clearly on stderr and exits with status code `1` on failure.

## Workflow

```mermaid
flowchart TD
    A["CLI args<br/>(--file, -o/--output, --version)"] --> B["Read and validate local CVE file"]
    B --> C["Fetch CISA KEV JSON"]
    C --> D["Match and sort by dueDate"]
    D --> E["Print terminal summary"]
    E --> F{"Export requested?"}
    F -- "Yes (-o/--output)" --> G["Export to CSV/TXT"]
    F -- "No" --> H["Done"]
    G --> H
```

## Requirements & Installation

- Python 3.10 or higher
- Python standard library only (no third-party packages)

```bash
git clone https://github.com/andershaslum/cisa-kev-prioritizer.git
cd cisa-kev-prioritizer
```

## Usage

Run the tool against the included sample file:

```bash
python3 src/kev_check.py --file data/sample_cves.txt
```

Export the prioritized matches to CSV or TXT:

```bash
python3 src/kev_check.py --file data/sample_cves.txt -o prioritized.csv
python3 src/kev_check.py --file data/sample_cves.txt --output prioritized.txt
```

Show the version or help:

```bash
python3 src/kev_check.py --version
python3 src/kev_check.py --help
```

### CLI flags

| Flag | Description |
| --- | --- |
| `--file PATH` | Path to the local CVE file to process. Required at runtime; if omitted, the tool prints an error and exits with code `1`. |
| `-o PATH`, `--output PATH` | Optional path for exporting matched results. The format is chosen from the file extension: `.csv` or `.txt` (case-insensitive). Any other extension causes an error and exit code `1`. |
| `--version` | Prints the version string `v0.1.0` and exits. |
| `-h`, `--help` | Prints the help message and exits. |

### Output formats

- **Terminal:** Prints a table of matched CVEs (CVE ID, Vendor, Product, Due Date, Required Action) followed by `Summary: Scanned <N> unique CVEs, found <M> active KEV matches.` Vendor/product are truncated to 10 characters and required action to 30 characters.
- **CSV (`.csv`):** Writes a header and rows with columns `cveID`, `vendor`, `product`, `dueDate`, `requiredAction`.
- **TXT (`.txt`):** Writes a fixed-width pipe-delimited table with the same five columns; vendor and product are truncated to 20 characters.

When an output file is used, the tool prints `Results successfully saved to <path>` after exporting.

### Error handling

- Python older than 3.10: `Error: This tool requires Python 3.10 or higher.` and exit `1`.
- Missing `--file`: `Error: The --file argument is required.` and exit `1`.
- Missing or unreadable file: `Error: File '<path>' not found.`, `Error: Permission denied accessing '<path>'.`, or `Error reading file: ...` and exit `1`.
- Invalid lines: `Warning: Skipping invalid CVE ID format: '<line>'` on stderr, then continues. If no valid CVE IDs remain: `Error: No valid CVE IDs found in '<path>'.` and exit `1`.
- Network or JSON failure: `Error: Failed to connect to CISA KEV catalog: ...` or `Error: Failed to parse CISA KEV catalog: ...` and exit `1`.
- Unsupported export extension: `Error: Unsupported file extension '<ext>'. Use .csv or .txt.` and exit `1`.
- Export write failure: `Error: Failed to write to '<path>': ...` and exit `1`.
- Unexpected errors: `An unexpected error occurred: ...` and exit `1`.

All error messages are written to stderr. Successful execution (with or without export) exits `0`.

## Agent Skills

This repository includes OpenCode Agent Skills in `.opencode/skills/`:

- `commit-message` (`.opencode/skills/commit-message/SKILL.md`): Reads the staged diff and proposes a Conventional Commits message in English for human approval before committing.
- `security-review` (`.opencode/skills/security-review/SKILL.md`): Reviews selected code changes for security, privacy, and `AGENTS.md` compliance, reports findings by severity with safe fix examples, and ends with human-run verification commands.

## Demo

![Demo of CISA KEV Prioritizer](demo.png)
