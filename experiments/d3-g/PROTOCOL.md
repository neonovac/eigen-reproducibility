# Fixed aggregate recalculation protocol

## Design and endpoint

Historical preregistration H, sections 0-6 and 11: 24 new paired tissues, fixed n, three acquisition histories (PROPRE, CONSTANT, AUTRE), two worlds (G,D). Fourteen acquisition episodes followed by seven test episodes per world; the test modulation is common within each tissue/world and the rule remains active. The primary counts test episodes 15-21 with integrated reserve deficit J strictly below J_MAUVAIS minus EPS (5.9595225 and 1e-9 respectively). It is not an end-position measure. Each tissue contributes six integer scores, each 0-7. Sum worlds by arm and subtract CONSTANT or AUTRE from PROPRE, giving two paired differences in [-14,14]. The tissue, not the episode or world, is the inference unit.

## Fixed decision rules

The endpoint is the cumulative count over both worlds (seven test episodes in each, not seven total). Reserve is reset at each episode; the count does not measure a cumulative reserve balance or food quantity. Plasticity remains active during testing. The transition is asymmetric: PROPRE and AUTRE switch modulation sources, CONSTANT retains its acquisition source c; identical test modulation does not imply identical effective plasticity. CONSTANT is not a plasticity-off control. There is no arm disabling plasticity or restoring the pre-acquisition state. The contrasts compare acquisition histories under the active test rule, not the isolated effect of plasticity or restoration.

Historical fatal conditions take precedence: SUSPENDU is a validity outcome rather than a fourth statistical route. The following statistical table applies only when the historical validity gate is satisfied. The aggregate checker cannot evaluate that gate and cannot establish that SUSPENDU was unwarranted.

For each contrast count positive, negative and zero differences; discard ties only for the directional exact one-sided binomial sign test, with null probability 1/2 and alpha .05. Recalculate the minimum significant positive count at the effective sample size; if unattainable, direction is false. Count differences >=2 among all 24 tissues (SESOI = 2 episodes out of 14). Exclusion uses the exact lower binomial tail at probability 1/2 and alpha .025 per contrast. CONFIRME requires both directions (intersection-union); otherwise NEGATIF_INFORMATIF requires exclusion for either contrast; otherwise PRECISION_INSUFFISANTE. These are conditional on historical validity. Report means, two-sided 95% Clopper-Pearson intervals on SESOI proportions and descriptive percentile bootstrap intervals on means (legacy RandomState 446 reset per contrast, 10,000 draws of 24 paired tissue indices, percentiles 2.5 and 97.5, historical input order). Report sign counts and means separately per world, not additional decision tests. Magnitude statements require CONFIRME and either both observed proportions >1/2 (sample) or both CP lower bounds >1/2 (population). Compare integer, Boolean and categorical values exactly; absolute error <1e-12 for floating references, matching historical scalar tolerance; bootstrap agreement was checked in the documented isolated environment; historical dependency versions and portability to other environments remain unverified. No change to seeds, window, threshold, SESOI or route is reported after reading G itself; this does not imply independence from earlier discovery or retention observations. Historically, direction is conditional on non-ties (C: 20/20; A: 19/20), whereas magnitude includes all 24 (C: 20/24; A: 17/24); the archived population magnitude condition is not met for A.

## Selection and limitations

Selection was exploratory, followed by a freeze before G: neither the candidate nor the endpoint/SESOI should be described as selected independently of all earlier observations. The confirmatory component is the fixed question on the new G cohort after that selection. Fixed n=24 was not documented as power-sized for the target effect; lack of a directional result is not evidence of equivalence. The two-sided 95% CP intervals are marginal, per contrast, not a simultaneous joint 95% confidence region; the bootstrap intervals are descriptive.

The candidate was selected using development seeds before confirmation, then fixed for retention and G; the development seeds were not independent confirmation data. G's primary was selected after earlier retention totals were known and pooled derivation data examined. Continuous integrated J and a minimum-benefit episode threshold were considered and rejected in favor of frequency of any intake. This is a choice of question, not a correction of defective measurement. The conventional SESOI was proposed after earlier descriptive totals, not derived from the body law; this explicitly departed from the earlier adjudication. The new cohort was fixed before reading. No guaranteed power; two contrast majorities need not involve identical tissues. No world-specific, causal, energetic or persistence claim follows. The positive control used a shared smoke tissue per synthetic receiver, with no between-arm noise, and checked the judge's path, not power under noise.

## Validity and deviations (historical attestations only)

Acquisition fatal conditions, replay identity, continuity, common test modulation, freeze/manifests, codes, inventory, identity, dimensions, finite J, J upper bound, episode-level intake/zone equivalence and positive control are not verifiable from Y. Historical journal A:61813-61909 records blind integrity CONFORME before unblinding. The early smoke report inadvertently exposed arm-wise totals on two out-of-series tissues; corrected before the series, with no reported change in seeds, window, threshold, SESOI or route. A also records machine suspension, reduced CPU allocation/priority and alternating suspension, lifted November 14 2026 at 00:56; recorded runtimes are inflated, not benchmarks. Historical execution: acquisition 192 lives then retention 144 lives; both exit codes reported zero. Historical B2 (no fed episode without neuronal win) and directional dominance controls are reported as met, but cannot be recalculated from Y. Aggregate agreement of fed and zone counts is not episode-level proof. Other diagnostics (continuous J, timing, late phase, curves) are outside this package. No raw data or historical judge is included.

