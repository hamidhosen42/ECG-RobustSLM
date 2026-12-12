# Reviewer-point resolution matrix

Review: the pre-submission report of 2026-12-12 (136 numbered points, proposals A-E). Each point was checked against the current `manuscript/main.tex`, `manuscript/supplementary.tex`, the generated tables and, where needed, the notebook code and result files. Locations are given by section, equation or table label, because line numbers move with every edit. Table and figure numbers are the current ones (the AUROC heat map is now Supplementary Figure S1; Table 6 is the new summary table and Table 7 the cost table).

Status is one of: Resolved / Partially resolved / Invalid or not applicable / Deferred to future work / Requires author confirmation. "Partially resolved" is also used where the reviewer's verdict was to keep an item and an optional improvement was not made.

| No. | Severity | Reviewer's point | Status | What was done and where, or why it is not resolved |
|---|---|---|---|---|
| 1 | Major | No formal problem statement for extractor shift | Resolved | New Methods subsection "Problem statement" (`sec:problem`, `eq:problem`): recording, label, extractor, processing, serialisation, demonstrations, frozen model, threshold, paired decision. |
| 2 | Major | Four-shot prompts change query and demonstrations together | Resolved | `sec:problem`: zero-shot = query-only substitution, four-shot = joint substitution of query and demonstrations; Figure 1 caption says the demonstrations are measured with the same extractor as the query. |
| 3 | Major | Not distinguished from covariate shift | Resolved | `sec:problem`: defined as a paired change of the measurement process on identical recordings; "need not be a covariate shift in the usual sense". |
| 4 | Major | Flip rate has no formal link to accuracy, positive rate or margins | Resolved | Endpoints: `eq:decomp`, `eq:accbound`, `eq:margin`, stated as elementary relations (Introduction contribution list says they are not new results). |
| 5 | Major | Flip rate mixes score change, threshold position and re-ranking | Resolved | Exploratory matched-positive-rate analysis: Methods `sec:explo` (`eq:matched`), Results "Exploratory analyses of the flips", Table `tab:summary`, Supplementary Table S21; described as transductive and not a causal split. |
| 6 | Minor | AUROC cut-offs 0.70 and 0.60 unexplained | Resolved | Endpoints, last paragraph: both are reporting conventions, not part of the frozen protocol and not thresholds of clinical adequacy; Figure 5 caption calls 0.60 a display convention. |
| 7 | Major | Novelty claim too broad | Resolved | Introduction, novelty paragraph: claim restricted to a fixed language model and threshold, substitution of extractor measurements on the same recordings, and a count of changed decisions ("We found no study that..."). |
| 8 | Minor | Extractor disagreement itself is established (Kligfield) | Resolved | Introduction: "Disagreement between measurement programs is therefore established"; Kligfield 2014/2018 cited there, De Bie 2020 added in the final pass. |
| 9 | Minor | Distinguish from Strodthoff et al. 2023 | Resolved | Introduction: earlier uses "trained a separate classifier on each feature set"; this shows how well a feature set supports a classifier, not whether a calibrated model keeps its decisions. |
| 10 | Major | Fan et al. is close prior work on fixed criteria | Resolved | Introduction, first paragraph (accuracy of fixed criteria depends on the program) and novelty paragraph ("and so is its effect on fixed diagnostic criteria"). |
| 11 | Minor | Distinguish from Zhou, Luo and Du 2026 | Resolved | Introduction novelty paragraph (cited with Strodthoff as separate-classifier comparisons); Discussion, ECGDeli paragraph ("trained a separate model for each"). |
| 12 | Major | Compare endpoints with Yu 2023 and Irankhah 2026 | Resolved | Introduction novelty paragraph: Yu evaluated diagnostic accuracy, Irankhah the measurement evidence in generated reports. |
| 13 | Minor | Flip rate is not a new metric (Kolbeinsson) | Resolved | Introduction: flip rate "has been used for prompt changes in clinical language models"; prediction churn (Milani Fard 2016) and flips (Dutta 2024) added in the final pass. |
| 14 | Major | Labels not from the three extractors does not mean unbiased labels | Resolved | Data, labels and splits: "This removes a direct circularity; it does not exclude that the labels agree better with one extractor than with another." |
| 15 | Major | Rules are proxies; targets are statements, not confirmed disease | Resolved | Baselines ("simplified, measurement-only versions of the clinical criteria"); Data section ("not independently confirmed disease"); Limitations, sixth item. |
| 16 | Major | Clinical cut-offs lack references | Resolved | Baselines: Surawicz 2009, Sokolow 1949, Casale 1987, Hancock 2009 (all in `references.bib`, verified). |
| 17 | Critical | ECGDeli offsets need an audit of definitions, units and signs | Resolved | Label-free comparison of definitions from the released feature description and values: Methods `sec:explo` ("Measurement definitions"), Results ("Definitions of the ECGDeli measurements"), Supplementary Tables S25-S27, Discussion ECGDeli paragraph. Stated limit: the cause was not traced in the ECGDeli source code. |
| 18 | Minor | 13 raw measurements to 18 items unclear | Resolved | Measurement panel: RR enters only through heart rate; twelve other raw items + four derived + age and sex = 18. |
| 19 | Major | Missingness differs by extractor; stratify flips by change of missingness | Resolved | Disclosed in "Prompts and perturbations". Added in the final pass: flip rates among test recordings in which the set of missing panel items differs between the two extractors and among the others (Methods "Exploratory analyses of the flips"; Results, same heading; Supplementary Table S28; notebook section 14e). Exploratory. |
| 20 | Major | Quantile mapping under-specified | Resolved | Measurement panel and harmonisation: 1,001 quantiles, linear interpolation, merged ties, clamped tails, missing stays missing, reason for disjoint halves; a mapping fitted on paired data is called a different, stronger correction. |
| 21 | Minor | Limits of agreement and S9 tolerances not explained | Partially resolved | Results, cohort subsection: bias and limits are descriptive, computed over recordings, repeated recordings not modelled. Missing: the rationale for the tolerances in Supplementary Table S9 (the caption only defines the column). |
| 22 | Major | Answer-token selection not documented per tokenizer | Partially resolved | Language models and scoring: letters encoded without a leading space, single-token check for every tokenizer, chat template applied. Missing: the exact token strings and IDs per model are not reported in the paper or supplement. |
| 23 | Minor | p_yes may be read as a calibrated probability | Resolved | Language models and scoring: "not a calibrated probability of disease". |
| 24 | Major | Smoke test: sign agreement is not decision agreement | Resolved | Methods ("a check of the implementation on a few prompts, not a validation of the decisions") and caption of Supplementary Table S2. |
| 25 | Major | One demonstration set; unrepresentative demonstrations | Resolved | Prompts and perturbations ("the four-shot results describe these particular prompts"); Limitations, third item (ages of CBBB positives, all LVH demonstrations female); Supplementary Table S15. |
| 26 | Major | Letter swap is not a pure label-token bias control | Resolved | Prompts and perturbations, Control item: a reference perturbation, "not a pure measure of label-token bias"; no lower-bound claim remains. The name "answer-letter swap" was kept. |
| 27 | Major | Extractor and order flips use different threshold arrangements | Resolved | Endpoints ("not the same intervention"); Discussion first paragraph ("This comparison is descriptive..."); Table 4 caption. The optional common-threshold comparison was not run. |
| 28 | Major | Continuous score of the LVH rule undefined | Resolved | Baselines: larger of Sokolow-Lyon/3.5 mV and Cornell/sex-specific cut-off; a missing measurement counts as criterion not met. |
| 29 | Minor | Baseline hyperparameters and seeds | Resolved | Baselines (imputation, weights, penalty, iterations, learning rate, one fixed seed); Implementation (version dependence of gradient boosting). Given in text, not as a table. |
| 30 | Major | Baselines may get full-precision inputs | Resolved | Baselines: trained baselines received numbers at full precision, language models rounded text; "did not receive exactly the same information". |
| 31 | Major | Youden's J needs justification | Resolved | Thresholds: common rule that needs no clinical cost, not a clinically optimal point, does not equalise operating points; `Youden_1950` cited. |
| 32 | Major | Threshold tie-breaking and degenerate cases | Resolved | Thresholds section now also states the degenerate case: when no threshold gave J > 0 the rule returned a threshold above every score and all decisions were negative; four configurations (visible in Supplementary Tables S4 and S5). Zero-interval and zero-variance cases are stated in Statistical analysis and the Supplementary Methods. |
| 33 | Major | Calibration size differs between baselines and language models | Resolved | Thresholds: "the comparison is not matched for calibration size"; reason (number of prompts) given. |
| 34 | Major | Intervals conditional on thresholds | Resolved | Statistical analysis ("The intervals are conditional on the thresholds..."); Limitations, fifth item. The optional nested bootstrap was not run. |
| 35 | Minor | Bootstrap mechanics and estimand | Resolved | Statistical analysis: patients drawn with replacement, recordings kept with multiplicity, estimand is a share of recordings, undefined resamples omitted. |
| 36 | Major | Point estimates versus bootstrap; S6 differs from Table 3 | Resolved | Statistical analysis: "Point estimates are computed on the original test fold." Cause of the S6 difference found (values rounded twice) and fixed; the regenerated S6 agrees with Table 3. |
| 37 | Major | S6 shows 6.0/5.5 where Table 3 shows 6.1/5.6 | Resolved | Double rounding in the notebook removed; all result tables are now written at full precision. Regenerated `S6_sensitivity.tex` shows 6.1 and 5.6. Noted in `sec:deviations`. No estimate changed. |
| 38 | Major | [0.0, 0.0] intervals are degenerate | Resolved | Statistical analysis ("a limit of the method, not certainty that the flip rate is zero"); Table 3 caption. |
| 39 | Minor | Derive the 120 contrasts | Resolved | Statistical analysis: 4 x 2 x 3 x 5, one family for the adjustment. |
| 40 | Major | Intervals are not multiplicity-adjusted | Resolved | Statistical analysis ("unadjusted 95% interval"); Table 5 and S12/S18 captions. |
| 41 | Critical | Bootstrap p-value is an approximation; check with a studentised bootstrap | Resolved | Statistical analysis: described as a percentile-bootstrap approximation, not an exact test. Exploratory null-centred bootstrap-t added: `sec:explo` (`eq:boott`), Results "Bootstrap-t check", Supplementary Tables S12, S18 (extra column) and S24; contrasts not confirmed are reported; Limitations, last item. |
| 42 | Major | 100,000 resamples were chosen after the test | Resolved | Statistical analysis and `sec:deviations`; p-values from the 2,000 resamples kept in the released table (`p_boot_ci_set`). |
| 43 | Major | Do not make the count of significant contrasts a finding | Resolved | Results, pre-specified contrasts: "we interpret effect sizes and intervals, not the counts"; counts are not in the Abstract or Conclusion. |
| 44 | Major | McNemar p-values assume independence | Resolved | Endpoints: McNemar p-values are "descriptive only"; removed from the Results text; accuracy change with patient-bootstrap interval in Supplementary Table S22. |
| 45 | Major | Headline canonical comparisons are not the C3 contrast | Resolved | Results, decision flips, first paragraph: "These comparisons of canonical-order configurations with the baselines are descriptive; the pre-specified comparison ... (C3) uses the order-averaged model." |
| 46 | Major | AUPRC undefined | Resolved | Endpoints: "computed as average precision". Prevalence is in Table 1. |
| 47 | Major | "Discriminated" undefined in the Abstract | Resolved | Abstract: "only Qwen3-4B reached an AUROC of 0.70 on both tasks"; criterion defined in Endpoints (with 12SL, at least one canonical configuration). |
| 48 | Major | Phi-4-mini reads as independent replication | Resolved | Abstract ("added afterwards on the same fold", "showed both effects"); `sec:replication` ("not an independent or confirmatory replication"); Table 6 footnote. |
| 49 | Major | Four-shot claim too categorical | Partially resolved | Abstract: "in five of six comparisons but raised them for Phi-4-mini in CBBB". Missing in the Abstract: that the lower CBBB flips of Qwen3-4B came with lower discrimination (stated in Results, contrasts, and Discussion, first paragraph; left out of the Abstract for the 350-word limit). |
| 50 | Major | "Quantile mapping did not restore agreement" too blunt | Resolved | Abstract: lowered the flip rate "without restoring record-level agreement"; Discussion: improved agreement where the difference was a monotone offset. |
| 51 | Critical | Central conclusion contradicted by raw ECGDeli and fixed specificity | Resolved | Abstract conclusion restricted to the pre-specified thresholds and to Uni-G replacing 12SL; Conclusion section names the fixed-specificity exception and the raw ECGDeli counter-result; the matched-rate analysis adds the reading of the raw ECGDeli result. |
| 52 | Minor | "Same decisions" ambiguous | Resolved | Discussion, first paragraph: "in the same two configurations". |
| 53 | Major | Order versus extractor flips: different thresholds | Resolved | Discussion, first paragraph: "about as many for four-shot LVH. This comparison is descriptive...". |
| 54 | Major | Summary of remedies compresses mixed results | Resolved | Discussion, first paragraph: no remedy lowered the flip rates consistently, "although each helped in some"; CBBB reduction "together with its discrimination". |
| 55 | Minor | "Cost of scoring was small" | Resolved | Phrase removed; Discussion and Cost subsection report measured hours only, with the throughput caveat. |
| 56 | Minor | "Would have called the rule robust" | Resolved | Discussion: "The AUROC alone ... would greatly understate this change." |
| 57 | Major | "Smallest models changed almost none" overgeneralised | Resolved | Discussion: restricted to "configurations that gave nearly the same decision for every recording"; Results name one configuration as an example. |
| 58 | Major | Low flip rate is not robustness | Resolved | Endpoints, last paragraph; Results, decision flips, last paragraph; Discussion, second paragraph. |
| 59 | Major | High flips with preserved AUROC: threshold mismatch is one mechanism | Resolved | Discussion, second paragraph: both mechanisms named, and the matched-rate analysis shows both occurred (one-directional for Qwen3-4B LVH, two-directional for CBBB). |
| 60 | Major | Share of recordings, not patients | Resolved | Endpoints ("a share of recordings, not of patients"); Table 3 caption; Discussion ("share of recordings whose result would change"). |
| 61 | Major | Order versus swap is not a causal decomposition | Resolved | Discussion, order paragraph: "The two perturbations are empirical references; they do not split the sensitivity into causes." |
| 62 | Major | Density explanation unsupported for extractor changes | Resolved | Extractor-specific margin analysis added (Figure 7 `fig:margin`, Supplementary Table S23); "perturbations of any kind" removed; the text notes that flips also occurred far from the threshold. |
| 63 | Major | "As much as they teach the task" | Resolved | Phrase removed; Discussion states only the observed changes in answer-letter mass, order flips and extractor flips. |
| 64 | Major | Format-stabilisation idea rests on two models | Resolved | Discussion: "One hypothesis, which two models cannot test". |
| 65 | Minor | Correlations are not feature attribution | Resolved | Results and Discussion say "more strongly correlated with"; S7 caption: correlations do not show which items a model used. |
| 66 | Major | Averaging: lower point estimates are not adjusted evidence | Resolved | Results ("lowered the point estimate", Holm p given); Discussion ("not all of them significantly after adjustment"). |
| 67 | Critical | "An average cannot be more stable than its members" is false | Resolved | Sentence deleted. Discussion: averaging can cancel opposite changes or pass on the instability of one member; Phi-4-mini's average flipped more than either order. |
| 68 | Major | Saturation argument holds only for large positive logits | Partially resolved | Results, contrasts: thresholds at "scores d above 11", where p_yes is saturated. The Discussion sentence now reads only "where p_yes is saturated"; the words "at large positive scores" were lost when the paragraph was shortened and should be restored. |
| 69 | Major | Logit averaging: mechanism not identified | Resolved | Discussion: "points to two contributing factors without establishing either as the cause"; Phi-4-mini "showed a similar pattern". |
| 70 | Major | Threshold-aware aggregation is not an evaluated remedy | Resolved | Discussion: "a direction for further work, not a remedy that we evaluated". |
| 71 | Major | Definition differences asserted without source | Resolved | Discussion ECGDeli paragraph now rests on the released documentation and values (S25-S27) and says it is the authors' reading, not traced in the ECGDeli source code. |
| 72 | Major | "Marginal mapping cannot create record-level agreement" too absolute | Resolved | Discussion: "improved agreement where the difference was of this kind, but it does not guarantee agreement on individual recordings". |
| 73 | Major | "Not for amplitudes defined differently" generalises | Resolved | Discussion: "In our data ... not for the right precordial S amplitudes." |
| 74 | Major | Label-free adaptation is possible | Resolved | Discussion: label-free reset of the threshold discussed with its limits (fitted on test scores, needs unlabelled target recordings, no guarantee of correctness); labelled recalibration tied to sensitivity and specificity. |
| 75 | Minor | "Any model and any dataset" | Resolved | Discussion: "any model that gives a score and a decision threshold, on any dataset with several extractors for the same recordings". |
| 76 | Major | Baseline superiority stated without qualification | Resolved | Discussion, practical context: "with the reference measurements", "for these tasks", "This did not hold for every shift". |
| 77 | Minor | Hybrid architecture not tested | Resolved | Discussion: "consistent with designs ...; we did not test such a design". |
| 78 | Major | "Reproduced the two main findings" in Limitations | Resolved | Limitations, third item: added after the test results, same test recordings, "not an independent replication". |
| 79 | Major | Re-estimating thresholds would not necessarily lower flips | Resolved | Limitations, fifth item: "might lower", aims at performance and not at agreement, needs labelled data. |
| 80 | Major | Conclusion repeats the generalisation | Resolved | Conclusion: restricted to the pre-specified thresholds and Uni-G; fixed-specificity and raw ECGDeli exceptions stated; matched-rate result added. |
| 81 | Minor | "None of the remedies reliably removes the problem" | Resolved | Conclusion: none lowered the flip rates consistently, "although each helped in some comparisons". |
| 82 | Major | Post hoc additions scattered; add a deviation summary | Resolved | Methods subsection "Deviations from the frozen protocol" (`sec:deviations`): an itemised list (not a table) of every post hoc addition with reason and affected tables, extended in the final pass. |
| 83 | Major | "Pre-specified contrasts" heading hides post hoc p-values | Resolved | Results, contrasts, first two sentences: p-values from the post hoc resamples; with the protocol's 2,000 no contrast can be marked; Table 5 caption. |
| 84 | Minor | Logit average: definition and threshold | Resolved | Prompts and perturbations, after `eq:agg`: definition of the mean of d, own threshold by the same rule on the same validation scores, added after the test run. |
| 85 | Minor | Fixed-specificity rule not specified | Resolved | Rule given in the caption of Supplementary Table S19 (lowest validation score for which at most 10% of negatives lie at or above it); Results state that the test specificity was close to the target. |
| 86 | Major | Phi contrasts are a separate family, not confirmation | Resolved | `sec:replication`: separate family, own Holm adjustment, same resampling, "not an independent or confirmatory replication"; S18 caption. |
| 87 | Major | Some Phi results cannot be checked from the supplement | Partially resolved | Added: S20 (all endpoints by extractor for canonical, reversed and averaged order), Phi rows in S11 (answer-letter mass), Table 6, run time in the text. Missing: the flip rates of the reversed order alone (cited in the Results for zero-shot CBBB to raw ECGDeli) are in the released CSV but in no displayed supplementary table. |
| 88 | Minor | AI statement says every number is from the frozen run | Resolved | Statement now reads "from the frozen-protocol run or from the post hoc analyses that are marked as such". The statement as a whole still awaits the author's review (point 135). |
| 89 | Major | Pretraining contamination | Resolved | Limitations, seventh item. |
| 90 | Major | LVH labels uncertain, no imaging reference | Resolved | Limitations, sixth item: agreement with ECG statements, "not anatomical hypertrophy". |
| 91 | Major | Flip rate dominated by negatives; report by label | Resolved | Flip rates among positives and negatives with patient-bootstrap intervals and both directions: Table 6, Supplementary Tables S21 and S22, Results "Flips by reference label"; Limitations. |
| 92 | Major | Only 12SL as reference | Resolved | Limitations, fifth item: "12SL was the only reference ... may differ with another reference or in the opposite direction". |
| 93 | Minor | Run time is batched GPU throughput | Resolved | Cost subsection, Supplementary Table S30 caption, Limitations eighth item. |
| 94 | Minor | Noise, filtering, hardware, larger models untested | Deferred to future work | Stated as limitations (first and third items); no experiment added, as the reviewer advised. These need new data or GPU runs. |
| 95 | Minor | Figure 1: small labels, four-shot context, ECGDeli-h | Resolved | Figure 1 was redrawn as an overview: research problem (A), four numbered steps (data and measurements, prompt construction, language model, evaluation with real test-fold values), the fold timeline and the contributions (B). Step 2 states that the demonstrations use the same extractor as the query; step 1 shows ECGDeli-h as a mapped condition; the caption was shortened. |
| 96 | Minor | Figure 2: prompt text too small | Resolved | Prompt font enlarged in the notebook figure (6.3 pt from 5.6 pt, wider panel); caption says "key measurement for the task". |
| 97 | Minor | Figure 3: fonts, colour scale, basis of the limits | Resolved | Figure 3 now has one logarithmic colour scale for all panels with a labelled colour bar; the caption explains the encoding (integrity audit). |
| 98 | Minor | Figure 4: derived Sokolow-Lyon is not mapped | Resolved | Caption of `fig:dist` and Results text. |
| 99 | Minor | Move the AUROC heat map to the supplement | Resolved | Now Supplementary Figure S1; main text refers to it. |
| 100 | Minor | Figure 6 (now 5): scales and faded markers | Resolved | Caption: the scales of the two panels differ; open faded markers explained as a display convention. Drawing unchanged. |
| 101 | Major | Add an extractor score plot; "highest AUROC" wording | Resolved | New Figure 7 (`fig:margin`): 12SL against Uni-G scores with the common threshold and flip rate by distance from the threshold; both captions say "canonical-order configuration". |
| 102 | Minor | Table 1: add calibration-subset counts | Partially resolved | Caption points to the calibration subset (`sec:freeze`), where the counts are given in the text. The counts are not in the table. |
| 103 | Minor | Table 2: grouping and readability | Partially resolved | Table kept with all configurations and intervals. Layout not changed (presentation preference; no error). |
| 104 | Minor | Table 3 caption: estimand and conditional intervals | Resolved | Caption of `tab:flips`. |
| 105 | Minor | Table 4: each presentation has its own threshold | Resolved | Caption of `tab:order`. The control keeps the name "answer-letter swap". |
| 106 | Major | Table 5: stars depend on post hoc resampling | Resolved | Caption of `tab:contrasts`: adjustment family, unadjusted intervals, post hoc p-values, bootstrap-t check. |
| 107 | Minor | Table 6 (now 7): ms per prompt is not latency | Resolved | Caption of `tab:cost`. |
| 108 | Major | Missing compact main table with Phi-4-mini | Resolved | New Table 6 (`tab:summary`): baselines, Qwen3-4B, Phi-4-mini (marked post hoc) with AUROC, sensitivity, specificity and flips to Uni-G. |
| 109 | Major | Missing figure linking margin, score change and flips | Resolved | New Figure 7 (`fig:margin`), including the matched positive rate. |
| 110 | Minor | S1: add extractor-specific mappings | Resolved | Supplementary Table S25 lists the source column of every raw measurement for each extractor. |
| 111 | Minor | S2: mark Phi; sign agreement | Resolved | Caption of S2. |
| 112 | Minor | S3: optional missingness-discordance statistics | Resolved | Supplementary Table S28 gives the number of test recordings whose missing items differ between 12SL and each other extractor, with the flip rates in both groups; S3 keeps the marginal shares. |
| 113 | Minor | S4: task headings, machine-readable data | Resolved | Caption names the task; all values are in the released CSV tables, now at full precision. |
| 114 | Minor | S5: keep separate | Resolved | Unchanged, as advised. |
| 115 | Minor | S6: reconcile rounding | Resolved | See point 37. |
| 116 | Minor | S7: causal wording | Resolved | Caption: "Correlations describe association and do not show which items a model used." |
| 117 | Minor | S8: frozen or not; training configurations | Resolved | Caption of S8 now states that the table is part of the pre-specified analysis. |
| 118 | Minor | S9: tolerances and definitions | Partially resolved | Agreement statistics explained in the Results; source columns in S25. Missing: the rationale for the tolerances. |
| 119 | Minor | S10: refer to the positive-rate relation | Resolved | Caption of S10 now states that the difference between the two shares meeting a criterion is a lower bound of the discordance. |
| 120 | Minor | S11: add Phi-4-mini | Resolved | Phi-4-mini rows added; caption marks the model as added after the test run. |
| 121 | Minor | S12: post hoc p-values; unrounded data | Resolved | Caption states the resampling; bootstrap-t column added; the CSV is now written at full precision (it reaches readers only with a new archive version, see point 136). |
| 122 | Major | S13: McNemar emphasis; net accuracy and label-stratified results | Resolved | The unclustered McNemar p-values were removed from Table S13; the counts of decisions lost and gained remain. |
| 123 | Minor | S14: keep post hoc labels | Resolved | Caption: mean of d added after the test run as exploratory; each row uses its own threshold. |
| 124 | Minor | S15: record IDs | Resolved | Column "PTB-XL record" added; the frozen protocol file holds the full demonstrations. |
| 125 | Major | S16: expand Phi-4-mini results | Resolved | S16 kept; S20 adds AUROC, AUPRC, balanced accuracy, macro-F1, sensitivity and specificity for every extractor and order. |
| 126 | Minor | S17: match Table 4 | Partially resolved | S17 has flip rates with intervals and the Spearman correlation. Missing: the mean absolute change in p_yes that Table 4 reports. |
| 127 | Minor | S18: exploratory status and resampling | Resolved | Caption of S18. |
| 128 | Major | S19: highlight both outcomes | Resolved | Results, sensitivity analysis; Limitations, fifth item; Conclusion. |
| 129 | Minor | Repetition of threshold and freeze explanations | Resolved | Repetition across Introduction, Results and Discussion was consolidated in the integrity audit; main text about 11,000 words (10,993 by the journal's rule). |
| 130 | Minor | Cohort-wide and test-fold figures mixed | Resolved | Results, cohort subsection: agreement statistics use all paired recordings, not only the test fold; figure captions say the same. |
| 131 | Minor | "Measurement that defines the label" too strong | Resolved | Data section now says "the most relevant measurement is known"; Figure 2 and Results say "key measurement". |
| 132 | Minor | Not discriminating is not the same as not using measurements | Resolved | Thresholds (pilot paragraph) and Results, discrimination: describe ranking below chance and correlations, with no claim that inputs are ignored. |
| 133 | Minor | Environment file and instructions | Partially resolved | README now has CPU-only reproduction steps; `outputs/run_summary.json` records package versions. Missing: `requirements.txt` is not a pinned lock file, and the README change is not yet committed or pushed. |
| 134 | Major | Hash does not prove timing | Resolved | Thresholds, pilot and protocol freeze: the hash shows the configuration, "It cannot by itself prove when the configuration was fixed"; the protocol file carries the freeze time and precedes the test scores. |
| 135 | Critical | PENDING statements | Requires author confirmation | Five red placeholders remain in `main.tex`: author contributions, funding, acknowledgments, review of the generative-AI statement, and confirmation of the last sentence of the ethics statement with the institution. Only the author can supply these. |
| 136 | Major | Repository and archive availability not tested | Requires author confirmation | CPU-only regeneration was run in this pass (all tables and figures, protocol and score hashes unchanged). Open: the GitHub repository was private at every check; the Zenodo record (v1) does not contain the new exploratory tables, the full-precision CSVs or the updated notebook, and a new version needs the author's approval. |

## Counts per status

| Status | Points |
|---|---|
| Resolved | 123 |
| Partially resolved | 10 |
| Invalid or not applicable | 0 |
| Deferred to future work | 1 |
| Requires author confirmation | 2 |
| Total | 136 |

No point was classed as invalid: where a reviewer's guess about a cause was wrong (points 36 and 37: the main tables did not use bootstrap averages), the reported discrepancy itself was real and has been fixed.

## Points that are not resolved

**Partially resolved** (10)

- 21: no rationale for the tolerances in S9.
- 22: token strings and IDs of the answer letters are not reported per model.
- 49: the Abstract does not say that the lower CBBB flips of Qwen3-4B came with lower discrimination.
- 68: the Discussion sentence lost "at large positive scores"; the Results still have it.
- 87: flip rates of Phi-4-mini's reversed order alone are in no displayed supplementary table.
- 102: calibration-subset counts are in the text, not in Table 1.
- 103: Table 2 layout unchanged.
- 118: no rationale for the tolerances in S9.
- 126: S17 lacks the mean absolute change in p_yes.
- 133: no pinned lock file; README and notebook committed locally (fd317b2), not yet pushed.

**Deferred to future work** (1)

- 94: robustness to noise, filtering, hardware, larger models and other demonstrations needs new data or GPU runs; stated as limitations.

**Requires author confirmation** (2)

- 135: author contributions, funding, acknowledgments, generative-AI statement, ethics sentence.
- 136: repository visibility (private at every check) and a new Zenodo version with the updated outputs.

Most of the partially resolved points can be closed with text or caption edits (21, 49, 68, 102, 118, 122) or a small addition to a generated table (87, 126). Points 95, 97 and 103 are presentation choices.

## Proposals A to E

| Proposal | Reviewer's decision | What was implemented |
|---|---|---|
| A. Offset and rank parts of the flip rate | Modify | The exact identity FR = change in positive rate + 2 min(a, b) (`eq:decomp`) and a label-free matched-positive-rate flip rate (`eq:matched`), reported next to the fixed-threshold rate (Table 6, S21). Described as a transductive diagnostic fitted on the test scores, not as an offset component and not as a causal split. |
| B. Score-margin argument | Modify | Only the exact bounds (`eq:margin`). No density approximation and no factor of two. The bound is evaluated on the saved scores (S23, Figure 7), and the Results state that it is loose. |
| C. Two inequalities | Accept | `eq:accbound` and the positive-rate relation in `eq:decomp`, presented as elementary relations and not as new results. |
| D. Formal problem statement | Accept | Methods subsection "Problem statement" with `eq:problem`, including query-only and joint substitution. |
| E. Conditional threshold uncertainty | Accept | Statistical analysis and Limitations (fifth item). No nested bootstrap was run. |

Part 4 of the review (the three most useful changes): the explanatory analysis (1) and the narrowed claim with a compact main table (3) are done; of the statistical and measurement points (2), the ECGDeli comparison, the bootstrap-t check, the rounding fix and the threshold-uncertainty disclosure are done, and point 32 (all-negative thresholds) is the open item.

