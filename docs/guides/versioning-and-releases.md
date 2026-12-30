# Versioning and releases

The package uses calendar versions (YYYY.M.D) for new development.
The 0.1.0 source citation records 2026-08-04. The
[repository standard update](../releases/v0.1.0.md) on 2026-12-26
retained that version. Cite a development checkout by exact commit and
leave the independent vendored protocol version unchanged.

The version must agree in `pyproject.toml` (or the package manifest), the package `__version__` when present, `CITATION.cff`, and the newest versioned `CHANGELOG.md` heading. Run the consistency check from the repository root.

```bash
python scripts/check_versioning.py --root .
```

Keep an `Unreleased` section in `CHANGELOG.md`. Before a release, run the checks in [../verification.md](../verification.md), update the release note under `docs/releases/`, and tag only with maintainer authorization. Never move or delete tags or minted DOIs; DOI/Zenodo actions require explicit maintainer approval.
