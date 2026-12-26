# manuscript — Spectre NINE EYES

The publication surface of the `spectre` BOND film package. Prose lives here;
every number in it is computed elsewhere and injected as a `{{TOKEN}}`.

## Sections

| File | Role |
| --- | --- |
| [`00_abstract.md`](00_abstract.md) | What the package models and the headline measured results |
| [`01_introduction.md`](01_introduction.md) | The Nine Eyes / SPECTRE setting and the intelligence questions asked |
| [`02_methodology.md`](02_methodology.md) | The six models: centralization, cell structure, geometry, interception, cascade, cover |
| [`03_results.md`](03_results.md) | Measured values over the canonical dataset, plus the network figure |
| [`04_conclusion.md`](04_conclusion.md) | What the measurements mean and what carries over |
| [`05_experimental_setup.md`](05_experimental_setup.md) | The canonical dataset, determinism guarantees, software environment |
| [`06_reproducibility.md`](06_reproducibility.md) | Exact regeneration commands, provenance, gates |
| [`07_scope_and_related_work.md`](07_scope_and_related_work.md) | What is and is not claimed; related work per module; threats to validity |
| [`99_references.md`](99_references.md) | Human-readable reference list mirroring `references.bib` |
| `references.bib` | BibTeX entries — real, checkable sources only |
| `config.yaml` | Paper metadata, authors, keywords, render toggles, testing tolerances |
| `preamble.md` | LaTeX packages and the NINE EYES notation macros |
| `AGENTS.md` | The token protocol and how to add a token |
| `SYNTAX.md` | Citation, figure, equation and token syntax for this package |

## The one rule

**Never type a metric into prose.** Add it to
`src/spectre/manuscript_variables.py::generate_variables()`, reference it as
`{{TOKEN}}`, and let the hydration step fill it in. The live cross-reference
test fails on any token without a backing computation, and strict resolution
fails on any token left unsubstituted — together they make the rule
enforceable rather than aspirational.

## Building

```bash
# From the package root, in this order:
uv run python scripts/debrief.py                          # measure (writes the mission record)
uv run python scripts/generate_figures.py                 # figures -> output/figures/
uv run python scripts/z_generate_manuscript_variables.py  # tokens + resolved tree -> output/manuscript/
```

The resolved, token-substituted copies land in `output/manuscript/` — that
directory is generated and git-ignored, so edit the sources here, never the
output.

## Render

Render the hydrated sections to a PDF with Pandoc and XeLaTeX. Build and
hydrate first (commands above), then supply Pandoc with the top-level
title/subtitle from `config.yaml` and the notation macros extracted from
`preamble.md`:

~~~bash
# Flatten config.yaml's paper metadata and extract the preamble LaTeX block
uv run python - <<'PY'
from pathlib import Path
import re
import yaml

root = Path(".")
config = yaml.safe_load((root / "docs/manuscript/config.yaml").read_text(encoding="utf-8"))
paper = config["paper"]
metadata = {
    "title": paper["title"],
    "subtitle": paper.get("subtitle", ""),
    "date": paper.get("date", ""),
    "author": [author["name"] for author in config.get("authors", [])],
}
render_dir = root / "output" / "render"
render_dir.mkdir(parents=True, exist_ok=True)
(render_dir / "metadata.yaml").write_text(yaml.safe_dump(metadata, sort_keys=False), encoding="utf-8")

preamble = (root / "docs/manuscript/preamble.md").read_text(encoding="utf-8")
match = re.search(r"```latex\n(.*?)\n```", preamble, re.S)
if match is None:
    raise SystemExit("preamble.md has no fenced latex block")
(render_dir / "preamble.tex").write_text(match.group(1) + "\n", encoding="utf-8")
PY

# Render the hydrated tree (tokens substituted, figures mirrored)
pandoc --standalone --fail-if-warnings --pdf-engine=xelatex \
  --resource-path=output/manuscript \
  --include-in-header=output/render/preamble.tex \
  --metadata-file=output/render/metadata.yaml \
  --filter pandoc-crossref \
  --citeproc --bibliography=docs/manuscript/references.bib \
  output/manuscript/[0-9][0-9]_*.md -o output/working-draft.pdf
~~~

The input glob is the resolved tree in `output/manuscript/`, never the raw
sources: the hydrated copies have every `{{TOKEN}}` substituted and sit beside
the mirrored `figures/` directory. `preamble.tex` carries the notation macros
(`\Cindex`, `\HHI`, `\Eff`, …) and `metadata.yaml` carries
`paper.title`/`paper.subtitle` at the top level where Pandoc reads them.

Prerequisites: Pandoc with `--citeproc`, `pandoc-crossref`, and a XeLaTeX
installation. Output: `output/working-draft.pdf`.

## Adding a section

Name it `NN_title.md` with a two-digit prefix; the resolver picks up
`[0-9][0-9]_*.md` in sorted order and ignores sidecars such as this README,
`AGENTS.md`, `SYNTAX.md` and `preamble.md`. Keep the canonical numbering
(`00`–`07`, `99`) so the section order matches the rest of the BOND fleet.


## Resolved compliance snapshot

`config.yaml` lists the resolved copies under `hydrated/` so the manuscript can be validated and rendered offline by `scripts/check_manuscript.py` without token placeholders. The tokenized numbered sources in this directory remain canonical for the repository's own pipeline. Run `uv run python scripts/z_generate_manuscript_variables.py` to regenerate the token-resolved sections in `output/manuscript/`, then `python scripts/refresh_hydrated_manuscript.py` to refresh the tracked `docs/manuscript/hydrated/` snapshot listed in `config.yaml`.
