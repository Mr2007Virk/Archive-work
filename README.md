# Archive Work — Epistemic Archive & Context-Governance Engine (Public Showcase)

**Archive Work** is a local-first, source-preserving epistemic archive and context-governance system designed for verifiable human-AI collaboration.

- **Public Showcase Notice:** This repository (`Mr2007Virk/Archive-work`) is the **sanitized public architecture showcase** containing fictional demonstration records (`fictional_showcase: true`).
- **Live Interactive Showcase:** [https://mr2007virk.github.io/Archive-work/](https://mr2007virk.github.io/Archive-work/)
- **Browser SHA-256 Integrity Verifier:** [https://mr2007virk.github.io/Archive-work/integrity.html](https://mr2007virk.github.io/Archive-work/integrity.html)

## Key Features
- **Four-Tier Epistemic Provenance (`T1`–`T4`):** Strictly separates immutable verbatim primary sources (`T1`) from structured syntheses (`T2`–`T4`).
- **Cryptographic Source Locking (`SHA-256`):** Every record carries a deterministic UTF-8 SHA-256 fingerprint verified against a master manifest.
- **Quarantined AI Proposal Gate (`PENDING_UPDATE.json`):** AI assistants cannot mutate canonical records directly; all proposals enter an owner-approved quarantine queue.
- **Zero-Trust Publication Guard (`scripts/check_publication.py`):** Automated CI/CD verification ensuring fictional dataset markers, valid checksums, and zero private paths.

## Verification & Local Usage
1. **Run the Deterministic Publication & Integrity Check** (Python 3.10+, zero external dependencies):
```bash
python3 scripts/check_publication.py
```

2. **Launch the Interactive Reader Locally**:
```bash
python3 -m http.server 8080
```
