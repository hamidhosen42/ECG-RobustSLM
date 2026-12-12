# ECG-RobustSLM

Extractor-shift robustness of small language models for ECG classification: a paired study of prompt order and
training-free aggregation on PTB-XL / PTB-XL+.

> Status: experiments and analysis complete. The notebook in `notebook/` is the executed final run.

## Overview

PTB-XL+ provides measurements of the same ECG recordings from three feature extractors: GE 12SL, Uni-G and the
open-source ECGDeli. This makes a paired test possible: give a model the same ECG measured by a different algorithm and
see whether its prediction changes.

- **Models:** frozen, small instruction-tuned language models (0.5B–4B parameters). No fine-tuning and no text
  generation. Each prompt is scored by a single forward pass, using the next-token logits of `A` (yes) and `B` (no).
- **Input:** a compact panel of ECG measurements serialised as text, in a canonical order or in reversed order.
  Prompts are zero-shot or four-shot.
- **Tasks:** complete bundle branch block and left ventricular hypertrophy. First-degree AV block is available as an
  option.
- **Baselines:** published clinical criteria, logistic regression and histogram gradient boosting.
- **Shift conditions:**
  - 12SL → Uni-G
  - 12SL → ECGDeli
  - 12SL → ECGDeli after a label-free quantile mapping onto the 12SL distribution
- **Controls:** a prompt with swapped answer letters, which measures the flip rate caused by a change that carries no
  information.

| Research question | Measured by |
|---|---|
| Does changing the extractor change predictions for the same ECG? | paired flip rate, ΔAUROC, McNemar |
| Does reversing the measurement order change predictions? | order flip rate, mean absolute Δp |
| Zero-shot vs four-shot robustness | paired bootstrap contrasts |
| Does averaging the two prompt orders reduce flips? | aggregated vs single-order flip rate |
| Compute cost | throughput, latency, peak VRAM, prompt tokens |

## Running

Everything is in one notebook, [`notebook/ECG_RobustSLM_experiments.ipynb`](notebook/ECG_RobustSLM_experiments.ipynb).
It runs locally or on Google Colab or Kaggle; GPU stages need a T4 or L4 (an L4 or larger for the 4B model). Opened
locally from the `notebook/` folder, it reads `data/` and writes `outputs/` in the repository root.

The committed notebook keeps the outputs of its final evaluation run: the GPU stages are off, so it reads the cached
test-fold scores, checks them against the frozen protocol and regenerates every table and figure on CPU.

Stages are switched on in section 1 of the notebook:

| Stage | Hardware | What it does |
|---|---|---|
| audit (always runs) | CPU | data download and checksums, patient-wise split check, extractor agreement, validation baselines |
| `RUN_LLM_SMOKE` | any | a few prompts per model to check the scoring path |
| `RUN_LLM_PILOT` | GPU | 100 validation records per task; measures throughput and projects the full runtime |
| `RUN_LLM_CALIBRATION` | GPU | validation calibration set; decision thresholds are fixed here |
| `FREEZE_PROTOCOL` | CPU | writes `outputs/protocol_frozen.json`: config, prompts, demonstrations, model revisions and data hashes |
| `RUN_LLM_TEST` | GPU | test fold; refuses to run unless the frozen protocol matches the current configuration |
| `RUN_LLM_REPLICATION` | GPU | one model from another family, added after the test run; same records, prompts and threshold rule, analysed in its own section |

Splits follow the official PTB-XL stratified folds: folds 1–8 for training, fold 9 for validation and fold 10 for
testing. Folds are assigned per patient. The test fold is not evaluated until the protocol is frozen, and LLM scores
are cached per record, so an interrupted run resumes where it stopped.

All results are written to `outputs/`: per-record scores in `scores/`, result tables as CSV in `tables/`, figures as
PDF and PNG in `figures/`, and run logs in `logs/`. After the test run, the last section of the notebook also writes
every number and table used in the paper as LaTeX (`outputs/manuscript/`), formatted from the CSV tables and nothing
else.

The following were added after the test run and are not part of the frozen protocol; all are marked in the notebook
and are exploratory:

- The p-values of the pre-specified contrasts use 100,000 patient-level bootstrap resamples (`N_BOOT_P`), because the
  2,000 resamples fixed in the protocol cannot resolve p-values small enough for a Holm adjustment over 120 contrasts.
  All estimates and confidence intervals still use the frozen 2,000 resamples.
- An exploratory order average on the logit scale (`aggl`) is reported next to the pre-specified average of
  probabilities. No pre-specified contrast uses it.
