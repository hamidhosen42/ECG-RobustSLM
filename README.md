# ECG-RobustSLM

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25122667.svg)](https://doi.org/10.5281/zenodo.25122667)
[![Code licence: MIT](https://img.shields.io/badge/code%20licence-MIT-green)](LICENSE)
[![Data: PTB-XL 1.0.3](https://img.shields.io/badge/data-PTB--XL%201.0.3-blue)](https://physionet.org/content/ptb-xl/1.0.3/)
[![Data: PTB-XL+ 1.0.1](https://img.shields.io/badge/data-PTB--XL%2B%201.0.1-blue)](https://physionet.org/content/ptb-xl-plus/1.0.1/)

## Extractor-Shift Robustness of Small Language Models for Electrocardiogram Classification: A Paired Study of Prompt Order and Training-Free Aggregation

**Md. Hamid Hosen**<sup>1,*</sup>, **Md. Shihabuzzaman**<sup>2</sup> and **Md Saiyem Raiyan**<sup>3</sup>

<sup>1</sup> Department of Computer Science and Engineering, East Delta University, Chattogram, Bangladesh  
<sup>2</sup> Department of Software Engineering, Shahjalal University of Science and Technology, Sylhet, Bangladesh  
<sup>3</sup> Department of Computer Science and Engineering, North South University, Dhaka, Bangladesh  
<sup>*</sup> Corresponding author

> **Status.** Manuscript prepared for *Frontiers in Signal Processing* (Biomedical Signal Processing, Original
> Research). It has not been peer reviewed. The manuscript, the supplement and their LaTeX sources are in
> [`manuscript/`](manuscript/).

**Keywords:** electrocardiogram, PTB-XL+, small language models, distribution shift, measurement algorithms, robustness, prompt sensitivity, flip rate

![Overview of the study](manuscript/figures/Figure_1.png)

## Contents

- [Abstract](#abstract)
- [Research questions](#research-questions)
- [Contributions](#contributions)
- [Study design](#study-design)
- [Workflow](#workflow)
- [Results](#results)
- [What was fixed in advance and what was added later](#what-was-fixed-in-advance-and-what-was-added-later)
- [Limitations](#limitations)
- [Repository layout](#repository-layout)
- [Reproducing the results](#reproducing-the-results)
- [Data and licences](#data-and-licences)
- [Models](#models)
- [Archive](#archive)
- [Citation](#citation)

## Abstract

**Introduction:** Automated 12-lead ECG measurements differ between analysis programs, so a model that reads them may decide differently for the same recording. We measured how often this extractor shift changes the decisions of frozen small language models that classify text-serialised measurements.

**Methods:** PTB-XL+ provides measurements of the same PTB-XL recordings from three extractors, 12SL, Uni-G and open-source ECGDeli. We used 21,795 recordings, patient-wise folds and two tasks, complete bundle branch block (CBBB) and left ventricular hypertrophy (LVH). Four instruction-tuned models (0.5–4B parameters) were scored without fine-tuning from answer-letter logits, zero- and four-shot, with measurements in canonical or reversed order. Thresholds set on validation data with 12SL were applied unchanged to Uni-G, ECGDeli and label-free quantile-mapped ECGDeli. The protocol was frozen before test scoring; Phi-4-mini was added afterwards on the same fold. The primary endpoint was the paired flip rate, the share of decisions that change with the extractor.

**Results:** Uni-G agreed closely with 12SL; ECGDeli QRS durations differed by +65 ms. Among the protocol models, only Qwen3-4B reached an area under the receiver operating characteristic curve (AUROC) of 0.70 on both tasks (0.811 CBBB zero-shot, 0.867 LVH four-shot). Changing 12SL to Uni-G flipped 17.3% and 7.7% of these decisions, against at most 3.4% for baselines. With the share of positive decisions restored on the test scores (exploratory), Qwen3-4B flipped 18.3% and 3.3%. Reversing the measurement order flipped 37.4% of its zero-shot CBBB decisions, more than swapping answer letters (11.8%). Phi-4-mini showed both (Uni-G flips 7.1% and 7.7%; order flips 32.5% against 4.0%). Four-shot prompts lowered extractor flips for Qwen3-4B in five of six comparisons but raised them for Phi-4-mini in CBBB; order averaging did not help consistently. With raw ECGDeli, the CBBB rule kept an AUROC of 0.917 but flipped 90.6% of its decisions; quantile mapping lowered this to 6.1%.

**Conclusion:** At the pre-specified thresholds, both language models that discriminated the two tasks changed more decisions than conventional classifiers when Uni-G replaced 12SL; AUROC did not reveal this. Paired flip rates should be reported with discrimination, and thresholds checked with the software in use.

## Research questions

- **RQ1:** How often does a change of extractor flip the decision for the same recording, compared with conventional classifiers trained on the reference extractor?
- **RQ2:** How often does reversing the order of the measurements flip it, compared with a control that only swaps the answer letters?
- **RQ3:** Is a four-shot prompt more or less robust than a zero-shot prompt?
- **RQ4:** Does averaging over the two measurement orders also reduce extractor-induced flips?
- **RQ5:** What does the scoring cost?

## Contributions

- **A paired protocol for extractor shift.** The same recordings, measured by 12SL, Uni-G, ECGDeli and a label-free quantile-mapped ECGDeli, are written into the same prompt and judged against one threshold fixed with the reference extractor, so that a changed decision comes only from the change of measurements.
- **One scale for extractor and presentation effects.** The paired flip rate is reported for the change of extractor, the reversed order of the measurements and an answer-letter control, next to three conventional classifiers.
- **Relations for reading a flip rate.** Three elementary relations, stated to guide interpretation and not as new results, link the flip rate to the share of positive decisions, the change in accuracy and the score margins.
- **A test of training-free remedies.** Four-shot prompting and order averaging are evaluated with paired contrasts specified before the test run, and quantile mapping as a separate input condition.
- **A frozen and reproducible analysis.** The protocol was hashed before the test fold was scored, every later addition is marked, and the notebook and per-record scores regenerate every result without a GPU.

## Study design

| Element | Choice |
|---|---|
| Recordings | PTB-XL 1.0.3: ten-second 12-lead ECGs; 21,795 recordings measured by all three extractors |
| Measurements | PTB-XL+ 1.0.1 feature tables of GE 12SL (reference), Uni-G (University of Glasgow) and ECGDeli (open source), used as released |
| Fourth condition | ECGDeli-h: ECGDeli mapped onto the 12SL distribution by a label-free quantile mapping |
| Tasks | Complete bundle branch block (CBBB) and left ventricular hypertrophy (LVH), from the PTB-XL diagnostic statements |
| Split | Official PTB-XL folds, one patient per partition: training 17,414, validation 2,183, test 2,198 recordings (108 CBBB and 214 LVH positives in the test fold) |
| Input | 18 items (age, sex, heart rate, intervals, amplitudes, Sokolow–Lyon and Cornell voltages) written as text |
| Prompts | Zero-shot or four-shot; items in canonical or reversed order; a control with swapped answer letters |
| Models | Frozen, no fine-tuning, no text generation: Qwen2.5-0.5B, Qwen2.5-1.5B, SmolLM2-1.7B, Qwen3-4B; Phi-4-mini added after the test run |
| Score | Difference of the next-token logits of the two answer letters, d = z_A − z_B |
| Threshold | One per method, Youden's J on validation data measured with 12SL, applied unchanged to every extractor |
| Baselines | Clinical rule, logistic regression, gradient boosting, given the same 18 items |
| Primary endpoint | Paired flip rate: share of test recordings whose decision differs between 12SL and another extractor |
| Uncertainty | 95% intervals from 2,000 patient-level bootstrap resamples; 120 pre-specified contrasts with Holm adjustment |

![Example recording, its measurements from each extractor, and the prompt](manuscript/figures/Figure_2.png)

## Workflow

1. **Data and measurements.** Download PTB-XL and PTB-XL+, verify every file against its published SHA-256 hash, keep
   the recordings measured by all three extractors, compute the 18-item panel with the same formulas for every
   extractor, and fit the label-free quantile map of ECGDeli onto 12SL on the training folds.
2. **Baselines and thresholds (validation data, 12SL only).** Train logistic regression and gradient boosting on the
   training folds; draw four demonstrations per task; score the calibration sets with each language model and set
   each threshold by Youden's J. Serialise and hash the whole configuration (frozen protocol).
3. **Test fold, scored once.** Score every test recording for every extractor, order and number of shots, and apply
   the frozen thresholds.
4. **Evaluation.** AUROC, AUPRC, sensitivity, specificity, balanced accuracy and macro-F1; paired flip rates from 12SL
   to each other extractor; order and answer-letter flip rates; patient-level bootstrap intervals; contrasts C1–C3.
5. **Exploratory analyses (post hoc).** A second model family (Phi-4-mini), thresholds at a fixed specificity, the
   parts of the flip rate, the matched positive rate, score margins, flips by reference label and by change of
   missingness, a bootstrap-t check of the contrast p-values, and a comparison of the ECGDeli measurement
   definitions.

## Results

Test fold, 2,198 recordings, thresholds fixed with 12SL, canonical order. All values are
read from [`outputs/tables/`](outputs/tables/); 95% intervals are in the manuscript.

| Method | Task | AUROC, 12SL | AUROC, Uni-G | Flips to Uni-G | Flips to ECGDeli | Flips to ECGDeli-h | Flips to Uni-G, positive rate matched ‡ |
|---|---|---|---|---|---|---|---|
| Clinical rule | CBBB | 0.981 | 0.975 | 2.7% | 90.6% | 6.1% | 2.7% |
| Logistic regression | CBBB | 0.985 | 0.982 | 2.7% | 86.4% | 7.4% | 2.2% |
| Gradient boosting | CBBB | 0.976 | 0.972 | 2.2% | 92.2% | 5.6% | 2.1% |
| Qwen3-4B, zero-shot | CBBB | 0.811 | 0.806 | 17.3% | 38.3% | 27.7% | 18.3% |
| Qwen3-4B, four-shot | CBBB | 0.657 | 0.663 | 9.4% | 22.2% | 28.3% | 8.4% |
| Phi-4-mini, zero-shot † | CBBB | 0.779 | 0.770 | 7.1% | 16.2% | 17.0% | 7.0% |
| Phi-4-mini, four-shot † | CBBB | 0.796 | 0.799 | 12.6% | 24.0% | 23.4% | 13.2% |
| Clinical rule | LVH | 0.868 | 0.872 | 1.5% | 16.0% | 21.0% | 1.5% |
| Logistic regression | LVH | 0.923 | 0.923 | 3.0% | 15.2% | 10.6% | 3.4% |
| Gradient boosting | LVH | 0.949 | 0.948 | 3.4% | 13.1% | 9.6% | 3.1% |
| Qwen3-4B, zero-shot | LVH | 0.707 | 0.727 | 11.2% | 19.2% | 26.8% | 11.1% |
| Qwen3-4B, four-shot | LVH | 0.867 | 0.868 | 7.7% | 12.0% | 17.7% | 3.3% |
| Phi-4-mini, zero-shot † | LVH | 0.618 | 0.625 | 6.6% | 17.5% | 16.7% | 6.4% |
| Phi-4-mini, four-shot † | LVH | 0.886 | 0.871 | 7.7% | 13.4% | 18.9% | 5.6% |

† Added after the test run on the same test fold (post hoc; not an independent replication).
‡ Exploratory: the threshold on the Uni-G scores is reset on the test scores so that the share of positive decisions
equals that with 12SL. A diagnostic, not a deployment rule.

- **Similar AUROC, different decisions.** For the two language models that discriminated both tasks, a change between
  two commercial programs that agree closely (12SL and Uni-G) changed many more individual decisions than it did for
  the conventional classifiers, although the AUROC hardly moved.
- **The picture reverses with raw ECGDeli.** Its measurements are not comparable with those of 12SL (QRS durations
  +65 ms on average), and the conventional classifiers then flip most CBBB decisions while the
  rule's AUROC stays at 0.917.
- **Order matters more than answer letters.** Reversing the order of the 18 items changed more decisions than
  swapping the answer letters:

| Model | Task | Flips, reversed order | Flips, answer letters swapped |
|---|---|---|---|
| Qwen3-4B, zero-shot | CBBB | 37.4% | 11.8% |
| Qwen3-4B, four-shot | CBBB | 12.5% | 7.0% |
| Qwen3-4B, zero-shot | LVH | 29.9% | 8.3% |
| Qwen3-4B, four-shot | LVH | 7.8% | 5.2% |
| Phi-4-mini, zero-shot † | CBBB | 32.5% | 4.0% |
| Phi-4-mini, four-shot † | LVH | 8.1% | 7.5% |

- **No training-free remedy worked consistently.** Four-shot prompts lowered the extractor flips of Qwen3-4B in five
  of six comparisons but raised them for Phi-4-mini in CBBB; order averaging and label-free harmonisation helped in
  some comparisons and not in others.
- **Contrasts.** Of the 120 pre-specified contrasts, 97 had a Holm-adjusted p < 0.05 with percentile-bootstrap
  p-values from 100,000 resamples (post hoc), and 91 of these were confirmed by a bootstrap-t check; for the
  30 contrasts of Phi-4-mini the numbers are 18 and 18.
- **Matched positive rate (exploratory).** Over all 198 combinations of method, configuration and change of
  extractor, resetting the threshold lowered the flip rate in 89 and raised it in 84.

![Paired flip rates from 12SL to each other extractor](manuscript/figures/Figure_5.png)

![Score margins and flips after a change from 12SL to Uni-G](manuscript/figures/Figure_7.png)

## What was fixed in advance and what was added later

The protocol (models and their commits, extractors, harmonisation, tasks, orders, shots, demonstrations, prompt,
calibration records, threshold and aggregation rules, data hashes, number of bootstrap resamples) was serialised and
hashed before the test fold was scored ([`outputs/protocol_frozen.json`](outputs/protocol_frozen.json)). The notebook
refuses to evaluate the test fold if the configuration does not reproduce the hash. The endpoints and the contrasts
C1-C3 are not part of the hashed configuration; they were defined in the analysis code committed to this repository
before the freeze (commit `539821c`).

Added after the test results were known, marked as post hoc in the notebook and the manuscript, and exploratory:

- contrast p-values from 100,000 resamples (the 2,000 resamples of the protocol cannot resolve a Holm adjustment over
  120 contrasts; estimates and intervals still use the 2,000 resamples);
- the logit-scale order average;
- Phi-4-mini, analysed as its own family of contrasts;
- thresholds at 90% specificity;
- the parts of the flip rate, the matched positive rate, score margins, and flips by reference label and by change of
  missingness;
- bootstrap-t p-values for the same contrasts;
- the comparison of the ECGDeli measurement definitions, and an audit of ties in Youden's J.

None of these changes a score, a threshold or a pre-specified estimate.

## Limitations

- One archive from one country; the shift is a change of measurement software on identical signals, not a change of
  device, filtering or population.
- Only two models discriminated both tasks, and one of them was added after the test run on the same test fold.
- The intervals are conditional on thresholds estimated on small calibration sets.
- The labels are PTB-XL diagnostic statements; the LVH results measure agreement with ECG statements, not anatomy.
- PTB-XL and PTB-XL+ are public, so text derived from them may have been part of the models' pretraining data.

## Repository layout

```
notebook/ECG_RobustSLM_experiments.ipynb   the complete analysis, executed, with outputs
manuscript/                                main.tex, supplementary.tex, references.bib, compiled PDFs
manuscript/figures/                        Figure_1.png ... Figure_7.png, Figure_S1.png (300 dpi) and the Figure 1 source
manuscript/tables/, results_macros.tex     LaTeX tables and every number of the paper, written by the notebook
data/raw/ptbxl/                            PTB-XL metadata, labels and the one waveform shown in Figure 2
data/raw/ptbxlplus/                        PTB-XL+ feature tables of 12SL, Uni-G and ECGDeli
outputs/protocol_frozen.json               the frozen protocol
outputs/scores/                            per-record model scores (validation calibration sets and test fold)
outputs/tables/                            result tables (CSV, full precision)
outputs/figures/                           figures written by the notebook (PDF and PNG)
outputs/logs/, outputs/colab_run_tables/   package versions, timing, model revisions; tables of the scoring run
requirements.txt                           packages for the GPU stages
```

## Reproducing the results

No GPU and no model download are needed: the data and the per-record scores are in the repository.

```bash
git clone https://github.com/hamidhosen42/ECG-RobustSLM.git
cd ECG-RobustSLM
python3.12 -m venv .venv && source .venv/bin/activate
pip install numpy pandas scipy scikit-learn matplotlib nbclient ipykernel
```

Open [`notebook/ECG_RobustSLM_experiments.ipynb`](notebook/ECG_RobustSLM_experiments.ipynb) and run all cells with the
`RUN_LLM_*` switches off (the default). The notebook verifies the data files against the published SHA-256 hashes,
checks the configuration against the frozen protocol hash, and regenerates every table (`outputs/tables/`), every
figure (`outputs/figures/`) and the LaTeX tables and numbers of the paper (`outputs/manuscript/`). This takes about ten
minutes on a laptop. The manuscript compiles from `manuscript/` with `latexmk -pdf main.tex`.

To score the models again, switch on the GPU stages in section 1 of the notebook (a T4 or L4 GPU; an L4 or larger for
the 4B model) and install [`requirements.txt`](requirements.txt). The test stage refuses to run unless the frozen
protocol matches the configuration.

## Data and licences

**Licences.** The code (the notebook and the LaTeX sources written for this study) is released under the
[MIT licence](LICENSE). The PhysioNet files in `data/raw/` keep their Creative Commons Attribution 4.0 licence, and
`outputs/` (protocol, scores, tables, figures) is released under the same licence, as in the Zenodo archive. The text
and figures in `manuscript/` are copyright of the authors (Md. Hamid Hosen, Md. Shihabuzzaman and Md Saiyem Raiyan)
and not licensed for reuse before publication; the Frontiers template files (`FrontiersinHarvard.cls`,
`frontiers_suppmat.cls`, `Frontiers-Harvard.bst`, logo files) belong to Frontiers.

This repository redistributes, unchanged, the files of two PhysioNet datasets that the analysis reads. Both are
released under the [Creative Commons Attribution 4.0 International licence](https://creativecommons.org/licenses/by/4.0/).

| Dataset | Version | Files here | Source | DOI |
|---|---|---|---|---|
| PTB-XL | 1.0.3 | `ptbxl_database.csv`, `scp_statements.csv`, one 100 Hz record | <https://physionet.org/content/ptb-xl/1.0.3/> | [10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45) |
| PTB-XL+ | 1.0.1 | feature tables of 12SL, Uni-G and ECGDeli, feature description | <https://physionet.org/content/ptb-xl-plus/1.0.1/> | [10.13026/g6h6-7g88](https://doi.org/10.13026/g6h6-7g88) |

Please cite the datasets when you use them:

- Wagner P, Strodthoff N, Bousseljot R-D, et al. PTB-XL, a large publicly available electrocardiography dataset.
  *Scientific Data* 7, 154 (2020). <https://doi.org/10.1038/s41597-020-0495-6>
- Strodthoff N, Mehari T, Nagel C, et al. PTB-XL+, a comprehensive electrocardiographic feature dataset.
  *Scientific Data* 10, 279 (2023). <https://doi.org/10.1038/s41597-023-02153-8>
- Pollard T, Moody BE, Lehman L-wH, et al. PhysioNet as a global platform for biomedical research.
  *Nature Health* 1, 792–795 (2026). <https://doi.org/10.1038/s44360-026-00096-z>

## Models

All models are openly licensed, ungated and loaded from Hugging Face; the frozen protocol pins each protocol model to a
commit.

| Model | Role | Licence |
|---|---|---|
| [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | frozen protocol | Apache-2.0 |
| [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) | frozen protocol | Apache-2.0 |
| [HuggingFaceTB/SmolLM2-1.7B-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) | frozen protocol | Apache-2.0 |
| [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | frozen protocol (added after the validation pilot, before the freeze) | Apache-2.0 |
| [microsoft/Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) | added after the test run, analysed separately | MIT |

## Archive

The frozen protocol, the per-record scores and the result tables are also archived on Zenodo:
[doi:10.5281/zenodo.25122667](https://doi.org/10.5281/zenodo.25122667) (all versions; version 3.0.0 is
[doi:10.5281/zenodo.25132792](https://doi.org/10.5281/zenodo.25132792)).

## Citation

The manuscript is not yet published. Until it is, please cite the archive:

> Hosen, Md. Hamid; Shihabuzzaman, Md.; Raiyan, Md Saiyem. ECG-RobustSLM: frozen protocol, per-record model scores and result tables for a paired study of
> extractor-shift robustness of small language models for ECG classification. Zenodo.
> <https://doi.org/10.5281/zenodo.25122667>
