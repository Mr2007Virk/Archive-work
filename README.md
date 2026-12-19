<p align="center">
  <img src="assets/archive_work_logo.png" width="165" alt="Archive Work Logo">
</p>

<h1 align="center">Archive Work — Epistemic Archive &amp; Context-Governance Engine</h1>

<p align="center">
  <a href="https://github.com/Mr2007Virk/Archive-work/actions/workflows/public-showcase.yml"><img src="https://github.com/Mr2007Virk/Archive-work/actions/workflows/public-showcase.yml/badge.svg" alt="Public Showcase Checks"></a>
  <a href="https://mr2007virk.github.io/Archive-work/"><img src="https://img.shields.io/badge/Live_Demo-GitHub_Pages-10b981" alt="Live Showcase"></a>
  <a href="https://mr2007virk.github.io/Archive-work/integrity.html"><img src="https://img.shields.io/badge/SHA--256_Verifier-Live_Browser_Audit-38bdf8" alt="Integrity Verifier"></a>
</p>

**Local-first, source-preserving epistemic archive and context-governance architecture designed for zero-hallucination human–AI continuity, cryptographic SHA-256 tamper detection, and owner-gated proposal workflows.**

- **Live Interactive Showcase:** [https://mr2007virk.github.io/Archive-work/](https://mr2007virk.github.io/Archive-work/)
- **Live Browser SHA-256 Verifier:** [https://mr2007virk.github.io/Archive-work/integrity.html](https://mr2007virk.github.io/Archive-work/integrity.html)
- **Public Boundary Guarantee:** This repository publishes the **sanitized public showcase** (`dataset_type: "fictional_demo_only"`), continuously enforced by `scripts/check_publication.py` in GitHub Actions.

---

## Visual Telemetry & Proofs of Work

### 1. Epistemic Governance Showcase & Provenance Cards (`index.html`)
![Archive Showcase Reader](assets/proof_01_showcase_reader.png)

### 2. Real-Time Category & Provenance Filtering
![Filtered Provenance View](assets/proof_02_filtered_records.png)

### 3. Client-Side WebCrypto SHA-256 Manifest Verification (`integrity.html`)
![SHA-256 Integrity Verified](assets/proof_03_integrity_verified.png)

---

## Systems Architecture & Data-Flow Pipeline

```text
[Primary Source Material (T1 Verbatim)]
       │
       ▼
[UTF-8 Canonicalizer + SHA-256 Fingerprint Sealer]
       │
       ├──► [data/integrity-manifest.json] ◄── Pinned Root Dataset Digest
       │
       ▼
[Four-Tier Epistemic Store (Append-Only Invariant)]
  ├─ T1: Verbatim Primary Text (Immutable — Never Overwritten)
  ├─ T2: Script-Verified Extractions & Cross-References
  ├─ T3: Structured Analytical Syntheses & Conflict Tracking
  └─ T4: Unverified / Quarantined AI Proposals (Awaiting Owner Review)
       │
       ├──► [index.html]               ──► Searchable Provenance Reader
       ├──► [integrity.html]           ──► Browser WebCrypto SHA-256 Verifier
       └──► [check_publication.py]     ──► Zero-Trust CI Privacy & Hash Gate
```

---

## Component & Enforced Invariant Matrix

| Module / File | Architectural Role & Enforced Invariant |
|:---|:---|
| `index.html` & `assets/style.css` | Read-only epistemic showcase rendering `DEMO-*` provenance cards, authorship tags, and category/keyword filtering with zero external runtime dependencies. |
| `integrity.html` & `assets/integrity.js` | Recomputes the live UTF-8 `SHA-256` digest of `data/demo-archive.json` in the browser (`crypto.subtle.digest`) and verifies parity against `data/integrity-manifest.json`. |
| `data/demo-archive.json` | Sanitized demonstration dataset locked to `dataset_type: "fictional_demo_only"` with strict `DEMO-*` record/source identifiers. |
| `data/integrity-manifest.json` | Cryptographic SHA-256 pin (`17e0f598...a5c16cc`) guarding `demo-archive.json` against silent mutation. |
| `scripts/check_publication.py` | Deterministic CI gate enforcing SHA-256 parity, `fictional_demo_only` markers, `DEMO-*` ID prefixes, and zero private filenames. |
| `docs/*.md` | Architectural specifications covering [`architecture.md`](docs/architecture.md), [`privacy-boundary.md`](docs/privacy-boundary.md), and [`update-workflow.md`](docs/update-workflow.md). |

---

## Annotated Repository Tree

```text
Archive-work/
├── .github/workflows/
│   └── public-showcase.yml          # Automated zero-trust CI check on push & PR
├── assets/
│   ├── archive_work_logo.png        # Project emblem
│   ├── integrity.js                 # Browser WebCrypto SHA-256 verifier logic
│   ├── style.css                    # Minimalist responsive showcase stylesheet
│   └── proof_01..03_*.png           # Verified Playwright Chromium proofs-of-work
├── data/
│   ├── demo-archive.json            # Fictional demonstration dataset (DEMO-* IDs)
│   └── integrity-manifest.json      # Pinned SHA-256 dataset digest
├── docs/
│   ├── architecture.md              # Epistemic tier & append-only design notes
│   ├── privacy-boundary.md          # Public showcase vs. private workspace firewall
│   └── update-workflow.md           # Quarantined proposal -> owner approval lifecycle
├── scripts/
│   └── check_publication.py         # Deterministic SHA-256 & privacy-boundary gate
├── index.html                       # Interactive showcase reader
└── integrity.html                   # Live browser SHA-256 verification page
```

---

## Verify Locally in 2 Commands

```bash
python3 scripts/check_publication.py
python3 -m http.server 8080
```
