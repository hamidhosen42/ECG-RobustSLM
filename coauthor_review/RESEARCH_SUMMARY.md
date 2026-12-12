# ECG-RobustSLM in one page

**Question.** Automated ECG measurements differ between analysis programs. If a frozen small language model reads such
measurements as text and decides "yes" or "no", how often does its decision for the same recording change when the
measurements come from a different program?

**Design.** PTB-XL+ releases measurements of the same 21,795 PTB-XL recordings from three programs: GE 12SL (reference),
Uni-G (University of Glasgow) and the open-source ECGDeli; a fourth condition maps ECGDeli onto 12SL without labels.
Eighteen items are written into a prompt for two tasks (complete bundle branch block, CBBB; left ventricular
hypertrophy, LVH). Four instruction-tuned models (0.5 to 4 billion parameters) are scored from the logits of the answer
letters, zero- and four-shot, with the items in canonical or reversed order; a prompt with swapped answer letters is a
control. One threshold per method is set on validation data measured with 12SL and applied unchanged to the other
programs. A clinical rule, logistic regression and gradient boosting receive the same items. The protocol was frozen
and hashed before the test fold (2,198 recordings) was scored. The primary endpoint is the paired flip rate: the share
of test recordings whose decision differs between 12SL and another program.

**Main findings.**
- Only Qwen3-4B, of the four protocol models, reached an AUROC of 0.70 on both tasks. A change from 12SL to Uni-G, two
  commercial programs that agree closely, flipped 17.3% of its zero-shot CBBB and 7.7% of its four-shot LVH decisions,
  against at most 3.4% for the conventional classifiers, while its AUROC hardly changed.
- Phi-4-mini, added after the test run on the same test fold, showed the same pattern (7.1% and 7.7%).
- Reversing the order of the measurements changed more decisions than swapping the answer letters.
- Neither demonstrations, order averaging nor label-free harmonisation lowered the flip rates consistently.
- With raw ECGDeli, whose measurements are not comparable with those of 12SL, the conventional classifiers flipped
  most CBBB decisions (for example 90.6% for the clinical rule) although the rule's AUROC stayed at 0.917.
- Exploratory: restoring the share of positive decisions on the test scores removed the excess flips of Qwen3-4B in
  LVH (3.3%) but not in CBBB (18.3%); this is a diagnostic, not a remedy.

**Contribution.** (1) Empirical: a paired measurement of decision instability under extractor shift, for language
models and conventional classifiers. (2) Interpretive: three elementary relations (not new mathematics) that link the
flip rate to the share of positive decisions, the change in accuracy and the score margins, used to read the results.
(3) Practical: a frozen, reproducible protocol whose archived scores regenerate every result on a CPU.

**What the study does not show.** It does not test changes of device, filtering or population; LVH labels are ECG
statements, not imaging; the intervals do not include threshold uncertainty; Phi-4-mini is not an independent
replication; pretraining contamination with the public PTB-XL data cannot be excluded.
