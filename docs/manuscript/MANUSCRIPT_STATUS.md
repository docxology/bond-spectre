# Manuscript Status

- **Project:** bond-spectre
- **Manuscript title:** Spectre: NINE EYES — Special-Agent Mission Software
- **Location:** `docs/manuscript/` (canonical source). `output/manuscript/` holds token-resolved copies produced by `scripts/z_generate_manuscript_variables.py`; it is generated and git-ignored, never edited by hand.
- **Type:** Maintained film-package manuscript (9 section files: `00_abstract.md` … `07_scope_and_related_work.md`, `99_references.md`), plus `config.yaml`, `preamble.md`, `references.bib` and the `AGENTS.md` / `SYNTAX.md` sidecars.
- **Status file purpose:** Tracks publication-readiness of the content in this directory. The numbered sections are the maintained source; every metric in them is a `{{TOKEN}}` hydrated from `config.yaml` and `src/spectre/manuscript_variables.py`, so no result is hand-authored.
- **Current revision:** the `main` branch; run `git rev-parse HEAD` for the exact commit. This status file is a snapshot and does not pin a SHA that would go stale.
- **Publication decision / evidence boundary:** `config.yaml` records the journal label `BOND Mission Software Series` (2026) and states that no DOI and no repository declaration exist — the DOI fields are dropped by the BOND fork contract rather than filled with a false value. No venue or DOI is claimed here beyond that.
