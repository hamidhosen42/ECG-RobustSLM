# Statistical verification report

Final integrity audit, 2026-12-12. Every number below is read from output files.

## 1. Frozen protocol and cached scores

- `outputs/protocol_frozen.json`: SHA-256 `770952e43374b73230bb1e1224464babb87d9918deed33f356ee14ee160f7555` (unchanged since the freeze). Stored protocol hash `98cf7fe79cad40324aedbcc870ffd913851c1d9229edf6fba7e60d66168cb50f`, frozen at 2026-12-11 19:51:10 UTC.
- Cached scores: 360 files, combined SHA-256 `847b4f85df11c590f7b3404c79602d9310eeb0191fb326cd3a44d1b35bbc6961` (unchanged).
- No language model was loaded or scored in any audit.

## 2. CPU-only regeneration

The analysis notebook was run from top to bottom (35 code cells, no error, 500 s) with torch, transformers, accelerate
and huggingface_hub unavailable, writing to a separate folder. All 8,726 numbers written for the paper, all 28 result
tables of the test run and all LaTeX tables were identical to the reported outputs.

## 3. Independent recomputation from raw data and score files

`verification/independent_verification.ipynb` uses its own code (numpy, pandas) and does not import the analysis notebook. 80 checks, 118,757 comparisons, 0 with failures.

