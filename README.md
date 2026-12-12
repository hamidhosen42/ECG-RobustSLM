# ECG-RobustSLM

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25122667.svg)](https://doi.org/10.5281/zenodo.25122667)
[![Data: PTB-XL 1.0.3](https://img.shields.io/badge/data-PTB--XL%201.0.3-blue)](https://physionet.org/content/ptb-xl/1.0.3/)
[![Data: PTB-XL+ 1.0.1](https://img.shields.io/badge/data-PTB--XL%2B%201.0.1-blue)](https://physionet.org/content/ptb-xl-plus/1.0.1/)

**Extractor-shift robustness of small language models for ECG classification: a paired study of prompt order and
training-free aggregation.**

How often does a frozen small language model change its decision for the *same* ECG when the automated measurements
come from a different analysis program? This repository holds the complete, executed analysis: one notebook that
downloads and verifies the data, scores the models, and writes every table and figure of the study.

| | |
|---|---|
| **Notebook** | [`notebook/ECG_RobustSLM_experiments.ipynb`](notebook/ECG_RobustSLM_experiments.ipynb) (executed, outputs kept) |
| **Archive** | Frozen protocol, per-record model scores and result tables: Zenodo, [doi:10.5281/zenodo.25122667](https://doi.org/10.5281/zenodo.25122667) (all versions; version 2.0.0 is [doi:10.5281/zenodo.25127742](https://doi.org/10.5281/zenodo.25127742)) |
| **Data** | [PTB-XL 1.0.3](https://doi.org/10.13026/kfzx-aw45) and [PTB-XL+ 1.0.1](https://doi.org/10.13026/g6h6-7g88) on PhysioNet (downloaded by the notebook, not redistributed here) |
| **Hardware** | Evaluation and statistics: CPU, about 12 minutes. Language-model scoring: one GPU (T4 or L4) |

## Contents

- [Study design](#study-design)
- [Main result](#main-result)
- [Reproducing the tables and figures without a GPU](#reproducing-the-tables-and-figures-without-a-gpu)
- [Running the full pipeline](#running-the-full-pipeline)
- [Data](#data)
- [Models](#models)
- [What was fixed in advance and what was added later](#what-was-fixed-in-advance-and-what-was-added-later)
- [Repository layout](#repository-layout)
- [Citation](#citation)
- [Changes](#changes)

## Study design

PTB-XL+ provides measurements of the same PTB-XL recordings from three feature extractors: GE 12SL, the University of
Glasgow program (Uni-G) and the open-source ECGDeli. This makes a paired test possible: give a model the same ECG
measured by a different program and see whether its decision changes.

- **Models.** Frozen, small instruction-tuned language models (0.5B to 4B parameters). No fine-tuning and no text
  generation: each prompt is scored by a single forward pass, from the next-token logits of `A` (yes) and `B` (no).
- **Input.** A panel of 18 ECG measurements written as text, in a canonical or a reversed order, zero-shot or
  four-shot.
- **Tasks.** Complete bundle branch block (CBBB) and left ventricular hypertrophy (LVH).
- **Baselines.** Published clinical criteria, logistic regression and histogram gradient boosting, given the same panel.
- **Shift conditions.** 12SL to Uni-G; 12SL to ECGDeli; 12SL to ECGDeli after a label-free quantile mapping onto the
  12SL distribution.
- **Control.** A prompt with swapped answer letters, which measures the flip rate of a change that carries no clinical
  information.
- **Thresholds.** One threshold per method, set on validation data measured with 12SL and applied unchanged to every
  extractor.
- **Primary endpoint.** The paired flip rate: the share of test recordings whose decision differs between 12SL and
  another extractor.

| Research question | Measured by |
|---|---|
| Does a change of extractor change decisions for the same ECG? | paired flip rate, change in AUROC |
| Does reversing the order of the measurements change decisions? | order flip rate, answer-letter control |
| Is a four-shot prompt more robust than a zero-shot prompt? | paired bootstrap contrasts |
| Does averaging over the two orders reduce flips? | aggregated against single-order flip rate |
| What does the scoring cost? | throughput, time per prompt, peak memory, prompt tokens |

Splits follow the official PTB-XL stratified folds, assigned per patient: folds 1 to 8 for training, fold 9 for
validation, fold 10 for testing. The test fold is not scored until the protocol is frozen and hashed.

## Main result

Test fold, 2,198 recordings, thresholds fixed with 12SL, canonical order. Values from `outputs/tables/test_performance.csv`
and `test_extractor_robustness.csv` (and the `test_replication_*` tables for Phi-4-mini).

| Method | Task | AUROC, 12SL | AUROC, Uni-G | Decisions flipped, 12SL to Uni-G |
|---|---|---|---|---|
| Qwen3-4B, zero-shot | CBBB | 0.811 | 0.806 | 17.3% |
| Qwen3-4B, four-shot | LVH | 0.867 | 0.868 | 7.7% |
| Phi-4-mini, zero-shot (added post hoc) | CBBB | 0.779 | 0.770 | 7.1% |
| Phi-4-mini, four-shot (added post hoc) | LVH | 0.886 | 0.871 | 7.7% |
| Logistic regression | CBBB / LVH | 0.985 / 0.923 | 0.982 / 0.923 | 2.7% / 3.0% |
| Gradient boosting | CBBB / LVH | 0.976 / 0.949 | 0.972 / 0.948 | 2.2% / 3.4% |

The AUROC barely moves, yet the language models change far more individual decisions than the conventional
classifiers. With raw ECGDeli, whose measurements are not comparable with those of 12SL, the picture is different:
the conventional classifiers flip most CBBB decisions. Reversing the order of the measurements also changes many
decisions, and neither demonstrations, order averaging nor label-free harmonisation lowers the flip rates
consistently. The notebook reports all configurations, including the negative results.

## Reproducing the tables and figures without a GPU

The per-record scores of every model are archived, so the evaluation needs no GPU and no model download.

```bash
git clone https://github.com/hamidhosen42/ECG-RobustSLM.git
cd ECG-RobustSLM
python -m venv .venv && source .venv/bin/activate
pip install numpy pandas scipy scikit-learn matplotlib nbclient ipykernel
```

1. Download the archive from Zenodo ([doi:10.5281/zenodo.25122667](https://doi.org/10.5281/zenodo.25122667)) and
   unpack all zip files. They unpack into one folder, `ECG-RobustSLM_protocol_and_scores/`.
2. Copy `protocol_frozen.json`, `scores/`, `logs/` and `colab_run_tables/` from that folder into `outputs/` in the
   repository root.
3. Run the notebook from top to bottom with all `RUN_LLM_*` switches off (the default).

The notebook downloads PTB-XL and PTB-XL+ from PhysioNet, verifies their SHA-256 hashes, checks the configuration
against the frozen protocol hash and regenerates every table (`outputs/tables/`, full precision), every figure
(`outputs/figures/`) and the LaTeX tables and numbers of the paper (`outputs/manuscript/`). It stops if the
configuration no longer matches the frozen protocol. Random seeds are fixed, and `outputs/run_summary.json` records
the package versions of the run.

## Running the full pipeline

The notebook runs locally, on Google Colab or on Kaggle. GPU stages need a T4 or L4 (an L4 or larger for the 4B
model). Stages are switched on in section 1 of the notebook:

| Stage | Hardware | What it does |
|---|---|---|
| audit (always runs) | CPU | data download and checksums, patient-wise split check, extractor agreement, baselines |
| `RUN_LLM_SMOKE` | any | a few prompts per model to check the scoring path |
| `RUN_LLM_PILOT` | GPU | 100 validation records per task; measures throughput |
| `RUN_LLM_CALIBRATION` | GPU | validation calibration set; decision thresholds are fixed here |
| `FREEZE_PROTOCOL` | CPU | writes `outputs/protocol_frozen.json`: configuration, prompts, demonstrations, model revisions, data hashes |
| `RUN_LLM_TEST` | GPU | test fold; refuses to run unless the frozen protocol matches the current configuration |
| `RUN_LLM_REPLICATION` | GPU | one model from another family, added after the test run and analysed separately |

Scores are cached per record, so an interrupted run resumes where it stopped. Package requirements for the GPU stages
are in [`requirements.txt`](requirements.txt).

## Data

The notebook downloads the data from PhysioNet and verifies every file against its published SHA-256 hash. The data
are not redistributed in this repository.

| Dataset | Version | Link | DOI | Licence |
|---|---|---|---|---|
| PTB-XL (metadata, labels, one example waveform) | 1.0.3 | <https://physionet.org/content/ptb-xl/1.0.3/> | [10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45) | CC BY 4.0 |
| PTB-XL+ (feature tables of 12SL, Uni-G, ECGDeli) | 1.0.1 | <https://physionet.org/content/ptb-xl-plus/1.0.1/> | [10.13026/g6h6-7g88](https://doi.org/10.13026/g6h6-7g88) | CC BY 4.0 |

Please cite the datasets when you use this code:

- Wagner P, Strodthoff N, Bousseljot R-D, et al. PTB-XL, a large publicly available electrocardiography dataset.
  *Scientific Data* 7, 154 (2020). <https://doi.org/10.1038/s41597-020-0495-6>
- Strodthoff N, Mehari T, Nagel C, et al. PTB-XL+, a comprehensive electrocardiographic feature dataset.
  *Scientific Data* 10, 279 (2023). <https://doi.org/10.1038/s41597-023-02153-8>

## Models

All models are openly licensed, ungated and loaded from Hugging Face. The frozen protocol pins each to a commit.

| Model | Role | Licence |
|---|---|---|
| [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | frozen protocol | Apache-2.0 |
| [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) | frozen protocol | Apache-2.0 |
| [HuggingFaceTB/SmolLM2-1.7B-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) | frozen protocol | Apache-2.0 |
| [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) | frozen protocol (added after the validation pilot, before the freeze) | Apache-2.0 |
| [microsoft/Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) | added after the test run, analysed separately | MIT |

Calibration and test runs use one GPU type (L4) for every model, with fp16 weights and an fp32 output projection; a
batch with a non-finite logit is re-run in fp32.

## What was fixed in advance and what was added later

The protocol (models, prompts, demonstrations, calibration records, threshold rule, endpoints, contrasts, number of
bootstrap resamples) was serialised and hashed before the test fold was scored. Everything below was added after the
test results were known. It is marked as post hoc in the notebook and is exploratory; none of it changes a score, a
threshold or a pre-specified estimate.

- **Contrast p-values from 100,000 resamples.** The 2,000 resamples of the protocol cannot resolve p-values small
  enough for a Holm adjustment over 120 contrasts. Estimates and intervals still use the frozen 2,000 resamples.
- **Logit-scale order average**, reported next to the pre-specified average of probabilities.
- **Phi-4-mini**, a model from another family, scored with the frozen prompts and threshold rule and analysed as its
  own family of contrasts.
- **Thresholds at 90% specificity** instead of Youden's J, as a sensitivity analysis.
- **Analyses of the flips:** the two directions of the flips, the flip rate after a label-free reset of the threshold
  that restores the share of positive decisions (fitted on the test scores, so a diagnostic and not a deployment
  rule), score margins, and flips by reference label and by change of missingness.
- **Bootstrap-t p-values** for the same contrasts, as a check of the percentile-bootstrap p-values.
- **Comparison of the ECGDeli measurement definitions** with those of the commercial extractors, label-free.
- **Audit of the threshold rule:** ties in Youden's J and boundary cases of the clinical cut-offs.

## Repository layout

```
notebook/ECG_RobustSLM_experiments.ipynb   the analysis, executed, with outputs
requirements.txt                           packages for the GPU stages
README.md
data/        created by the notebook: PhysioNet files, checksum-verified (not tracked)
outputs/     created by the notebook: scores, tables, figures, logs (not tracked; archived on Zenodo)
```

## Citation

A manuscript describing this study is in preparation. Until it is published, please cite the archive:

> Hosen, Md. Hamid. ECG-RobustSLM: frozen protocol, per-record model scores and result tables for a paired study of
> extractor-shift robustness of small language models for ECG classification. Zenodo.
> <https://doi.org/10.5281/zenodo.25122667>

## Changes

- Integrity audit: ties in Youden's J and boundary cases of the clinical cut-offs tabulated; unclustered McNemar
  p-values removed from the supplementary table; colour scale added to the agreement figure.
- Exploratory analyses of the flips, bootstrap-t check of the contrasts, comparison of the ECGDeli definitions,
  further Phi-4-mini endpoints; result tables written with full precision.
- Post-freeze replication with Phi-4-mini; fixed-specificity sensitivity analysis; logit-scale order average;
  contrast p-values from 100,000 resamples.
- Frozen protocol and test run of the four protocol models.
