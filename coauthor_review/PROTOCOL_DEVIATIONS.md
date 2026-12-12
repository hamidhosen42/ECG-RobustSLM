# What was fixed before the test run, and what was added afterwards

## Fixed before the test run (frozen protocol)

`outputs/protocol_frozen.json` was written and hashed on 2026-12-11 at 19:51:10 UTC. The first test-fold scoring job
was logged at 19:51:37 after running for 22.5 s (`outputs/logs/llm_timing.csv`, same runtime), so it began after the
freeze. The hash proves which configuration was evaluated, not when; the timing rests on these logs. The hash stored in the file begins `98cf7fe79cad4032`; the
SHA-256 of the file itself is `770952e43374b73230bb1e1224464babb87d9918deed33f356ee14ee160f7555`. Both were checked
before and after every later analysis and never changed.

The protocol fixes: the four models and their Hugging Face commits; the extractors and the quantile mapping; the two
tasks and their label rule; the 18-item panel, the system prompt, the orders, the answer-letter control, the number
and identity of the demonstrations; the calibration record identifiers; the threshold rule (Youden's J on the
calibration set, 12SL only); the order average (mean of p_yes); the 2,000 patient-level bootstrap resamples; the data
hashes. The primary endpoint (paired flip rate from 12SL) and the 120 contrasts C1 to C3 were specified in the
notebook before the test run.

One change was made after the validation pilot and before the freeze: Qwen3-4B-Instruct-2507 was added, because the
three smaller models did not discriminate CBBB on the pilot records. No test-fold data had been seen.

## Added after the test results were known (all exploratory, all marked in the paper and the notebook)

| Addition | Why | Where | Changes a frozen result? |
|---|---|---|---|
| Contrast p-values from 100,000 resamples | 2,000 resamples cannot give a Holm-adjusted p < 0.05 over 120 contrasts | Methods, Statistical analysis; Tables 5, S12, S18 | No: intervals still from 2,000 resamples; the 2,000-resample p-values are kept in the released table |
| Logit-scale order average | to understand why the probability average raised some flip rates | Table S14 | No contrast uses it |
| Phi-4-mini | three of four protocol models are from one family | Section 2.8, Tables S16 to S18, S20, Table 6 | Separate family of 30 contrasts; scored on the same test fold, so not an independent replication |
| Thresholds at 90% specificity | dependence on Youden's J | Table S19 | No |
| Parts of the flip rate; matched positive rate; score margins; flips by label and by change of missingness | reviewer requests; interpretation of the flip rate | Section 2.11, 3.8; Tables 6, S21 to S23, S28; Figure 7 | No. The matched threshold is fitted on the test scores (transductive diagnostic) |
| Bootstrap-t p-values | the percentile p-value is not studentised | Tables S12, S18, S24 | No. The significance marks still follow the percentile p-values; 91 of the 97 marks are confirmed |
| Comparison of ECGDeli measurement definitions | the size of the ECGDeli offsets | Tables S25 to S27 | No; label-free |
| Audit of ties in Youden's J and of rule boundary cases | final integrity audit | Supplementary Methods 1.5; Table S29 | No; see below |

## Corrections made during the audits (no frozen output changed)

1. **Double rounding (pre-submission review).** One supplementary table (S6) had rounded flip rates twice and could
   differ from Table 3 by 0.1. All tables are now saved at full precision and rounded once.
2. **Description of the threshold rule (integrity audit).** The Methods said that the highest of tied thresholds is
   taken. The implementation, fixed before the test run, takes the first maximum of J in floating point. Of 104
   thresholds, 26 had ties and in 4 the frozen threshold was not the highest of the tied ones: two configurations of
   the protocol models that did not discriminate (Qwen2.5-1.5B four-shot canonical LVH; SmolLM2-1.7B four-shot reversed
   LVH) and two exploratory logit-average configurations. The text now describes the implementation, and Table S29
   lists the decisions under every tied threshold. The frozen thresholds are unchanged. One number in the text is
   affected: the Uni-G flip rate of four-shot Qwen2.5-1.5B for LVH (10.6% at the frozen threshold, 9.0% at the other
   tied threshold); the text says so.
3. **Unclustered McNemar p-values** were removed from Table S13; the counts of decisions lost and gained remain.
4. **Clinical-rule boundaries.** The rule scores reproduce the published inequalities (QRS >= 120 ms, Sokolow-Lyon
   >= 3.5 mV, Cornell > cut-off) for every test recording and extractor; this is now checked by an assertion.