| Group | Check | Scope | Tested | Failed |
|---|---|---|---|---|
| data | ecg_id unique in PTB-XL | ptbxl_database.csv | 21799 | 0 |
| data | ecg_id unique in feature table | 12sl | 21799 | 0 |
| data | ecg_id unique in feature table | unig | 21795 | 0 |
| data | ecg_id unique in feature table | ecgdeli | 21799 | 0 |
| data | paired cohort size | records measured by all three extractors | 1 | 0 |
| data | no patient in more than one partition | train / val / test | 18868 | 0 |
| data | cohort table recomputed from PTB-XL metadata | records, patients, positives, uncertain positives | 18 | 0 |
| scores | number of score files | outputs/scores | 1 | 0 |
| scores | ecg_id unique within every score file | 360 files | 360 | 0 |
| scores | test files hold exactly the test fold; validation files exactly the frozen calibration records | 360 files | 360 | 0 |
| scores | calibration records all lie in the validation fold (no test record used for thresholds) | validation files | 180 | 0 |
| scores | scores finite | 360 files | 360 | 0 |
| scores | d = log p(yes letter) - log p(no letter) | 360 files | 360 | 0 |
| scores | answer-letter mass = p(A) + p(B) | 360 files | 360 | 0 |
| scores | combined SHA-256 of the score files equals the value recorded before the final pass | 360 files | 1 | 0 |
| recomputation | validation thresholds (Youden's J, first maximum in floating point) | language-model configurations | 60 | 0 |
| recomputation | configurations in which the frozen rule does not give the highest of tied thresholds (reported in Supplementary Table S29) | canonical, reversed and probability-average configurations | 60 | 0 |
| recomputation | flip_neg equals the notebook's table | exploratory: all language models, orders, shots, extractors | 180 | 0 |
| recomputation | flip_pos equals the notebook's table | exploratory: all language models, orders, shots, extractors | 180 | 0 |
| recomputation | neg_to_pos equals the notebook's table | exploratory: all language models, orders, shots, extractors | 180 | 0 |
| recomputation | pos_to_neg equals the notebook's table | exploratory: all language models, orders, shots, extractors | 180 | 0 |
| recomputation | auroc equals the notebook's table | performance: all language models, orders, shots, extractors | 240 | 0 |
| recomputation | sensitivity equals the notebook's table | performance: all language models, orders, shots, extractors | 240 | 0 |
| recomputation | specificity equals the notebook's table | performance: all language models, orders, shots, extractors | 240 | 0 |
| recomputation | correct_to_wrong equals the notebook's table | robustness: all language models, orders, shots, extractors | 180 | 0 |
| recomputation | flip_rate equals the notebook's table | robustness: all language models, orders, shots, extractors | 180 | 0 |
| recomputation | wrong_to_correct equals the notebook's table | robustness: all language models, orders, shots, extractors | 180 | 0 |
| relations | no flip unless |change in d| >= |d_ref - threshold| | language models, canonical and reversed | 108 | 0 |
| recomputation | clinical rule: sensitivity, specificity and flip rate from the raw feature tables, with the published inequalities | CBBB and LVH; 12SL, Uni-G, ECGDeli | 16 | 0 |
| relations | flip rate = negative-to-positive + positive-to-negative | 198 rows | 198 | 0 |
| relations | flip rate = |change in positive rate| + 2 min(a, b) | 198 rows | 198 | 0 |
| relations | flip rate >= |change in positive rate| | 198 rows | 198 | 0 |
| relations | flip rate >= |change in accuracy| | 198 rows | 198 | 0 |
| relations | flip rate <= share of recordings whose score change reaches the margin | 198 rows | 198 | 0 |
| relations | flip rate = prevalence-weighted mean of the flip rates among positives and negatives | 198 rows | 198 | 0 |
| relations | change in accuracy = (wrong-to-correct - correct-to-wrong) / n | 198 rows | 198 | 0 |
| relations | flips among positives = their two directional shares; same for negatives | 198 rows | 396 | 0 |
| relations | sensitivity change equals directional shares among positives; specificity among negatives | 198 rows | 396 | 0 |
| relations | missingness groups partition the test fold | 198 rows | 198 | 0 |
| relations | flip rate = weighted mean over the two missingness groups | 198 rows | 198 | 0 |
| relations | margin fifths partition the test fold (sizes differ by at most one) and average to the flip rate | 198 x 5 groups | 198 | 0 |
| relations | matched positive rate within one tied-score step of the reference rate | 198 rows | 198 | 0 |
| intervals | auroc: lower <= upper | test_performance | 376 | 0 |
| intervals | auroc: point estimate inside its interval | test_performance | 376 | 0 |
| intervals | balanced_accuracy: lower <= upper | test_performance | 376 | 0 |
| intervals | balanced_accuracy: point estimate inside its interval | test_performance | 376 | 0 |
| intervals | flip_rate: lower <= upper | extractor_robustness | 376 | 0 |
| intervals | flip_rate: point estimate inside its interval | extractor_robustness | 376 | 0 |
| intervals | delta_auroc: lower <= upper | extractor_robustness | 376 | 0 |
| intervals | delta_auroc: point estimate inside its interval | extractor_robustness | 376 | 0 |
| intervals | matched_flip_rate: lower <= upper | exploratory | 198 | 0 |
| intervals | matched_flip_rate: point estimate inside its interval | exploratory | 198 | 0 |
| intervals | flip_pos: lower <= upper | exploratory | 198 | 0 |
| intervals | flip_pos: point estimate inside its interval | exploratory | 198 | 0 |
| intervals | flip_neg: lower <= upper | exploratory | 198 | 0 |
| intervals | flip_neg: point estimate inside its interval | exploratory | 198 | 0 |
| intervals | dacc: lower <= upper | exploratory | 198 | 0 |
| intervals | dacc: point estimate inside its interval | exploratory | 198 | 0 |
| contrasts | number of contrasts | pre-specified (four protocol models) | 1 | 0 |
| contrasts | Holm adjustment of the percentile p-values recomputed | pre-specified (four protocol models) | 120 | 0 |
| contrasts | Holm adjustment of the bootstrap-t p-values recomputed | pre-specified (four protocol models) | 120 | 0 |
| contrasts | contrasts with Holm p < 0.05, percentile bootstrap | pre-specified (four protocol models) | 1 | 0 |
| contrasts | contrasts with Holm p < 0.05, bootstrap-t | pre-specified (four protocol models) | 1 | 0 |
| contrasts | bootstrap-t significant only where the percentile bootstrap is | pre-specified (four protocol models) | 1 | 0 |
| contrasts | interval contains the estimate; lower <= upper | pre-specified (four protocol models) | 120 | 0 |
| contrasts | p-values within (0, 1]; smallest attainable 1/100001 or 2/100001 | pre-specified (four protocol models) | 120 | 0 |
| contrasts | no contrast without a t statistic; no resample left out | pre-specified (four protocol models) | 120 | 0 |
| contrasts | each contrast equals the difference of the two flip rates it names | pre-specified (four protocol models) | 120 | 0 |
| contrasts | number of contrasts | Phi-4-mini (own family) | 1 | 0 |
| contrasts | Holm adjustment of the percentile p-values recomputed | Phi-4-mini (own family) | 30 | 0 |
| contrasts | Holm adjustment of the bootstrap-t p-values recomputed | Phi-4-mini (own family) | 30 | 0 |
| contrasts | contrasts with Holm p < 0.05, percentile bootstrap | Phi-4-mini (own family) | 1 | 0 |
| contrasts | contrasts with Holm p < 0.05, bootstrap-t | Phi-4-mini (own family) | 1 | 0 |
| contrasts | bootstrap-t significant only where the percentile bootstrap is | Phi-4-mini (own family) | 1 | 0 |
| contrasts | interval contains the estimate; lower <= upper | Phi-4-mini (own family) | 30 | 0 |
| contrasts | p-values within (0, 1]; smallest attainable 1/100001 or 2/100001 | Phi-4-mini (own family) | 30 | 0 |
| contrasts | no contrast without a t statistic; no resample left out | Phi-4-mini (own family) | 30 | 0 |
| contrasts | each contrast equals the difference of the two flip rates it names | Phi-4-mini (own family) | 30 | 0 |
| protocol | SHA-256 of outputs/protocol_frozen.json | file | 1 | 0 |
| protocol | frozen before the first test-fold score was written | frozen_at against outputs/logs/llm_timing.csv | 1 | 0 |

Tolerance for recomputed values: 5e-9 (tables are saved with ten significant digits).

## 4. Every number in the main text

`RESULT_PROVENANCE.csv`: 294 occurrences of 228 numbers in `main.tex`; 294 verified (displayed value = full-precision source value rounded once), 0 not verified. No number in the text is typed by hand: all come from `results_macros.tex`, which the notebook writes.

## 5. Contrasts

| Family | Contrasts | Holm p < 0.05, percentile (100,000 resamples) | Holm p < 0.05, bootstrap-t | Both | Percentile only | Bootstrap-t only | Interval excludes zero (2,000 resamples) |
|---|---|---|---|---|---|---|---|
| Pre-specified (four protocol models) | 120 | 97 | 91 | 91 | 6 | 0 | 102 |
| Phi-4-mini (own family, post hoc) | 30 | 18 | 18 | 18 | 0 | 0 | 21 |

The six contrasts not confirmed by the bootstrap-t (all Qwen2.5-0.5B; differences below one percentage point between flip rates below 1%):

| Task | Change | Contrast | Difference, pp | 95% interval, pp | Holm p, percentile | Holm p, bootstrap-t |
|---|---|---|---|---|---|---|
| CBBB | 12sl->unig | C1 agg - canonical, Qwen2.5-0.5B-Instruct k0 | +0.36 | [+0.14, +0.64] | 0.0182 | 0.821 |
| CBBB | 12sl->unig | C2 k4 - k0 (canonical), Qwen2.5-0.5B-Instruct | +0.45 | [+0.18, +0.81] | 0.0073 | 0.821 |
| CBBB | 12sl->ecgdeli | C1 agg - canonical, Qwen2.5-0.5B-Instruct k0 | +0.73 | [+0.37, +1.15] | 0.0024 | 0.144 |
| CBBB | 12sl->ecgdeli_qm | C1 agg - canonical, Qwen2.5-0.5B-Instruct k0 | +0.50 | [+0.23, +0.82] | 0.0024 | 0.331 |
| CBBB | 12sl->ecgdeli_qm | C2 k4 - k0 (canonical), Qwen2.5-0.5B-Instruct | +0.36 | [+0.14, +0.64] | 0.0182 | 0.821 |
| LVH | 12sl->unig | C2 k4 - k0 (canonical), Qwen2.5-0.5B-Instruct | -0.82 | [-1.22, -0.45] | 0.0024 | 0.097 |

No contrast had a zero standard error; no bootstrap-t resample was left out. With the 2,000 resamples of the protocol no contrast can reach Holm p < 0.05 (smallest attainable p about 0.001).

Simulation check of the two p-values (unadjusted, 2,000 replicates per scenario):

| Scenario | Replicates | Percentile, p<0.05 | Bootstrap-t, p<0.05 | Percentile, p<0.01 | Bootstrap-t, p<0.01 | No t statistic | Same decision at 0.05 |
|---|---|---|---|---|---|---|---|
| null, common (5% each way) | 2000 | 0.043 | 0.048 | 0.007 | 0.007 | 0 | 0.996 |
| null, rare (0.5% each way) | 2000 | 0.047 | 0.048 | 0.011 | 0.006 | 0 | 0.996 |
| null, very rare (0.1% each way) | 2000 | 0.037 | 0.013 | 0.009 | 0.000 | 28 | 0.976 |
| shift, 3% against 1% | 2000 | 0.998 | 0.998 | 0.987 | 0.986 | 0 | 1.000 |
| shift, 6% against 4% | 2000 | 0.838 | 0.845 | 0.648 | 0.658 | 0 | 0.990 |

## 6. Threshold rule: ties in Youden's J

104 thresholds were estimated (baselines and every language-model configuration). 26 had tied maximisers; in 4 the frozen threshold (first maximum in floating point) is not the highest of them; every frozen threshold maximises J. Decisions under each tied threshold (Supplementary Table S29):

| Task | Method | Threshold | Frozen | Sens. | Spec. | Flip to Uni-G, % |
|---|---|---|---|---|---|---|
| LVH | LLM:Qwen2.5-1.5B-Instruct:k0:aggl | 0.0600 | no | 0.495 | 0.632 | 10.0 |
| LVH | LLM:Qwen2.5-1.5B-Instruct:k0:aggl | 0.0598 | yes | 0.514 | 0.626 | 10.0 |
| LVH | LLM:Qwen2.5-1.5B-Instruct:k4:canonical | 0.0212 | no | 0.696 | 0.812 | 9.0 |
| LVH | LLM:Qwen2.5-1.5B-Instruct:k4:canonical | 0.0188 | yes | 0.766 | 0.719 | 10.6 |
| LVH | LLM:SmolLM2-1.7B-Instruct:k4:reversed | 0.4877 | no | 0.000 | 0.999 | 0.6 |
| LVH | LLM:SmolLM2-1.7B-Instruct:k4:reversed | 0.4745 | no | 0.042 | 0.938 | 8.3 |
| LVH | LLM:SmolLM2-1.7B-Instruct:k4:reversed | 0.4350 | yes | 0.972 | 0.013 | 1.7 |
| LVH | LLM:SmolLM2-1.7B-Instruct:k4:reversed | 0.4331 | no | 0.981 | 0.008 | 1.1 |
| LVH | LLM:Phi-4-mini-instruct:k0:aggl | 0.9425 | no | 0.607 | 0.564 | 8.3 |
| LVH | LLM:Phi-4-mini-instruct:k0:aggl | 0.9388 | yes | 0.668 | 0.510 | 8.9 |

## 7. Clinical-rule boundaries

| Extractor | QRS = 120 ms | Sokolow-Lyon = 3.5 mV | Cornell = cut-off | Score decision differs from inequality (LVH / CBBB) |
|---|---|---|---|---|
| 12sl | 20 | 0 | 0 | 0 / 0 |
| unig | 10 | 0 | 1 | 0 / 0 |
| ecgdeli | 5 | 0 | 1 | 0 / 0 |
| ecgdeli_qm | 4 | 0 | 0 | 0 / 0 |

The rule scores are centred so that a score of zero or more reproduces QRS >= 120 ms, Sokolow-Lyon >= 3.5 mV and Cornell > cut-off. The matched-threshold and margin analyses use these scores; recordings exactly on a cut-off are counted as positive, as in the published inequalities, except the Cornell voltage, where equality is negative.

The Cornell branch subtracts 1e-9 mV to implement the strict inequality. Because the released amplitudes are quantised, this offset (at most 5e-10 on the score scale) breaks ties between recordings whose Sokolow-Lyon and Cornell branches give the same score: the ranks of 148 (12SL), 177 (Uni-G) and 689 (ECGDeli) test recordings change relative to a score without the offset. The LVH AUROC of the rule changes by at most 0.00005 (12SL 0.867796 against 0.867788; Uni-G 0.872141 against 0.872137; ECGDeli 0.837417 against 0.837368), so no displayed AUROC changes. No test recording has a Sokolow-Lyon voltage of exactly 3.5 mV, so the strict or non-strict reading of that criterion changes no decision. The margin and matched-threshold analyses use the score with the offset.

## 8. Matched positive rate and margins

- 198 combinations of task, method and change of extractor; full results in `outputs/tables/test_explo_flip_analysis.csv` (also those not shown in Table S21).
- Share of positive decisions matched exactly in 193; largest gap 0.23 percentage points (tied scores). Tie rule: the candidate whose count is closest to the reference count; on a tie, the higher threshold.
- The reset lowered the flip rate in 89, raised it in 84, left it unchanged in 25.
- Margin fifths: recordings ranked by distance from the threshold with a stable sort; group sizes differ by at most one (checked).

## 9. Process note

A fast test run of the notebook (40 bootstrap resamples) writes into `outputs/` like the full run. During the final pass a backup taken after such a test run contained test-run intervals; it was renamed `outputs/_smoke_test_outputs_2026-12-12_not_a_reference` and not used. All comparisons in this report use the outputs of full runs (2,000 resamples), checked against the copy archived in Zenodo version 2.0.0.

## 10. Limits of this audit

- Labels, thresholds and model scores were recomputed; the language models were not re-run, so the scores themselves are taken as archived (their hashes are unchanged since the test run).
- The bootstrap intervals were not recomputed independently (they depend on the resampling seed); their bounds were checked for validity, and the contrasts' point estimates were recomputed.
- The audit cannot detect an error that is present in both the raw PhysioNet tables and in the analysis.
