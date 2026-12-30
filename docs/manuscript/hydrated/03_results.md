# Results

All values below are produced by the NINE EYES mission provider's `execute`
step over the canonical dataset and injected as tokens; the same run also
writes which they were measured.

## Summary of measured results

Every quantity below is injected as a token from the NINE EYES mission
provider's `execute` output; none is typed by hand.

| Quantity | Measured value | Source module |
| --- | --- | --- |
| Group centralization over out-degrees | 0.9219 | `surveillance_net.group_centralization` |
| Inflow-share Herfindahl (even-spread floor) | 0.1361 (0.1250) | `surveillance_net.herfindahl_index` |
| Seeded cascade reach (mean, 50 trials) | 0.7556 | `surveillance_net.expected_cascade_coverage` |
| Hierarchy height (chain complete: true) | 2 | `org_intel.hierarchy_stats` |
| Cell compartmentalization | 0.8235 | `org_intel.compartmentalization` |
| Articulation points | 1 (US) | `network_geometry.articulation_points` |
| Global efficiency | 0.6806 | `network_geometry.network_efficiency` |
| Critical nodes (greedy) | US, FR, UK | `network_geometry.critical_node_order` |
| Traffic-weighted global efficiency | 0.8504 | `network_geometry.weighted_network_efficiency` + `traffic_intel.agency_traffic_volumes` |
| Traffic-weighted critical nodes (greedy) | US, DE, ES | `network_geometry.weighted_critical_node_order` + `traffic_intel.agency_traffic_volumes` |
| Total carried traffic / top link | 1360.0 / US->UK (200.0) | `traffic_intel.total_traffic` |
| Monitored coverage (3 agencies) | 0.9669 | `traffic_intel.monitor_allocation` |
| Expected compromise (leadership) | 0.4771 (0.58) | `infiltration.expected_damage` |
| Set cover (4 agencies) | redundancy 0.2500, uncovered 0 | `signal_cover.greedy_set_cover` |

## Surveillance-network centralization

The NINE EYES network comprises 9 agencies and
13 directed data-sharing links. The measured group
centralization index over out-degrees is 0.9219:
sending concentrates strongly on one agency.

The inflow-share Herfindahl index does **not** corroborate that reading, and is
not reported as if it did. It measures 0.1361
against a floor of 0.1250 — the value an
inflow-share vector spread perfectly evenly over the
8 agencies that receive anything would take.
Sitting that close to the floor means received volume is nearly uniform across
those agencies. The two indices are measuring opposite ends of the same edges,
and on this network they disagree: concentration is a property of the sending
side only.

A signal seeded at the largest sender propagates to a mean
0.7556 of the network over 50
seeded cascade realizations. This is an estimated expectation, not a single
draw; individual realizations range widely either side of it, and no single
realization is quoted anywhere in this report.

![The Nine Eyes agency network. Node area is betweenness centrality and arrows are directed data flows. The largest sender (ringed, marked $\triangleright$) has betweenness exactly 0 — no shortest path passes through a pure source — so it is drawn at the minimum node size despite originating most of the traffic; the figure title names both readings.](../figures/network_flow_centralization.png){#fig:network_flow_centralization}

## Criminal-org cell model

The 7 brotherhood operatives — one node per distinct
film character, see §5 — are partitioned into
3 cells. The organization's command chain is complete
(true) — every operative is reached by a breadth-first
walk from the apex — with a hierarchy height of 2
links. Cell compartmentalization measures 0.8235: the
brotherhood keeps a high (but imperfect) degree of separation between its
cells, the imperfection coming from command edges that cross cell boundaries.

![The SPECTRE brotherhood command tree. Node colour is the operative's cell, the ringed node is Mr White (the operative seeded in the compromise cascade), and the violet-highlighted nodes are the set his turn exposes — cellmates, superior and subordinates — drawn live from `org_intel.exposure`.](../figures/brotherhood_cascade.png){#fig:brotherhood_cascade}

## Network geometry

The canonical network is connected and has 1
articulation points (US) whose removal would
disconnect it, and a global efficiency of 0.6806. The
greedy critical-node ordering identifies
US, FR, UK as the agencies whose neutralization most fragments
the network. Weighting node pairs by each agency's total incident traffic
volume (from the traffic layer's canonical exchange) gives a weighted global
efficiency of 0.8504 and a weighted greedy
critical-node ordering of US, DE, ES; the weighted
ordering differs from the unweighted one because high-volume agencies such as
DE and ES carry more pairwise traffic weight than their unweighted geometry
alone reflects. In the film, removing exactly this coordinating hub collapses
the brotherhood's reach — the model reproduces that dependence quantitatively,
and the ordering is the targeted-attack profile of a hub-dominated network
[@Albert2000].

## Traffic interception

The canonical exchange carries 1360.0 volume units; the
single largest flow is US->UK (200.0), confirming the hub's
dominance. Greedy budgeted monitoring selects US, DE, ES,
and monitors 0.9669 of all traffic with only
3 agencies — a demonstration of diminishing marginal
returns that motivates the submodular formulation, and the reason the greedy
selection is worth reporting despite being an approximation.

## Compromise cascade

Turning a single cell operative causes an expected
0.4771 of the brotherhood to fall within the cascade;
leadership is reached with probability 0.58 after a
mean of 1.17 rounds. The model quantifies why a
compartmentalized brotherhood guards its cells: any cell breach is a vector
straight to the apex, and the short mean path there is a direct consequence of
the same cross-cell command edges that depress the compartmentalization score
above.

## Sensor-placement cover

The greedy set cover places 4 agencies
(CA, DE, FR, UK) to sweep the full target set, leaving
0 targets uncovered. The resulting multi-sensor
redundancy is 0.2500 — the fraction of targets swept by at
least two agencies, i.e. the resilience of the sweep to the loss of a single
agency. Coverage and redundancy pull against each other: the greedy cover
optimizes for reaching every target, not for surviving an agency's loss, so a
placement that maximizes redundancy would need a larger budget.
