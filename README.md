# Spectre — NINE EYES

For the distribution version, checkout Python selection, dependency sources,
and citation records, see [package maintenance](docs/package-maintenance.md).

Mission codename **NINE EYES**: the BOND film package for *Spectre* (2015). It
takes the film's two central premises — the Nine Eyes global surveillance-sharing
programme and the SPECTRE brotherhood — and implements them as six pure,
deterministic analysis modules behind one frozen mission protocol.

## Mission model

```mermaid
flowchart TD
    accTitle: NINE EYES implemented mission analyses
    accDescr: Agency-sharing graph, organization cells and monitoring targets feed Surveillance centralization and critical-node geometry; Organization structure and compromise cascades; Traffic allocation and sensor set cover. The mission adapter returns concentration, cascade damage, coverage and gap metrics with provenance, then a debrief.
    I["Agency-sharing graph, organization cells and monitoring targets"]
    G0["Surveillance centralization and critical-node geometry"]
    I --> G0
    G1["Organization structure and compromise cascades"]
    I --> G1
    G2["Traffic allocation and sensor set cover"]
    I --> G2
    O["mission.py: execute returns MissionOutcome<br/>Concentration, cascade damage, coverage and gap metrics and provenance"]
    G0 --> O
    G1 --> O
    G2 --> O
    O --> F["debrief: mission summary"]
```

The branches group implemented capabilities; they do not imply a runtime order.

**Source map:** [`surveillance_net.py`](src/spectre/surveillance_net.py), [`network_geometry.py`](src/spectre/network_geometry.py); [`org_intel.py`](src/spectre/org_intel.py), [`infiltration.py`](src/spectre/infiltration.py); [`traffic_intel.py`](src/spectre/traffic_intel.py), [`signal_cover.py`](src/spectre/signal_cover.py); [`mission.py`](src/spectre/mission.py).

## Film → software

| Film concept | Software payload |
| --- | --- |
| The Nine Eyes intelligence-sharing pact, with one agency at the centre | A directed agency graph, measured for hub dominance (Freeman centralization), flow concentration (Herfindahl), pivotal position (Brandes betweenness), and how far a signal seeded at the hub reaches |
| SPECTRE as a brotherhood of isolated cells under an apex | A cell partition over a command tree, measured for compartmentalization, command-chain completeness, and per-operative exposure |
| "Remove the coordinating hub and the reach collapses" | Undirected connectivity geometry: articulation points, global efficiency, and a greedy critical-node attack ordering |
| Watching the exchange with limited means | A volume-weighted traffic network and a budgeted greedy monitoring allocation with a provable approximation bound |
| One turned operative unravels the organisation | A round-based compromise cascade over the exposure relation, with expected damage and leadership-hit statistics |
| Placing surveillance capability over a target set | Sensor placement as set cover, plus a multi-sensor redundancy measure |

## Modules

| Module | What it computes |
| --- | --- |
| `src/spectre/surveillance_net.py` | Directed agency network (from an edge list or a validated adjacency matrix), out/in-degree centrality, Freeman group centralization, Brandes betweenness, inflow-share centrality with its Herfindahl concentration **and that index's even-spread floor**, seeded influence cascade (single realization and trial-averaged expectation), sweep coverage |
| `src/spectre/org_intel.py` | Brotherhood construction and validation, command depths/height, BFS apex reachability, cell membership, cross-cell compartmentalization, per-operative exposure |
| `src/spectre/network_geometry.py` | Connected components, articulation points (Tarjan), all-pairs BFS distances, Latora–Marchiori global efficiency, node-removal impact, robustness-under-attack curve, greedy critical-node ordering |
| `src/spectre/traffic_intel.py` | Volume-weighted traffic network, total volume, heavy-hitter links, interception coverage of a monitored set, greedy submodular monitoring-budget allocation with label-ordered tie-breaks |
| `src/spectre/infiltration.py` | Round-based compromise cascade through the brotherhood, expected-compromise fraction, leadership hit rate, mean rounds to leadership over fixed-seed trials |
| `src/spectre/signal_cover.py` | Agency × target coverage matrix, greedy set cover (Johnson), per-target coverage counts, uncovered targets, multi-sensor redundancy index |
| `src/spectre/mission.py` | The FROZEN `bond_api` `MissionProvider` adapter + the canonical dataset + gadget registration (the only module that imports `bond_api`) |
| `src/spectre/manuscript_variables.py` | Computes every manuscript token from `docs/manuscript/config.yaml` plus the measured mission output |
| `src/spectre/figures/networks.py` | Deterministic matplotlib figures: the network flow-centralization figure and the brotherhood compromise-cascade figure |

Every metric in the manuscript is **measured** — computed by the deterministic
NINE EYES mission provider and injected through
`src/spectre/manuscript_variables.py`; no number is hand-authored in prose, and
even the module and gadget counts are read from the code rather than typed.

## Mission provider

`src/spectre/mission.py` implements the FROZEN `bond_api.MissionProvider`
protocol over the canonical Nine Eyes network and SPECTRE brotherhood:

