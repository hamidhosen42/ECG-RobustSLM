# Reproducing and verifying the results

No GPU, no model download and no account are needed. Time: about 15 minutes on a laptop.

## 1. Get the code, the archive and the data

```bash
git clone https://github.com/hamidhosen42/ECG-RobustSLM.git
cd ECG-RobustSLM
python3.12 -m venv .venv && source .venv/bin/activate
pip install numpy pandas scipy scikit-learn matplotlib nbclient ipykernel
```

Download all files of the Zenodo archive, version 2.0.0 (doi:10.5281/zenodo.25127742), unpack every zip, and copy
`protocol_frozen.json`, `scores/`, `logs/` and `colab_run_tables/` from the unpacked folder
`ECG-RobustSLM_protocol_and_scores/` into `outputs/` in the repository.

The notebook downloads PTB-XL 1.0.3 and PTB-XL+ 1.0.1 from PhysioNet itself and checks every file against its
published SHA-256 hash.

## 2. Check the frozen protocol and the scores before running

```bash
shasum -a 256 outputs/protocol_frozen.json
# 770952e43374b73230bb1e1224464babb87d9918deed33f356ee14ee160f7555
find outputs/scores -type f | sort | xargs shasum -a 256 | shasum -a 256
# 847b4f85df11c590f7b3404c79602d9310eeb0191fb326cd3a44d1b35bbc6961   (360 files)
```

## 3. Regenerate every table and figure

Open `notebook/ECG_RobustSLM_experiments.ipynb` and run all cells with the `RUN_LLM_*` switches off (the default),
or run it headless:

```bash
cd notebook && jupyter nbconvert --to notebook --execute ECG_RobustSLM_experiments.ipynb --output /tmp/run.ipynb && cd ..
```

It stops if the configuration does not reproduce the frozen protocol hash. Outputs: `outputs/tables/` (full precision),
`outputs/figures/`, and `outputs/manuscript/` (the LaTeX tables and every number cited in the paper, as
`results_macros.tex`).

Compare `outputs/manuscript/results_macros.tex` with `manuscript_tables/results_macros.tex` in the archive: they should
be identical.

## 4. Independent checks (do not use the analysis code)

Run, from the repository root:

- `verification/independent_verification.ipynb`: recomputes the cohort, labels, thresholds, AUROCs, decisions, flip
  rates, the algebraic relations of the paper, the Holm adjustments and the contrast differences from the raw
  PhysioNet tables and the score files, and compares them with `outputs/tables/`. Writes `integrity_checks.csv` and
  `independent_recomputation.csv`.
- `verification/result_provenance.ipynb`: traces every number cited in `main.tex` to its full-precision source value
  and writes `RESULT_PROVENANCE.csv`.

## What was run on 2026-12-12

- The analysis notebook ran from top to bottom on a CPU (35 code cells, no error, 500 s) in an environment where
  torch, transformers, accelerate and huggingface_hub could not be found or imported, writing to a separate output
  folder. All 8,726 numbers of `results_macros.tex`, all 28 result tables of the test run and all LaTeX tables were
  identical to the reported outputs. (Four `val_*.csv` files in `outputs/tables/` come from the development run on the
  validation split and are not written by the test run.)
- The independent verification: 80 checks, 118,757 comparisons, no failure.
- The provenance check: all 294 numbers cited in the main text verified.
