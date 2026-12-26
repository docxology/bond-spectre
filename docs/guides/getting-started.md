# Getting started

PROJECT BOND film package for *Spectre* (2015), mission codename NINE EYES: six deterministic analysis modules over one canonical dataset covering surveillance centralization, cell structure, network geometry, budgeted interception, compromise cascades, and sensor-placement cover.

## Setup

```bash
uv sync --locked --extra dev
```

## First checks

```bash
uv run pytest tests/ --cov=src --cov-fail-under=90
```

Read [../verification.md](../verification.md) for every gate and what it proves, [../repository-standard.md](../repository-standard.md) for the repository contract, and the [documentation index](../documentation-index.md) for all documents.