The following inventory covers the explicit fatal conditions in H confirmation §5 (C), retention §5 (R), benefit §§5-6 (G), and the additional checks defined by A judge (J). A journal 61813-61909 (L) attests blind CONFORME and all FATALES calculated; 'global' below means only that collective attestation, not item-specific evidence. No original-unit condition is independently verifiable here.

| Fatal condition (failure triggers suspension) | Source | Historical evidence/status |
| --- | --- | --- |
| Candidate manifest mismatch | C/R/G | Global; individual hashes unknown |
| Three deferred-import hashes differ from frozen candidate at unit commit | C/R/G | L: complement CONFORME; individual hashes unknown |
| Candidate constants, initialization, active rule, w_pv or GPU mismatch | C/R/G | Global |
| Injection count differs from step count | C/R/G | Global |
| Nonzero life exit code | C/R/G | L: both passes code 0, zero nonzero codes |
| Acquisition inventory missing, duplicate or off-plan; 144 receivers + 48 donor lives | C/G | L: 192 lives; completeness global |
| Test inventory missing, duplicate or off-plan; 144 receiver lives | R/G | L: 144 lives, 48 per arm; completeness global |
| Identity of seed, arm, world or dedicated donor differs from plan; donor reused or in analyzed cohort | C/R/G | Global; actual mapping unknown |
| Dimensions (14 acquisition, 21 replay/test episodes), completed steps, finite values, nonnegative integer counts | C/R/G | Global; episode counts attested by L |
| Acquisition CONSTANT differs from paired PROPRE mean | C/G | Global |
| Acquisition AUTRE differs stepwise from dedicated donor | C/G | Global |
| Undeclared in-memory adaptation or companion mismatch | C/R/G/J | Global; companion-specific status unknown |
| Replay mismatch in x, cmd, m, et, reserve, x_fin, J, episode blocks or end-14 weight fingerprint | R/G | Global |
| Effective start-15 fingerprint differs from end-14 | R/G | Global |
| Test m differs at any step from shared c, or c differs from CONSTANT source | R/G | Global |
| J or x nonfinite | J | Global |
| Any episode J above computed J_MAUVAIS + EPS | G/J | Global |
| Test intake criterion disagrees with any observation-zone step, either direction | G/J | Global; aggregate counts equal, not episode proof |
| Judge positive control fails (inherited controls and G battery: table agreement per game, strong >=95%, weak >5%, null <=0.05 + 3 SD over 200 games) | C/R/G §6 | L says earlier G control version remains valid; itemized rates and inherited controls unknown |
| Discriminating judge cases fail (entry then exit, strict threshold boundaries, above-bound rejection) | G §6 | Construction suspension condition; individual case results unknown |
| Neuronal win cross-check against independent historical reader differs | J | Projection attests 144 cross-checks; L judge code 0 |
| Feasibility fatal condition | C/R/G | None; fixed n and estimated duration do not stop series |

B2 and dominance are non-routing diagnostics, not fatal conditions. Global CONFORME does not substitute for independent validation.

B2 is not causal evidence: the observed implication is not an intervention. A:benefice_d3_controles.py exits zero only after integrity succeeds and the fed counts match the path witness with 144 units; it does not predicate exit zero on B2 being zero or dominance being positive. The journal separately attests B2 and dominance. Archived non-routing summaries (L; arms ordered PROPRE, CONSTANT, AUTRE):

- Dominance wins, paired two-world signs (positive/negative/tie): acquisition C 22/0/2, A 22/0/2; test C 21/0/3, A 20/0/4. Fed without win: 0/0/0 by arm. Won without feeding: 32, 57, 41 episodes.
- G primary fed totals: 243, 112, 134 on 336 opportunities each; earlier retention totals 234, 128, 142 on 336 each concern a different cohort. End-position disagreement in G: 0 in each arm; this is not the primary definition.
- Per-world signs: G C 16/0/8, A 15/1/8; D C 15/2/7, A 13/1/10. The preregistration also called for per-world SESOI counts, CP intervals and bootstrap intervals; A judge deliberately retains only sign counts and means. Those missing descriptives are not archived in this projection and have not been calculated here. This reporting gap does not change the routing rule.
- Late test episodes 4-7: C 18/0/6, A 15/1/8. PROPRE curve across seven test episodes: 42, 35, 38, 36, 33, 29, 30; CONSTANT range 14-20, AUTRE 16-22. Each time point pools both worlds across receivers; full control curves not available in L.
- Mean summed test J per tissue: 73.33, 79.17, 78.08; smaller for PROPRE in 23/24 vs CONSTANT and 20/24 vs AUTRE. Mean first arrival (seconds after probe, only episodes with a zone visit): 2.70, 2.90, 2.80. Tissue bias (fed G minus D across arms): range -21 to +19, mean absolute 12.5; 8 favor G, 15 D, 1 tied.

These are journal attestations, not recomputations. Full precision and missing diagnostic arrays are unavailable. No new descriptive calculation is claimed here.

A records CONFIRME, sample magnitude supported but not population magnitude, and an earlier partial independent recalculation without discrepancy. These are archived statements, not results from this package. The historical recalculator used a CONFIRME/OTHER shortcut and did not fully verify all exclusion, bootstrap or alternative-route predicates; this standalone checker implements the full conditional statistical table without importing it. Exit zero establishes aggregate agreement only, not the absence of fatal conditions, historical validity or reproduction of the underlying experiment. Independent review and isolated execution of this aggregate checker do not establish historical experimental validity.
