# Spectre NINE EYES — live counts

Regenerate from the project root (do not hand-edit); read the values off the
real output of these commands:

```bash
uv run pytest tests/ --cov=src --cov-fail-under=90 -q          # test count + coverage
uv run python scripts/z_generate_manuscript_variables.py       # token + section counts
uv run python -c "import sys; sys.path.insert(0,'src'); from spectre.manuscript_variables import domain_module_names; from spectre.mission import gadget_names, PROVIDER; print(len(domain_module_names()), len(gadget_names()), len(PROVIDER.plan(PROVIDER.brief()).steps))"
```

| Metric | Value |
| --- | --- |
| Test count | 286 |
| Coverage (line+branch on `src/`) | 99.93% |
| Statements / branches measured | 1090 / 436 |
| Domain modules | 6 (infiltration, network_geometry, org_intel, signal_cover, surveillance_net, traffic_intel) |
| Mission stages | 5 (brief, recon, plan, execute, debrief) |
| Plan steps | 6 |
| Registered gadgets | 6 |
| Manuscript tokens | 45 (36 measured + 9 environment; see `ENVIRONMENT_TOKENS`) |
| Claim-ledger rows | 36 (one per measured token, reconciled by `tests/test_claim_ledger.py`) |
| Manuscript sections resolved | 9 (00–07, 99) |
| Bibliography entries | 15 |

Generated on CPython 3.14.10 by `scripts/z_generate_counts.py`.
Regenerate this snapshot before quoting it. The generator reads the test and
coverage reports, counts the generated tokens and counts the claim-ledger rows.
`tests/test_claim_ledger.py` compares every measured value to its recorded row.
`TestMeasuredInventories` independently checks the module, gadget and plan-step counts.
