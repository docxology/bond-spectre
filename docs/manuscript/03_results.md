# Results

All values below are produced by the NINE EYES mission provider's `execute`
step over the canonical dataset and injected as tokens; the same run also
writes which they were measured.

## Summary of measured results

Every quantity below is injected as a token from the NINE EYES mission
provider's `execute` output; none is typed by hand.

| Quantity | Measured value | Source module |
| --- | --- | --- |
| Group centralization over out-degrees | {{SPECTRE_CENTRALIZATION_INDEX}} | `surveillance_net.group_centralization` |
| Inflow-share Herfindahl (even-spread floor) | {{SPECTRE_FLOW_CONCENTRATION_HHI}} ({{SPECTRE_FLOW_CONCENTRATION_FLOOR}}) | `surveillance_net.herfindahl_index` |
| Seeded cascade reach (mean, {{SPECTRE_CASCADE_TRIALS}} trials) | {{SPECTRE_CASCADE_COVERAGE}} | `surveillance_net.expected_cascade_coverage` |
| Hierarchy height (chain complete: {{SPECTRE_CHAIN_COMPLETE}}) | {{SPECTRE_HIERARCHY_HEIGHT}} | `org_intel.hierarchy_stats` |
| Cell compartmentalization | {{SPECTRE_COMPARTMENTALIZATION}} | `org_intel.compartmentalization` |
| Articulation points | {{SPECTRE_NUM_ARTICULATION_POINTS}} ({{SPECTRE_ARTICULATION_NODES}}) | `network_geometry.articulation_points` |
| Global efficiency | {{SPECTRE_NETWORK_EFFICIENCY}} | `network_geometry.network_efficiency` |
| Critical nodes (greedy) | {{SPECTRE_CRITICAL_NODES}} | `network_geometry.critical_node_order` |
| Traffic-weighted global efficiency | {{SPECTRE_WEIGHTED_NETWORK_EFFICIENCY}} | `network_geometry.weighted_network_efficiency` + `traffic_intel.agency_traffic_volumes` |
| Traffic-weighted critical nodes (greedy) | {{SPECTRE_WEIGHTED_CRITICAL_NODES}} | `network_geometry.weighted_critical_node_order` + `traffic_intel.agency_traffic_volumes` |
| Total carried traffic / top link | {{SPECTRE_TRAFFIC_TOTAL}} / {{SPECTRE_TRAFFIC_TOP_LINK}} | `traffic_intel.total_traffic` |
| Monitored coverage ({{SPECTRE_MONITOR_BUDGET}} agencies) | {{SPECTRE_MONITOR_COVERAGE}} | `traffic_intel.monitor_allocation` |
| Expected compromise (leadership) | {{SPECTRE_COMPROMISE_FRACTION}} ({{SPECTRE_LEADERSHIP_HIT_RATE}}) | `infiltration.expected_damage` |
| Set cover ({{SPECTRE_SET_COVER_SIZE}} agencies) | redundancy {{SPECTRE_COVER_REDUNDANCY}}, uncovered {{SPECTRE_UNCOVERED_AFTER_COVER}} | `signal_cover.greedy_set_cover` |

## Surveillance-network centralization

The NINE EYES network comprises {{SPECTRE_NUM_NODES}} agencies and
{{SPECTRE_NUM_EDGES}} directed data-sharing links. The measured group
centralization index over out-degrees is {{SPECTRE_CENTRALIZATION_INDEX}}:
sending concentrates strongly on one agency.

The inflow-share Herfindahl index does **not** corroborate that reading, and is
not reported as if it did. It measures {{SPECTRE_FLOW_CONCENTRATION_HHI}}
against a floor of {{SPECTRE_FLOW_CONCENTRATION_FLOOR}} — the value an
inflow-share vector spread perfectly evenly over the
{{SPECTRE_NUM_RECEIVING_AGENCIES}} agencies that receive anything would take.
Sitting that close to the floor means received volume is nearly uniform across
those agencies. The two indices are measuring opposite ends of the same edges,
and on this network they disagree: concentration is a property of the sending
side only.

A signal seeded at the largest sender propagates to a mean
{{SPECTRE_CASCADE_COVERAGE}} of the network over {{SPECTRE_CASCADE_TRIALS}}
seeded cascade realizations. This is an estimated expectation, not a single
draw; individual realizations range widely either side of it, and no single
realization is quoted anywhere in this report.