| Stage | Surface | Yields |
| --- | --- | --- |
| `brief()` | `MissionBrief` | Film, codename, objectives, assets, determinism/no-mock constraints |
| `recon(ReconRequest)` | `ReconReport` | Node, edge and cell counts plus the caller's goal |
| `plan(MissionBrief)` | `MissionPlan` | One step per domain module |
| `execute(MissionPlan)` | `MissionOutcome` | All measured results + `Provenance` (version, seed, SHA-256 `input_hash`, `wall_time_s = 0.0`) |
| `debrief(MissionOutcome)` | `Debrief` | Standing lessons over the outcome |

Also exported: `PROVIDER` (the pre-built instance discovery instantiates) and
`register_gadgets(registry)` (publishes the Q-branch callables). The pure
domain core does **not** import `bond_api`, so it remains importable
standalone; the protocol contract is isolated in the thin adapter.

## Quickstart

Run from the repository root: this standalone clone *is* the package (the
`projects/working/bond/spectre` path applies only to the BOND suite checkout it
was snapshotted from).

```bash
uv sync --extra dev                    # install deps + the frozen bond-api path dep
uv run pytest tests/ --cov=src --cov-fail-under=90

uv run python scripts/brief.py         # mission phase CLIs: brief/recon/plan/execute/debrief
uv run python scripts/execute.py
uv run python scripts/debrief.py       # full run; writes output/data/nine_eyes_debrief.json
uv run python scripts/generate_figures.py
uv run python scripts/z_generate_manuscript_variables.py   # hydrate manuscript tokens (last)
```

`bond-api` is a **path dependency** declared in `[tool.uv.sources]` and resolved
from the vendored copy at `vendor/bond-api`, so `uv sync` works in a standalone
clone; the copy's bytes are recorded in `vendor/bond-api/PROVENANCE.json` and
re-verified by `scripts/vendor.py --check` inside the test suite. The six domain
modules still import and test standalone
(`tests/test_domain_isolation.py` proves it in a subprocess with `bond_api`
unavailable).

`uv` cannot write its cache under a restrictive sandbox; a
`Failed to initialize cache` error is an environment restriction, not a package
failure — re-run with the sandbox disabled.

## Science

- **Deterministic**: fixed seeds (cascade activation, compromise trials, figure
  layout), label-ordered tie-breaking in both greedy selections, no wall-clock
  in any persisted artifact — mission record (`Provenance.wall_time_s == 0.0`)
  *and* hydrated manuscript, whose date is the committed `paper.date` rather
  than `datetime.now()` — plus a canonical SHA-256 `input_hash`. Within one
  software environment, two runs of the three generator scripts produce a
  byte-identical `output/` tree; `tests/test_regeneration_determinism.py`
  regenerates it twice, more than a wall-clock tick apart, and compares digests
  file by file.
- **Zero mocks**: all tests use real data structures and real computation. Where
  a test needs an alternative implementation it writes a real object satisfying
  the real protocol.
- **Infrastructure-free core**: `numpy` + stdlib only in the six domain modules;
  safe to lift into any environment.
- **No gate that cannot fail**: validation branches unreachable from their call
  sites were removed or made reachable and tested. Metric tests pin exact
  values re-derived from the edge list rather than asserting `> 0`, seeded
  computations are asserted *sensitive* to their seed as well as reproducible,
  and inventory tokens are pinned to literals rather than to the expressions
  that generate them.
- **Enforced claim ledger**: [`data/claim_ledger.yaml`](data/claim_ledger.yaml)
  holds one row per measured manuscript token, and `tests/test_claim_ledger.py`
  fails on a missing row, a stale row, or a drifted value — the coverage claim
  is a gate, not a sentence.

## Gates

```bash
uv run pytest tests/ --cov=src --cov-fail-under=90   # >=90% line+branch on src/
uv run ruff check src/ scripts/ tests/
uv run ruff format --check src/ scripts/ tests/
uv run mypy src/ scripts/
```

Achieved coverage and the test count are recorded in
[`docs/_generated/COUNTS.md`](docs/_generated/COUNTS.md) as a dated snapshot
from a real run. The inventory rows are asserted live by the tests; the
test-count, coverage and statement/branch rows are hand-recorded and can drift
until the file is refreshed. This README states the gate, not a figure.

## Documentation

- [`AGENTS.md`](AGENTS.md) — the package rulebook.
- [`docs/`](docs/README.md) — architecture, agent instructions, testing philosophy.
- [`docs/manuscript/`](docs/manuscript/README.md) — the publication surface and token protocol.
- [`TODO.md`](TODO.md) — open work (correctness, verification, documentation,
  extension), accepted limitations, and the verification gates.
- [`data/claim_ledger.yaml`](data/claim_ledger.yaml) — one row per measured manuscript token: recorded value, producing function, artifact path. Reconciled by `tests/test_claim_ledger.py`.

This repository is the published standalone snapshot of the `spectre` package
(`github.com/docxology/bond-spectre`); the BOND suite's own working tree, where
the package lives as `projects/working/bond/spectre`, stays local-only.

## License

This repository is released under the MIT License; see [LICENSE](LICENSE).
