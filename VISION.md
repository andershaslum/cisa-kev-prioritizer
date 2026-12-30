# VISION.md

## Problem Area
Security teams and students often receive long CVE lists from scanners, advisories, or spreadsheets, but lack a quick way to identify which vulnerabilities are actively exploited. Manually cross-referencing reports with the CISA Known Exploited Vulnerabilities (KEV) catalog is slow, error-prone, and easy to miss under time pressure.

## Long-term Goal
Provide a fast, reliable CLI tool that filters local CVE lists against the official CISA KEV catalog so teams can quickly see which findings deserve immediate attention and patch first.

## Target Audience
- IT administrators who need a lightweight triage step before patch planning.
- Security analysts who want a quick KEV check without deploying heavy enterprise platforms.
- Students and learners practicing practical vulnerability prioritization workflows.

## Non-goals
- It must not actively scan target networks or discover vulnerabilities.
- It must not modify systems, apply patches, or perform remediation automatically.
- It must not collect, store, or transmit sensitive production data.
- It must not become a full vulnerability management platform.

## Future Direction & Roadmap
- Vendor and product filtering: allow users to filter matched KEV results by `vendorProject` and/or `product` (e.g., optional `--vendor` and `--product` CLI flags).
- Hardening & validation (HTTPS redirect/final URL checks, full KEV JSON schema validation, explicit `UnicodeDecodeError` handling, and validating `-o`/`--output` extensions before fetching).
- Automated unit tests (`unittest` with mocked KEV JSON responses).
- Richer input/output support (e.g., Nessus/OpenVAS/Trivy exports and optional JSON output).
- Caching & offline mode.
- Optional enrichment (e.g., EPSS/CVSS as a secondary sorting signal while preserving the stdlib-only core unless approved).