- A replication with a model from another family,
  [microsoft/Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) (`REPLICATION_MODELS`). Its
  model and revision were fixed before any of its scores were computed. It is scored with the frozen prompts, records
  and threshold rule, reported in separate tables, and its contrasts form their own family with a separate Holm
  adjustment. The frozen model list and the 120 pre-specified contrasts are unchanged.
- An exploratory sensitivity analysis with thresholds at 90% specificity on the validation negatives instead of
  Youden's J (`SPEC_TARGET`). No pre-specified result uses these thresholds.
- Analyses of the flips from the saved scores (section 14e): the two directions of the flips and the change in the
  share of positive decisions; the flip rate after a label-free reset of the threshold that restores this share
  (fitted on the test scores, so a diagnostic and not a deployment rule); score margins; flips among positive and
  negative recordings; and flips among recordings in which the two extractors differ in which items are missing.
- A second set of p-values for the same contrasts from a null-centred bootstrap-t with a patient-level standard error
  (`cluster_boot_t_p`), reported next to the percentile-bootstrap p-values. The significance marks still follow the
  percentile p-values.
- A label-free comparison of the ECGDeli measurement definitions with those of the commercial extractors
  (section 14f), from the feature description and the feature tables released with PTB-XL+.
- Further endpoints of Phi-4-mini from its saved scores. No model was scored again for any of these additions.

## Reproducing the tables and figures without a GPU

The per-record scores of every model are cached, so the evaluation needs no GPU and no model download:

1. Install the packages in `requirements.txt` (Python 3.12).
2. Put the archived run outputs (scores, frozen protocol, logs) under `outputs/`; without them the notebook runs only
   the audit and the baselines.
3. Leave all `RUN_LLM_*` switches off and run the notebook from top to bottom. It downloads PTB-XL and PTB-XL+ from
   PhysioNet, verifies their SHA-256 hashes, checks the cached scores against `outputs/protocol_frozen.json`, and
   writes every table (`outputs/tables/`, full precision), figure (`outputs/figures/`) and the LaTeX tables and
   numbers of the paper (`outputs/manuscript/`). This takes about a quarter of an hour on a laptop.

The notebook stops if the configuration no longer matches the frozen protocol. Random seeds are fixed (`SEED`), and
`outputs/run_summary.json` records the package versions of the run. Result tables are written with full precision;
numbers are rounded only when they are formatted for the paper.

## Changes

- Final analysis pass: exploratory analyses of the flips, bootstrap-t check of the contrasts, comparison of the
  ECGDeli definitions, further Phi-4-mini endpoints; result tables written with full precision (one supplementary
  table had rounded its flip rates twice); the AUROC heat map moved to the supplement and the figures renumbered.
- Post-freeze replication with Phi-4-mini; fixed-specificity sensitivity analysis; logit-scale order average;
  contrast p-values from 100,000 resamples.
- Frozen protocol and test run of the four protocol models.

## Data

The notebook downloads the data from PhysioNet and verifies every file against its published SHA-256 hash:

- [PTB-XL v1.0.3](https://physionet.org/content/ptb-xl/1.0.3/) (https://doi.org/10.13026/kfzx-aw45): metadata and
  labels, and the waveform of one recording, which is shown in the example figure and used for nothing else
- [PTB-XL+ v1.0.1](https://physionet.org/content/ptb-xl-plus/1.0.1/) (https://doi.org/10.13026/g6h6-7g88): extractor
  feature tables

Both are distributed under CC BY 4.0. The data are not redistributed in this repository.

- Wagner P, Strodthoff N, Bousseljot R-D, et al. PTB-XL, a large publicly available electrocardiography dataset.
  *Scientific Data* 7, 154 (2020). https://doi.org/10.1038/s41597-020-0495-6
- Strodthoff N, Mehari T, Nagel C, et al. PTB-XL+, a comprehensive electrocardiographic feature dataset.
  *Scientific Data* 10, 279 (2023). https://doi.org/10.1038/s41597-023-02153-8

## Models

All are ungated and loaded from Hugging Face:

- [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [HuggingFaceTB/SmolLM2-1.7B-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct)
- [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)

Qwen3-4B was added after the validation pilot and before the freeze. On the pilot records the three smaller models
were at or below chance for bundle branch block, so a stronger small model was needed to test whether a model that
uses the measurements is robust to a change of extractor. The frozen protocol pins each model to a Hugging Face
commit. Calibration and test runs use one GPU type (L4) for every model, with fp16 weights and an fp32 output
projection; a batch with a non-finite logit is re-run in fp32.