![The Nine Eyes agency network. Node area is betweenness centrality and arrows are directed data flows. The largest sender (ringed, marked $\triangleright$) has betweenness exactly 0 — no shortest path passes through a pure source — so it is drawn at the minimum node size despite originating most of the traffic; the figure title names both readings.](figures/network_flow_centralization.png){#fig:network_flow_centralization}

## Criminal-org cell model

The {{SPECTRE_NUM_OPERATIVES}} brotherhood operatives — one node per distinct
film character, see §5 — are partitioned into
{{SPECTRE_NUM_CELLS}} cells. The organization's command chain is complete
({{SPECTRE_CHAIN_COMPLETE}}) — every operative is reached by a breadth-first
walk from the apex — with a hierarchy height of {{SPECTRE_HIERARCHY_HEIGHT}}
links. Cell compartmentalization measures {{SPECTRE_COMPARTMENTALIZATION}}: the
brotherhood keeps a high (but imperfect) degree of separation between its
cells, the imperfection coming from command edges that cross cell boundaries.

![The SPECTRE brotherhood command tree. Node colour is the operative's cell, the ringed node is Mr White (the operative seeded in the compromise cascade), and the violet-highlighted nodes are the set his turn exposes — cellmates, superior and subordinates — drawn live from `org_intel.exposure`.](figures/brotherhood_cascade.png){#fig:brotherhood_cascade}

## Network geometry

The canonical network is connected and has {{SPECTRE_NUM_ARTICULATION_POINTS}}
articulation points ({{SPECTRE_ARTICULATION_NODES}}) whose removal would
disconnect it, and a global efficiency of {{SPECTRE_NETWORK_EFFICIENCY}}. The
greedy critical-node ordering identifies
{{SPECTRE_CRITICAL_NODES}} as the agencies whose neutralization most fragments
the network. Weighting node pairs by each agency's total incident traffic
volume (from the traffic layer's canonical exchange) gives a weighted global
efficiency of {{SPECTRE_WEIGHTED_NETWORK_EFFICIENCY}} and a weighted greedy
critical-node ordering of {{SPECTRE_WEIGHTED_CRITICAL_NODES}}; the weighted
ordering differs from the unweighted one because high-volume agencies such as
DE and ES carry more pairwise traffic weight than their unweighted geometry
alone reflects. In the film, removing exactly this coordinating hub collapses
the brotherhood's reach — the model reproduces that dependence quantitatively,
and the ordering is the targeted-attack profile of a hub-dominated network
[@Albert2000].

## Traffic interception

The canonical exchange carries {{SPECTRE_TRAFFIC_TOTAL}} volume units; the
single largest flow is {{SPECTRE_TRAFFIC_TOP_LINK}}, confirming the hub's
dominance. Greedy budgeted monitoring selects {{SPECTRE_MONITOR_ALLOCATION}},
and monitors {{SPECTRE_MONITOR_COVERAGE}} of all traffic with only
{{SPECTRE_MONITOR_BUDGET}} agencies — a demonstration of diminishing marginal
returns that motivates the submodular formulation, and the reason the greedy
selection is worth reporting despite being an approximation.

## Compromise cascade

Turning a single cell operative causes an expected
{{SPECTRE_COMPROMISE_FRACTION}} of the brotherhood to fall within the cascade;
leadership is reached with probability {{SPECTRE_LEADERSHIP_HIT_RATE}} after a
mean of {{SPECTRE_MEAN_STEPS_TO_LEADERSHIP}} rounds. The model quantifies why a
compartmentalized brotherhood guards its cells: any cell breach is a vector
straight to the apex, and the short mean path there is a direct consequence of
the same cross-cell command edges that depress the compartmentalization score
above.

## Sensor-placement cover

The greedy set cover places {{SPECTRE_SET_COVER_SIZE}} agencies
({{SPECTRE_SET_COVER_SELECTION}}) to sweep the full target set, leaving
{{SPECTRE_UNCOVERED_AFTER_COVER}} targets uncovered. The resulting multi-sensor
redundancy is {{SPECTRE_COVER_REDUNDANCY}} — the fraction of targets swept by at
least two agencies, i.e. the resilience of the sweep to the loss of a single
agency. Coverage and redundancy pull against each other: the greedy cover
optimizes for reaching every target, not for surviving an agency's loss, so a
placement that maximizes redundancy would need a larger budget.
