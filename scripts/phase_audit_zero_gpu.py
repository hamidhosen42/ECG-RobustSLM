#!/usr/bin/env python3
"""
Step 3A — Zero-GPU Exploratory Hardening Addendum (POST HOC / EXPLORATORY)
==========================================================================
Strictly read-only with respect to all mentor-frozen artifacts:
  - Reads:  data/raw/*, outputs/protocol_frozen.json, outputs/scores/**,
            outputs/tables/test_extractor_robustness.csv
  - Writes: outputs/zero_gpu_addendum/*.csv, outputs/zero_gpu_addendum/summary.json

All analyses in this script are explicitly POST HOC / EXPLORATORY audits executed
on CPU after test-fold scoring to evaluate Reviewer-2 stress-test questions (R2, R4,
S28, and inductive label-free recalibration) without modifying any frozen output.
"""

from __future__ import annotations

import ast
import hashlib
import json
import pathlib
import platform
import time
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd
from scipy.stats import binomtest, fisher_exact, kendalltau, rankdata, spearmanr
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, roc_curve
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import sklearn


# ---------------------------------------------------------------------------
# Configuration & Paths
# ---------------------------------------------------------------------------
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "raw"
SCORES_DIR = ROOT / "outputs" / "scores"
FROZEN_PATH = ROOT / "outputs" / "protocol_frozen.json"
FROZEN_ROB_PATH = ROOT / "outputs" / "tables" / "test_extractor_robustness.csv"
OUT_DIR = ROOT / "outputs" / "zero_gpu_addendum"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SEED = 2026
N_BOOT = 2000
REFERENCE = "12sl"
EXTRACTORS = ["12sl", "unig", "ecgdeli"]
HARMONIZED = {"ecgdeli_qm": "ecgdeli"}
ALL_EXTRACTORS = ["12sl", "unig", "ecgdeli", "ecgdeli_qm"]
TASKS = ["CBBB", "LVH"]

RAW_COLS = [
    "RR_Mean_Global", "PR_Int_Global", "P_Dur_Global", "QRS_Dur_Global", "QT_Int_Global",
    "R_Amp_V1", "S_Amp_V1", "R_Amp_V5", "R_Amp_V6", "R_Amp_aVL", "S_Amp_V3", "T_Amp_V5", "T_Amp_V6",
]

PANEL = [
    ("age",     "Age",                                      "years", None),
    ("sex",     "Sex",                                      "",      None),
    ("hr",      "Heart rate",                               "bpm",   "{:.0f}"),
    ("p_dur",   "P-wave duration",                          "ms",    "{:.0f}"),
    ("pr",      "PR interval",                              "ms",    "{:.0f}"),
    ("qrs",     "QRS duration",                             "ms",    "{:.0f}"),
    ("qt",      "QT interval",                              "ms",    "{:.0f}"),
    ("qtc",     "QTc (Bazett)",                             "ms",    "{:.0f}"),
    ("r_v1",    "R-wave amplitude in V1",                   "mV",    "{:.2f}"),
    ("s_v1",    "S-wave depth in V1",                       "mV",    "{:.2f}"),
    ("r_v5",    "R-wave amplitude in V5",                   "mV",    "{:.2f}"),
    ("r_v6",    "R-wave amplitude in V6",                   "mV",    "{:.2f}"),
    ("r_avl",   "R-wave amplitude in aVL",                  "mV",    "{:.2f}"),
    ("s_v3",    "S-wave depth in V3",                       "mV",    "{:.2f}"),
    ("sokolow", "Sokolow-Lyon voltage (SV1 + max RV5/RV6)", "mV",    "{:.2f}"),
    ("cornell", "Cornell voltage (RaVL + SV3)",             "mV",    "{:.2f}"),
    ("t_v5",    "T-wave amplitude in V5",                   "mV",    "{:.2f}"),
    ("t_v6",    "T-wave amplitude in V6",                   "mV",    "{:.2f}"),
]
NUM_KEYS = [k for k, *_ in PANEL]
INT_ROUND_KEYS = [k for k, _, _, fmt in PANEL if fmt == "{:.0f}"]
DEC2_ROUND_KEYS = [k for k, _, _, fmt in PANEL if fmt == "{:.2f}"]

TASK_CODES = {
    "CBBB": ("CLBBB", "CRBBB"),
    "LVH": ("LVH",),
}

DISCRIMINATING_LLMS = [
    "Qwen3-4B-Instruct-2507",
    "Phi-4-mini-instruct",
]


# ---------------------------------------------------------------------------
# Core Helper Functions (Exact Parity with Mentor Notebook)
# ---------------------------------------------------------------------------
def sigmoid(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    return 1.0 / (1.0 + np.exp(-np.clip(x, -500.0, 500.0)))


def auroc(y: np.ndarray, s: np.ndarray) -> float:
    y = np.asarray(y, dtype=bool)
    s = np.asarray(s, dtype=float)
    n1 = int(y.sum())
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return np.nan
    r = rankdata(s)
    return float((r[y].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def youden_threshold(y: np.ndarray, s: np.ndarray) -> float:
    y = np.asarray(y, dtype=int)
    s = np.asarray(s, dtype=float)
    if y.sum() == 0 or y.sum() == len(y):
        return np.nan
    fpr, tpr, thr = roc_curve(y, s)
    return float(thr[np.argmax(tpr - fpr)])


def matched_threshold(s_shift: np.ndarray, k: int) -> float:
    """Exact notebook matched_threshold: choose threshold giving positive count closest to k (tie -> higher)."""
    s_shift = np.asarray(s_shift, dtype=float)
    u = np.unique(s_shift)[::-1]
    cnt = len(s_shift) - np.searchsorted(np.sort(s_shift), u, side="left")
    cand = np.concatenate([[np.inf], u])
    cnt = np.concatenate([[0], cnt])
    return float(cand[np.argmin(np.abs(cnt - k))])


def ece_10bin(y: np.ndarray, p: np.ndarray, n_bins: int = 10) -> float:
    """Standard 10-bin uniform-width Expected Calibration Error on [0, 1]."""
    y = np.asarray(y, dtype=float)
    p = np.clip(np.asarray(p, dtype=float), 0.0, 1.0)
    edges = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    n = len(y)
    for i in range(n_bins):
        lo, hi = edges[i], edges[i + 1]
        if i == n_bins - 1:
            mask = (p >= lo) & (p <= hi)
        else:
            mask = (p >= lo) & (p < hi)
        cnt = int(mask.sum())
        if cnt > 0:
            acc = float(y[mask].mean())
            conf = float(p[mask].mean())
            ece += (cnt / n) * abs(acc - conf)
    return float(ece)


def rule_score(task: str, f: pd.DataFrame) -> pd.Series:
    if task == "CBBB":
        s = f["qrs"] - 120.0
    elif task == "LVH":
        corn_cut = np.where(f["sex"] == 1, 2.0, 2.8)
        s = np.fmax(f["sokolow"] / 3.5, (f["cornell"] - 1e-9) / corn_cut) - 1.0
    else:
        raise KeyError(task)
    return pd.Series(s, index=f.index).fillna(-1e6)


def quantile_map(src_fit: np.ndarray, tgt_fit: np.ndarray, x: np.ndarray, n_q: int = 1001) -> np.ndarray:
    qs = np.linspace(0, 1, n_q)
    knots = pd.DataFrame(
        {"s": np.nanquantile(src_fit, qs), "t": np.nanquantile(tgt_fit, qs)}
    ).groupby("s")["t"].mean()
    out = np.interp(x, knots.index.to_numpy(), knots.to_numpy())
    return np.where(np.isnan(x), np.nan, out)


def derive_features(r: pd.DataFrame, meta: pd.DataFrame) -> pd.DataFrame:
    r = r.copy()
    for c in ["PR_Int_Global", "P_Dur_Global", "QRS_Dur_Global", "QT_Int_Global"]:
        r.loc[r[c] <= 0, c] = np.nan
    bad_rr = ~r["RR_Mean_Global"].between(200, 3000)
    r.loc[bad_rr, "RR_Mean_Global"] = np.nan
    f = pd.DataFrame(index=r.index)
    f["age"] = meta["age"].reindex(r.index).clip(upper=90)
    f["sex"] = meta["sex"].reindex(r.index)
    f["hr"] = 60000.0 / r["RR_Mean_Global"]
    f["p_dur"] = r["P_Dur_Global"]
    f["pr"] = r["PR_Int_Global"]
    f["qrs"] = r["QRS_Dur_Global"]
    f["qt"] = r["QT_Int_Global"]
    f["qtc"] = r["QT_Int_Global"] / np.sqrt(r["RR_Mean_Global"] / 1000.0)
    f["r_v1"] = r["R_Amp_V1"]
    f["s_v1"] = r["S_Amp_V1"].abs()
    f["r_v5"] = r["R_Amp_V5"]
    f["r_v6"] = r["R_Amp_V6"]
    f["r_avl"] = r["R_Amp_aVL"]
    f["s_v3"] = r["S_Amp_V3"].abs()
    f["sokolow"] = f["s_v1"] + np.fmax(f["r_v5"], f["r_v6"])
    f["cornell"] = f["r_avl"] + f["s_v3"]
    f["t_v5"] = r["T_Amp_V5"]
    f["t_v6"] = r["T_Amp_V6"]
    return f[NUM_KEYS]


def round_like_prompt(df: pd.DataFrame) -> pd.DataFrame:
    """Apply exact SLM text-serialization precision (int age, 1 bpm/1 ms, 0.01 mV)."""
    out = df.copy()
    out["age"] = out["age"].apply(lambda v: np.nan if pd.isna(v) else float(int(v)))
    out["sex"] = out["sex"].apply(lambda v: np.nan if pd.isna(v) else float(int(v)))
    for k in INT_ROUND_KEYS:
        out[k] = out[k].apply(lambda v: np.nan if (pd.isna(v) or not np.isfinite(v)) else float(f"{v:.0f}"))
    for k in DEC2_ROUND_KEYS:
        out[k] = out[k].apply(lambda v: np.nan if (pd.isna(v) or not np.isfinite(v)) else float(f"{v:.2f}"))
    return out


def make_patient_boot_indices(patient_ids: np.ndarray, n_boot: int = N_BOOT, seed: int = SEED) -> List[np.ndarray]:
    rng = np.random.default_rng(seed)
    uniq, inv = np.unique(np.asarray(patient_ids), return_inverse=True)
    members = [[] for _ in uniq]
    for i, g in enumerate(inv):
        members[g].append(i)
    members_arr = [np.array(m, dtype=int) for m in members]
    return [
        np.concatenate([members_arr[g] for g in rng.integers(0, len(uniq), len(uniq))])
        for _ in range(n_boot)
    ]


def boot_mean_ci(arr: np.ndarray, boot_idx: List[np.ndarray]) -> Tuple[float, float]:
    vals = np.array([arr[ix].mean() for ix in boot_idx], dtype=float)
    vals = vals[np.isfinite(vals)]
    if len(vals) == 0:
        return (np.nan, np.nan)
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5)))


def load_llm_csv(split: str, model: str, task: str, extractor: str, order: str, shots: int) -> pd.DataFrame:
    path = SCORES_DIR / split / model / f"{task}__{extractor}__{order}__k{shots}.csv"
    df = pd.read_csv(path).drop_duplicates("ecg_id").set_index("ecg_id")
    df["p_yes"] = sigmoid(df["d"].to_numpy(dtype=float))
    return df


def make_ml_models(seed: int = SEED) -> Dict[str, object]:
    return {
        "LR": make_pipeline(
            SimpleImputer(strategy="median"),
            StandardScaler(),
            LogisticRegression(max_iter=5000, class_weight="balanced", random_state=seed),
        ),
        "HGB": HistGradientBoostingClassifier(
            max_iter=300, learning_rate=0.05, class_weight="balanced", random_state=seed
        ),
    }


def metrics_at_threshold(y: np.ndarray, s: np.ndarray, thr: float) -> Dict[str, float]:
    y_b = np.asarray(y, dtype=bool)
    pred = np.asarray(s, dtype=float) >= thr
    tp = int((pred & y_b).sum())
    tn = int((~pred & ~y_b).sum())
    fp = int((pred & ~y_b).sum())
    fn = int((~pred & y_b).sum())
    sens = tp / (tp + fn) if (tp + fn) else np.nan
    spec = tn / (tn + fp) if (tn + fp) else np.nan
    acc = (tp + tn) / len(y_b)
    return dict(
        pos_rate=float(pred.mean()),
        sensitivity=float(sens),
        specificity=float(spec),
        accuracy=float(acc),
        balanced_accuracy=float(np.nanmean([sens, spec])),
    )


# ---------------------------------------------------------------------------
# Data Loading & SHA-256 LF Audit
# ---------------------------------------------------------------------------
def verify_lf_checksums() -> pd.DataFrame:
    manifest = []
    for sums_file, base in [
        (DATA_DIR / "ptbxl" / "SHA256SUMS.meta.txt", DATA_DIR / "ptbxl"),
        (DATA_DIR / "ptbxlplus" / "SHA256SUMS.features.txt", DATA_DIR / "ptbxlplus"),
    ]:
        for line in sums_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            expected, rel = line.split()
            p = base / rel
            raw = p.read_bytes()
            lf = raw.replace(b"\r\n", b"\n")
            manifest.append(
                dict(
                    file=str(p.relative_to(ROOT)).replace("\\", "/"),
                    expected_sha256=expected,
                    raw_sha256=hashlib.sha256(raw).hexdigest(),
                    lf_sha256=hashlib.sha256(lf).hexdigest(),
                    crlf_lines=int(raw.count(b"\r\n")),
                    raw_match=bool(hashlib.sha256(raw).hexdigest() == expected),
                    lf_match=bool(hashlib.sha256(lf).hexdigest() == expected),
                )
            )
    df = pd.DataFrame(manifest)
    df.to_csv(OUT_DIR / "00_sha256_lf_verification.csv", index=False)
    return df


def load_cohort_and_features():
    db = pd.read_csv(DATA_DIR / "ptbxl" / "ptbxl_database.csv", index_col="ecg_id")
    scp = pd.read_csv(DATA_DIR / "ptbxl" / "scp_statements.csv", index_col=0)
    db["scp"] = db["scp_codes"].apply(ast.literal_eval)
    for t, codes in TASK_CODES.items():
        db[f"y_{t}"] = db["scp"].apply(lambda c, k=codes: int(any(x in c for x in k)))
        db[f"uncertain_{t}"] = db["scp"].apply(
            lambda c, k=codes: int(any(x in c for x in k) and not any(c.get(x, 0) >= 100 for x in k))
        )
    db["split"] = np.select(
        [db["strat_fold"] <= 8, db["strat_fold"] == 9, db["strat_fold"] == 10],
        ["train", "val", "test"],
        default="?",
    )
    assert (db["split"] != "?").all()

    raw = {}
    for e in EXTRACTORS:
        p = DATA_DIR / "ptbxlplus" / "features" / f"{e}_features.csv"
        df = pd.read_csv(p, usecols=lambda c: c in set(RAW_COLS) | {"ecg_id"}, encoding="utf-8-sig")
        raw[e] = df.set_index("ecg_id")[RAW_COLS].astype(float)

    train_idx = db.index[db["split"] == "train"]
    even_idx = train_idx[(db.loc[train_idx, "patient_id"].astype(int) % 2) == 0]
    odd_idx = train_idx[(db.loc[train_idx, "patient_id"].astype(int) % 2) == 1]
    for h_name, src in HARMONIZED.items():
        h = raw[src].copy()
        for c in RAW_COLS:
            sf = raw[src][c].reindex(even_idx).to_numpy(float)
            tf = raw[REFERENCE][c].reindex(odd_idx).to_numpy(float)
            h[c] = quantile_map(sf[np.isfinite(sf)], tf[np.isfinite(tf)], raw[src][c].to_numpy(float))
        raw[h_name] = h

    paired_ids = db.index
    for e in EXTRACTORS:
        paired_ids = paired_ids.intersection(raw[e].index)
    cohort = db.loc[paired_ids].copy()

    feats_float = {e: derive_features(raw[e].loc[paired_ids], cohort) for e in ALL_EXTRACTORS}
    feats_round = {e: round_like_prompt(feats_float[e]) for e in ALL_EXTRACTORS}

    frozen = json.loads(FROZEN_PATH.read_text(encoding="utf-8"))
    calib_ids = {t: np.array(frozen["protocol"]["calibration_ids"][t], dtype=int) for t in TASKS}

    return cohort, scp, feats_float, feats_round, calib_ids


# ---------------------------------------------------------------------------
# Analysis 1: Equalized Baselines (R4)
# ---------------------------------------------------------------------------
def run_analysis_1(cohort, feats_float, feats_round, calib_ids, test_boot_idx):
    print("Running Analysis 1: Equalized Baselines (R4)...")
    frozen_rob = pd.read_csv(FROZEN_ROB_PATH)

    ids_train = cohort.index[cohort["split"] == "train"]
    ids_val = cohort.index[cohort["split"] == "val"]
    ids_test = cohort.index[cohort["split"] == "test"]

    rows = []
    cached_ml_scores = {}  # (task, model_name, variant) -> dict(val_12sl, val_unig, ..., test_12sl, ...)

    for task in TASKS:
        y_tr = cohort.loc[ids_train, f"y_{task}"].to_numpy(int)
        y_va_full = cohort.loc[ids_val, f"y_{task}"].to_numpy(int)
        cal_ids = calib_ids[task]
        y_va_cal = cohort.loc[cal_ids, f"y_{task}"].to_numpy(int)
        y_te = cohort.loc[ids_test, f"y_{task}"].to_numpy(int)

        for feat_mode, feats in [("float", feats_float), ("rounded_prompt", feats_round)]:
            X_tr = feats[REFERENCE].loc[ids_train, NUM_KEYS].to_numpy(float)
            models = make_ml_models(SEED)
            for m_name, mdl in models.items():
                mdl.fit(X_tr, y_tr)
                val_scores_full = {
                    e: pd.Series(mdl.predict_proba(feats[e].loc[ids_val, NUM_KEYS].to_numpy(float))[:, 1], index=ids_val)
                    for e in ALL_EXTRACTORS
                }
                test_scores = {
                    e: pd.Series(mdl.predict_proba(feats[e].loc[ids_test, NUM_KEYS].to_numpy(float))[:, 1], index=ids_test)
                    for e in ALL_EXTRACTORS
                }

                for cal_mode in ["val_full_2183", "val_sub_327_600"]:
                    variant = f"{feat_mode}__{cal_mode}"
                    if cal_mode == "val_full_2183":
                        thr = youden_threshold(y_va_full, val_scores_full[REFERENCE].to_numpy())
                        n_cal = len(ids_val)
                    else:
                        thr = youden_threshold(y_va_cal, val_scores_full[REFERENCE].loc[cal_ids].to_numpy())
                        n_cal = len(cal_ids)

                    cached_ml_scores[(task, m_name, variant)] = dict(
                        val_scores_full=val_scores_full,
                        test_scores=test_scores,
                        thr=thr,
                        cal_ids=ids_val.to_numpy() if cal_mode == "val_full_2183" else cal_ids,
                    )

                    s_ref = test_scores[REFERENCE].to_numpy()
                    d_ref = s_ref >= thr
                    auc_ref = auroc(y_te, s_ref)
                    m_ref = metrics_at_threshold(y_te, s_ref, thr)

                    for e_shift in ["unig", "ecgdeli", "ecgdeli_qm"]:
                        s_sh = test_scores[e_shift].to_numpy()
                        d_sh = s_sh >= thr
                        flips = (d_ref != d_sh).astype(float)
                        fr = float(flips.mean())
                        lo, hi = boot_mean_ci(flips, test_boot_idx)
                        auc_sh = auroc(y_te, s_sh)
                        m_sh = metrics_at_threshold(y_te, s_sh, thr)

                        # Lookup frozen reference flip rate
                        sub_f = frozen_rob[
                            (frozen_rob["task"] == task)
                            & (frozen_rob["method"] == f"{m_name}@12sl")
                            & (frozen_rob["pair"] == f"12sl->{e_shift}")
                        ]
                        frozen_flip = float(sub_f["flip_rate"].iloc[0]) if len(sub_f) else np.nan
                        rows.append(
                            dict(
                                analysis="post_hoc_exploratory_equalized_baselines",
                                task=task,
                                method=f"{m_name}@12sl",
                                feat_precision=feat_mode,
                                calib_set=cal_mode,
                                n_calib=n_cal,
                                pair=f"12sl->{e_shift}",
                                threshold=thr,
                                auroc_12sl=auc_ref,
                                auroc_shift=auc_sh,
                                pos_rate_12sl=m_ref["pos_rate"],
                                pos_rate_shift=m_sh["pos_rate"],
                                sens_12sl=m_ref["sensitivity"],
                                spec_12sl=m_ref["specificity"],
                                flip_rate=fr,
                                flip_ci_lo=lo,
                                flip_ci_hi=hi,
                                frozen_table_flip_rate=frozen_flip,
                                delta_vs_frozen_pp=100.0 * (fr - frozen_flip) if np.isfinite(frozen_flip) else np.nan,
                                sklearn_version=sklearn.__version__,
                            )
                        )

    # Add reference LLM rows (Qwen3-4B & Phi-4-mini canonical k0/k4) for direct comparison
    for task in TASKS:
        y_te = cohort.loc[ids_test, f"y_{task}"].to_numpy(int)
        cal_ids = calib_ids[task]
        y_va_cal = cohort.loc[cal_ids, f"y_{task}"].to_numpy(int)
        for model in DISCRIMINATING_LLMS:
            for k in [0, 4]:
                v_ref = load_llm_csv("val", model, task, REFERENCE, "canonical", k).loc[cal_ids]
                thr = youden_threshold(y_va_cal, v_ref["p_yes"].to_numpy())
                t_ref = load_llm_csv("test", model, task, REFERENCE, "canonical", k).loc[ids_test]
                s_ref = t_ref["p_yes"].to_numpy()
                d_ref = s_ref >= thr
                auc_ref = auroc(y_te, s_ref)
                m_ref = metrics_at_threshold(y_te, s_ref, thr)
                for e_shift in ["unig", "ecgdeli", "ecgdeli_qm"]:
                    t_sh = load_llm_csv("test", model, task, e_shift, "canonical", k).loc[ids_test]
                    s_sh = t_sh["p_yes"].to_numpy()
                    d_sh = s_sh >= thr
                    flips = (d_ref != d_sh).astype(float)
                    fr = float(flips.mean())
                    lo, hi = boot_mean_ci(flips, test_boot_idx)
                    rows.append(
                        dict(
                            analysis="post_hoc_exploratory_equalized_baselines",
                            task=task,
                            method=f"LLM:{model}:k{k}:canonical",
                            feat_precision="rounded_prompt",
                            calib_set="val_sub_327_600",
                            n_calib=len(cal_ids),
                            pair=f"12sl->{e_shift}",
                            threshold=thr,
                            auroc_12sl=auc_ref,
                            auroc_shift=auroc(y_te, s_sh),
                            pos_rate_12sl=m_ref["pos_rate"],
                            pos_rate_shift=float(d_sh.mean()),
                            sens_12sl=m_ref["sensitivity"],
                            spec_12sl=m_ref["specificity"],
                            flip_rate=fr,
                            flip_ci_lo=lo,
                            flip_ci_hi=hi,
                            frozen_table_flip_rate=fr,
                            delta_vs_frozen_pp=0.0,
                            sklearn_version=sklearn.__version__,
                        )
                    )

    df = pd.DataFrame(rows)
    df.to_csv(OUT_DIR / "01_equalized_baselines.csv", index=False, float_format="%.10g")
    return df, cached_ml_scores


# ---------------------------------------------------------------------------
# Analysis 2: Two-Stage Unconditional Bootstrap (R4)
# ---------------------------------------------------------------------------
def run_analysis_2(cohort, calib_ids, cached_ml_scores, test_boot_idx):
    print("Running Analysis 2: Two-Stage Unconditional Bootstrap (R4, B=2000)...")
    ids_val_full = cohort.index[cohort["split"] == "val"]
    ids_test = cohort.index[cohort["split"] == "test"]

    # Build deterministic validation patient boot indices for full val (2,183) and each task's subsample (327/600)
    val_boot_full = make_patient_boot_indices(cohort.loc[ids_val_full, "patient_id"].to_numpy(), N_BOOT, SEED + 100)
    val_boot_sub = {
        t: make_patient_boot_indices(cohort.loc[calib_ids[t], "patient_id"].to_numpy(), N_BOOT, SEED + 200 + i)
        for i, t in enumerate(TASKS)
    }

    rows = []
    contrast_rows = []

    for task in TASKS:
        cal_ids = calib_ids[task]
        y_va_full = cohort.loc[ids_val_full, f"y_{task}"].to_numpy(int)
        y_va_sub = cohort.loc[cal_ids, f"y_{task}"].to_numpy(int)

        # Assemble (method_label, val_12sl_arr, y_val_arr, val_boot_idx, test_12sl_arr, test_shift_dict)
        entries = []
        # LR full-val, LR equalized-sub, HGB full-val, HGB equalized-sub
        for m_name in ["LR", "HGB"]:
            c_full = cached_ml_scores[(task, m_name, "float__val_full_2183")]
            entries.append((
                f"{m_name}@12sl (val=2183, float)",
                c_full["val_scores_full"][REFERENCE].to_numpy(),
                y_va_full,
                val_boot_full,
                c_full["test_scores"][REFERENCE].to_numpy(),
                {e: c_full["test_scores"][e].to_numpy() for e in ["unig", "ecgdeli", "ecgdeli_qm"]},
            ))
            c_eq = cached_ml_scores[(task, m_name, "rounded_prompt__val_sub_327_600")]
            entries.append((
                f"{m_name}@12sl (val={len(cal_ids)}, rounded)",
                c_eq["val_scores_full"][REFERENCE].loc[cal_ids].to_numpy(),
                y_va_sub,
                val_boot_sub[task],
                c_eq["test_scores"][REFERENCE].to_numpy(),
                {e: c_eq["test_scores"][e].to_numpy() for e in ["unig", "ecgdeli", "ecgdeli_qm"]},
            ))

        for model in DISCRIMINATING_LLMS:
            for k in [0, 4]:
                v_ref = load_llm_csv("val", model, task, REFERENCE, "canonical", k).loc[cal_ids]["p_yes"].to_numpy()
                t_ref = load_llm_csv("test", model, task, REFERENCE, "canonical", k).loc[ids_test]["p_yes"].to_numpy()
                t_sh = {
                    e: load_llm_csv("test", model, task, e, "canonical", k).loc[ids_test]["p_yes"].to_numpy()
                    for e in ["unig", "ecgdeli", "ecgdeli_qm"]
                }
                entries.append((f"LLM:{model}:k{k}:canonical", v_ref, y_va_sub, val_boot_sub[task], t_ref, t_sh))

        # Compute conditional & unconditional bootstrap distributions for each entry
        uncond_boot_store = {}  # (method_label, shift_ext) -> np.ndarray(N_BOOT)
        cond_boot_store = {}

        for label, v_s, y_v, v_bidx, t_ref, t_sh_dict in entries:
            thr_obs = youden_threshold(y_v, v_s)
            # Precompute B resampled thresholds from validation patients
            thrs_b = np.empty(N_BOOT, dtype=float)
            for b in range(N_BOOT):
                vix = v_bidx[b]
                thrs_b[b] = youden_threshold(y_v[vix], v_s[vix])

            thr_valid = np.isfinite(thrs_b)
            thr_sd = float(np.nanstd(thrs_b))
            thr_iqr = float(np.nanpercentile(thrs_b[thr_valid], 75) - np.nanpercentile(thrs_b[thr_valid], 25))

            for e_shift in ["unig", "ecgdeli", "ecgdeli_qm"]:
                t_sh = t_sh_dict[e_shift]
                flips_obs = ((t_ref >= thr_obs) != (t_sh >= thr_obs)).astype(float)
                fr_obs = float(flips_obs.mean())

                cond_vals = np.empty(N_BOOT, dtype=float)
                uncond_vals = np.empty(N_BOOT, dtype=float)
                for b in range(N_BOOT):
                    tix = test_boot_idx[b]
                    cond_vals[b] = flips_obs[tix].mean()
                    tb = thrs_b[b]
                    if np.isfinite(tb):
                        uncond_vals[b] = ((t_ref[tix] >= tb) != (t_sh[tix] >= tb)).mean()
                    else:
                        uncond_vals[b] = np.nan

                cond_lo, cond_hi = float(np.percentile(cond_vals, 2.5)), float(np.percentile(cond_vals, 97.5))
                u_ok = uncond_vals[np.isfinite(uncond_vals)]
                uncond_lo, uncond_hi = float(np.percentile(u_ok, 2.5)), float(np.percentile(u_ok, 97.5))
                cond_w = cond_hi - cond_lo
                uncond_w = uncond_hi - uncond_lo
                ratio = uncond_w / cond_w if cond_w > 0 else np.nan

                uncond_boot_store[(label, e_shift)] = uncond_vals
                cond_boot_store[(label, e_shift)] = cond_vals

                rows.append(
                    dict(
                        analysis="post_hoc_exploratory_two_stage_bootstrap",
                        task=task,
                        method=label,
                        pair=f"12sl->{e_shift}",
                        n_boot=N_BOOT,
                        thr_obs=thr_obs,
                        thr_boot_sd=thr_sd,
                        thr_boot_iqr=thr_iqr,
                        flip_rate=fr_obs,
                        cond_ci_lo=cond_lo,
                        cond_ci_hi=cond_hi,
                        cond_ci_width_pp=100.0 * cond_w,
                        uncond_ci_lo=uncond_lo,
                        uncond_ci_hi=uncond_hi,
                        uncond_ci_width_pp=100.0 * uncond_w,
                        width_inflation_ratio=ratio,
                    )
                )

        # Paired unconditional contrasts: SLM - LR (both LR full-val and LR equalized-sub) on 12sl->unig
        lr_full_lbl = "LR@12sl (val=2183, float)"
        lr_eq_lbl = f"LR@12sl (val={len(cal_ids)}, rounded)"
        for model in DISCRIMINATING_LLMS:
            for k in [0, 4]:
                slm_lbl = f"LLM:{model}:k{k}:canonical"
                for lr_lbl in [lr_full_lbl, lr_eq_lbl]:
                    for e_shift in ["unig"]:
                        d_cond = cond_boot_store[(slm_lbl, e_shift)] - cond_boot_store[(lr_lbl, e_shift)]
                        d_uncond = uncond_boot_store[(slm_lbl, e_shift)] - uncond_boot_store[(lr_lbl, e_shift)]
                        d_u_ok = d_uncond[np.isfinite(d_uncond)]
                        # Point diff
                        p_slm = [r["flip_rate"] for r in rows if r["task"] == task and r["method"] == slm_lbl and r["pair"] == f"12sl->{e_shift}"][0]
                        p_lr = [r["flip_rate"] for r in rows if r["task"] == task and r["method"] == lr_lbl and r["pair"] == f"12sl->{e_shift}"][0]
                        diff_obs = p_slm - p_lr
                        c_lo, c_hi = float(np.percentile(d_cond, 2.5)), float(np.percentile(d_cond, 97.5))
                        u_lo, u_hi = float(np.percentile(d_u_ok, 2.5)), float(np.percentile(d_u_ok, 97.5))
                        p_uncond = float(min(1.0, 2.0 * (min((d_u_ok <= 0).sum(), (d_u_ok >= 0).sum()) + 1) / (len(d_u_ok) + 1)))
                        contrast_rows.append(
                            dict(
                                analysis="post_hoc_exploratory_two_stage_contrast",
                                task=task,
                                slm_method=slm_lbl,
                                comparator=lr_lbl,
                                pair=f"12sl->{e_shift}",
                                diff_obs_pp=100.0 * diff_obs,
                                cond_ci_lo_pp=100.0 * c_lo,
                                cond_ci_hi_pp=100.0 * c_hi,
                                uncond_ci_lo_pp=100.0 * u_lo,
                                uncond_ci_hi_pp=100.0 * u_hi,
                                uncond_excludes_zero=bool(u_lo > 0 or u_hi < 0),
                                uncond_boot_p=p_uncond,
                            )
                        )

    df_res = pd.DataFrame(rows)
    df_ctr = pd.DataFrame(contrast_rows)
    df_res.to_csv(OUT_DIR / "02a_two_stage_bootstrap.csv", index=False, float_format="%.10g")
    df_ctr.to_csv(OUT_DIR / "02b_two_stage_contrasts.csv", index=False, float_format="%.10g")
    return df_res, df_ctr


# ---------------------------------------------------------------------------
# Analysis 3: Inductive Label-Free Recalibration (Replaces Transductive Reset)
# ---------------------------------------------------------------------------
def run_analysis_3(cohort, feats_float, calib_ids, cached_ml_scores, test_boot_idx):
    print("Running Analysis 3: Inductive Label-Free Recalibration...")
    ids_val_full = cohort.index[cohort["split"] == "val"]
    ids_test = cohort.index[cohort["split"] == "test"]

    rows = []
    for task in TASKS:
        cal_ids = calib_ids[task]
        y_va_sub = cohort.loc[cal_ids, f"y_{task}"].to_numpy(int)
        y_te = cohort.loc[ids_test, f"y_{task}"].to_numpy(int)

        # Build list of (method_name, val_scores_dict, test_scores_dict, thr_12sl, val_n)
        methods = []
        # Rule
        val_rule = {e: rule_score(task, feats_float[e].loc[ids_val_full]).to_numpy() for e in ALL_EXTRACTORS}
        test_rule = {e: rule_score(task, feats_float[e].loc[ids_test]).to_numpy() for e in ALL_EXTRACTORS}
        methods.append(("Rule", val_rule, test_rule, 0.0, len(ids_val_full)))

        # LR & HGB (full val)
        for m_name in ["LR", "HGB"]:
            c_full = cached_ml_scores[(task, m_name, "float__val_full_2183")]
            methods.append((
                f"{m_name}@12sl",
                {e: c_full["val_scores_full"][e].to_numpy() for e in ALL_EXTRACTORS},
                {e: c_full["test_scores"][e].to_numpy() for e in ALL_EXTRACTORS},
                c_full["thr"],
                len(ids_val_full),
            ))

        # Discriminating LLMs (val calibration subset)
        for model in DISCRIMINATING_LLMS:
            for k in [0, 4]:
                v_dict = {e: load_llm_csv("val", model, task, e, "canonical", k).loc[cal_ids]["p_yes"].to_numpy() for e in ALL_EXTRACTORS}
                t_dict = {e: load_llm_csv("test", model, task, e, "canonical", k).loc[ids_test]["p_yes"].to_numpy() for e in ALL_EXTRACTORS}
                thr = youden_threshold(y_va_sub, v_dict[REFERENCE])
                methods.append((f"LLM:{model}:k{k}:canonical", v_dict, t_dict, thr, len(cal_ids)))

        for m_label, v_dict, t_dict, thr_ref, val_n in methods:
            v_ref = v_dict[REFERENCE]
            k_val_pos = int((v_ref >= thr_ref).sum())

            t_ref = t_dict[REFERENCE]
            d_ref = t_ref >= thr_ref
            k_test_pos = int(d_ref.sum())
            m_ref = metrics_at_threshold(y_te, t_ref, thr_ref)

            for e_shift in ["unig", "ecgdeli", "ecgdeli_qm"]:
                v_sh = v_dict[e_shift]
                t_sh = t_dict[e_shift]

                # 1. Fixed threshold (unadjusted)
                d_fix = t_sh >= thr_ref
                flips_fix = (d_ref != d_fix).astype(float)
                fr_fix = float(flips_fix.mean())
                m_fix = metrics_at_threshold(y_te, t_sh, thr_ref)

                # 2. Inductive label-free threshold fitted ONLY on unlabeled val shifted scores
                thr_ind = matched_threshold(v_sh, k_val_pos)
                d_ind = t_sh >= thr_ind
                flips_ind = (d_ref != d_ind).astype(float)
                fr_ind = float(flips_ind.mean())
                ind_lo, ind_hi = boot_mean_ci(flips_ind, test_boot_idx)
                m_ind = metrics_at_threshold(y_te, t_sh, thr_ind)

                # 3. Transductive (oracle test-fold positive-rate match, matching S21)
                thr_trans = matched_threshold(t_sh, k_test_pos)
                d_trans = t_sh >= thr_trans
                flips_trans = (d_ref != d_trans).astype(float)
                fr_trans = float(flips_trans.mean())

                rows.append(
                    dict(
                        analysis="post_hoc_exploratory_inductive_recalibration",
                        task=task,
                        method=m_label,
                        pair=f"12sl->{e_shift}",
                        val_n_unlabeled=val_n,
                        val_pos_rate_12sl=k_val_pos / val_n,
                        thr_fixed_12sl=thr_ref,
                        thr_inductive_val=thr_ind,
                        thr_transductive_test=thr_trans,
                        test_pos_rate_12sl=m_ref["pos_rate"],
                        test_pos_rate_fixed=m_fix["pos_rate"],
                        test_pos_rate_inductive=m_ind["pos_rate"],
                        flip_fixed=fr_fix,
                        flip_inductive=fr_ind,
                        flip_inductive_ci_lo=ind_lo,
                        flip_inductive_ci_hi=ind_hi,
                        flip_transductive=fr_trans,
                        delta_inductive_vs_fixed_pp=100.0 * (fr_ind - fr_fix),
                        sens_12sl=m_ref["sensitivity"],
                        spec_12sl=m_ref["specificity"],
                        acc_12sl=m_ref["accuracy"],
                        sens_fixed=m_fix["sensitivity"],
                        spec_fixed=m_fix["specificity"],
                        acc_fixed=m_fix["accuracy"],
                        sens_inductive=m_ind["sensitivity"],
                        spec_inductive=m_ind["specificity"],
                        acc_inductive=m_ind["accuracy"],
                    )
                )

    df = pd.DataFrame(rows)
    df.to_csv(OUT_DIR / "03_inductive_recalibration.csv", index=False, float_format="%.10g")
    return df


# ---------------------------------------------------------------------------
# Analysis 4: m_AB Format-Leak Stratification & Threshold-Free Diagnostics (R2)
# ---------------------------------------------------------------------------
def run_analysis_4(cohort, calib_ids, cached_ml_scores, test_boot_idx):
    print("Running Analysis 4: m_AB Format-Leak Stratification & Threshold-Free Diagnostics (R2)...")
    ids_test = cohort.index[cohort["split"] == "test"]

    # 4a. m_AB Stratification for Qwen3-4B zero-shot (CBBB primary, LVH secondary)
    mab_rows = []
    model = "Qwen3-4B-Instruct-2507"
    for task in TASKS:
        cal_ids = calib_ids[task]
        y_va = cohort.loc[cal_ids, f"y_{task}"].to_numpy(int)
        y_te = cohort.loc[ids_test, f"y_{task}"].to_numpy(int)

        v_can = load_llm_csv("val", model, task, REFERENCE, "canonical", 0).loc[cal_ids]
        v_rev = load_llm_csv("val", model, task, REFERENCE, "reversed", 0).loc[cal_ids]
        v_swp = load_llm_csv("val", model, task, REFERENCE, "canonical-swapAB", 0).loc[cal_ids]

        thr_can = youden_threshold(y_va, v_can["p_yes"].to_numpy())
        thr_rev = youden_threshold(y_va, v_rev["p_yes"].to_numpy())
        thr_swp = youden_threshold(y_va, v_swp["p_yes"].to_numpy())

        t_12sl = load_llm_csv("test", model, task, REFERENCE, "canonical", 0).loc[ids_test]
        t_unig = load_llm_csv("test", model, task, "unig", "canonical", 0).loc[ids_test]
        t_rev = load_llm_csv("test", model, task, REFERENCE, "reversed", 0).loc[ids_test]
        t_swp = load_llm_csv("test", model, task, REFERENCE, "canonical-swapAB", 0).loc[ids_test]

        s_12sl = t_12sl["p_yes"].to_numpy()
        s_unig = t_unig["p_yes"].to_numpy()
        s_rev = t_rev["p_yes"].to_numpy()
        s_swp = t_swp["p_yes"].to_numpy()

        d_12sl = s_12sl >= thr_can
        d_unig = s_unig >= thr_can
        d_rev_own = s_rev >= thr_rev
        d_rev_shared = s_rev >= thr_can
        d_swp_own = s_swp >= thr_swp

        flip_unig = (d_12sl != d_unig).astype(float)
        flip_ord_own = (d_12sl != d_rev_own).astype(float)
        flip_ord_shared = (d_12sl != d_rev_shared).astype(float)
        flip_swp = (d_12sl != d_swp_own).astype(float)

        mab_12sl = t_12sl["ab_mass"].to_numpy()
        mab_min_pair = np.minimum(mab_12sl, t_unig["ab_mass"].to_numpy())

        for strat_def, mab_vec in [("12sl_canonical_mAB", mab_12sl), ("min_pair_12sl_unig_mAB", mab_min_pair)]:
            buckets = [
                ("all", np.ones(len(ids_test), dtype=bool)),
                (">=0.8", mab_vec >= 0.8),
                ("0.5-0.8", (mab_vec >= 0.5) & (mab_vec < 0.8)),
                ("<0.5", mab_vec < 0.5),
            ]
            for b_name, mask in buckets:
                n_b = int(mask.sum())
                if n_b == 0:
                    continue
                # Patient-clustered bootstrap within the bucket (using full test boot indices restricted to mask)
                def sub_ci(arr):
                    vals = []
                    for ix in test_boot_idx:
                        m_ix = mask[ix]
                        if m_ix.any():
                            vals.append(arr[ix][m_ix].mean())
                    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))) if vals else (np.nan, np.nan)

                u_lo, u_hi = sub_ci(flip_unig)
                o_lo, o_hi = sub_ci(flip_ord_own)
                s_lo, s_hi = sub_ci(flip_swp)
                mab_rows.append(
                    dict(
                        analysis="post_hoc_exploratory_mab_stratification",
                        task=task,
                        model=model,
                        shots=0,
                        stratification_basis=strat_def,
                        mab_bucket=b_name,
                        n=n_b,
                        share_of_test=n_b / len(ids_test),
                        n_pos=int(y_te[mask].sum()),
                        mean_mab_12sl=float(mab_12sl[mask].mean()),
                        auroc_12sl=auroc(y_te[mask], s_12sl[mask]),
                        flip_12sl_unig=float(flip_unig[mask].mean()),
                        flip_12sl_unig_lo=u_lo,
                        flip_12sl_unig_hi=u_hi,
                        flip_order_own_thr=float(flip_ord_own[mask].mean()),
                        flip_order_own_lo=o_lo,
                        flip_order_own_hi=o_hi,
                        flip_order_shared_can_thr=float(flip_ord_shared[mask].mean()),
                        flip_swapAB_own_thr=float(flip_swp[mask].mean()),
                        flip_swapAB_lo=s_lo,
                        flip_swapAB_hi=s_hi,
                    )
                )

    df_mab = pd.DataFrame(mab_rows)
    df_mab.to_csv(OUT_DIR / "04a_mab_stratification.csv", index=False, float_format="%.10g")

    # 4b. Threshold-Free Rank Stability, Calibration (Brier, ECE), McNemar Net-Accuracy CIs, Fixed-Thr Order Flips
    diag_rows = []
    for task in TASKS:
        cal_ids = calib_ids[task]
        y_va_sub = cohort.loc[cal_ids, f"y_{task}"].to_numpy(int)
        y_te = cohort.loc[ids_test, f"y_{task}"].to_numpy(int)

        eval_items = []
        # LR & HGB (full val)
        for m_name in ["LR", "HGB"]:
            c_full = cached_ml_scores[(task, m_name, "float__val_full_2183")]
            eval_items.append((
                f"{m_name}@12sl",
                c_full["test_scores"][REFERENCE].to_numpy(),
                c_full["test_scores"]["unig"].to_numpy(),
                c_full["thr"],
                None,
                None,
            ))

        # Qwen3-4B & Phi-4-mini (k0, k4 canonical)
        for m_llm in DISCRIMINATING_LLMS:
            for k in [0, 4]:
                v_can = load_llm_csv("val", m_llm, task, REFERENCE, "canonical", k).loc[cal_ids]["p_yes"].to_numpy()
                v_rev = load_llm_csv("val", m_llm, task, REFERENCE, "reversed", k).loc[cal_ids]["p_yes"].to_numpy()
                thr_can = youden_threshold(y_va_sub, v_can)
                thr_rev = youden_threshold(y_va_sub, v_rev)
                t_12sl = load_llm_csv("test", m_llm, task, REFERENCE, "canonical", k).loc[ids_test]["p_yes"].to_numpy()
                t_unig = load_llm_csv("test", m_llm, task, "unig", "canonical", k).loc[ids_test]["p_yes"].to_numpy()
                t_rev = load_llm_csv("test", m_llm, task, REFERENCE, "reversed", k).loc[ids_test]["p_yes"].to_numpy()
                eval_items.append((f"LLM:{m_llm}:k{k}:canonical", t_12sl, t_unig, thr_can, t_rev, thr_rev))

        for m_label, s_12sl, s_unig, thr, s_rev, thr_rev in eval_items:
            rho = float(spearmanr(s_12sl, s_unig).statistic)
            ktau = float(kendalltau(s_12sl, s_unig).statistic)
            brier_12 = float(brier_score_loss(y_te, np.clip(s_12sl, 0.0, 1.0)))
            brier_ug = float(brier_score_loss(y_te, np.clip(s_unig, 0.0, 1.0)))
            ece_12 = ece_10bin(y_te, s_12sl)
            ece_ug = ece_10bin(y_te, s_unig)

            d_12 = (s_12sl >= thr).astype(int)
            d_ug = (s_unig >= thr).astype(int)
            corr_12 = (d_12 == y_te).astype(int)
            corr_ug = (d_ug == y_te).astype(int)
            c2w = int(((corr_12 == 1) & (corr_ug == 0)).sum())  # lost correct
            w2c = int(((corr_12 == 0) & (corr_ug == 1)).sum())  # gained correct
            n_disc = c2w + w2c
            mcnemar_p = float(binomtest(min(c2w, w2c), n_disc, 0.5).pvalue) if n_disc > 0 else 1.0

            dacc_vec = (corr_ug - corr_12).astype(float)
            dacc_pt = float(dacc_vec.mean())
            dacc_lo, dacc_hi = boot_mean_ci(dacc_vec, test_boot_idx)

            ord_own = float(((s_12sl >= thr) != (s_rev >= thr_rev)).mean()) if s_rev is not None else np.nan
            ord_shared = float(((s_12sl >= thr) != (s_rev >= thr)).mean()) if s_rev is not None else np.nan

            diag_rows.append(
                dict(
                    analysis="post_hoc_exploratory_threshold_free_and_calibration",
                    task=task,
                    method=m_label,
                    spearman_12sl_unig=rho,
                    kendall_12sl_unig=ktau,
                    brier_12sl=brier_12,
                    brier_unig=brier_ug,
                    ece10_12sl=ece_12,
                    ece10_unig=ece_ug,
                    acc_12sl=float(corr_12.mean()),
                    acc_unig=float(corr_ug.mean()),
                    correct_to_wrong=c2w,
                    wrong_to_correct=w2c,
                    net_correct_gain=w2c - c2w,
                    dacc_pp=100.0 * dacc_pt,
                    dacc_ci_lo_pp=100.0 * dacc_lo,
                    dacc_ci_hi_pp=100.0 * dacc_hi,
                    mcnemar_exact_p=mcnemar_p,
                    order_flip_own_thr=ord_own,
                    order_flip_shared_can_thr=ord_shared,
                )
            )

    df_diag = pd.DataFrame(diag_rows)
    df_diag.to_csv(OUT_DIR / "04b_threshold_free_and_calibration.csv", index=False, float_format="%.10g")
    return df_mab, df_diag


# ---------------------------------------------------------------------------
# Analysis 5: Changed-Missingness Rhythm Cross-Tab (S28)
# ---------------------------------------------------------------------------
def run_analysis_5(cohort, scp, feats_float, calib_ids, cached_ml_scores):
    print("Running Analysis 5: Changed-Missingness Rhythm Cross-Tab (S28)...")
    ids_test = cohort.index[cohort["split"] == "test"]
    f12 = feats_float["12sl"].loc[ids_test, NUM_KEYS]
    fug = feats_float["unig"].loc[ids_test, NUM_KEYS]

    mch_mat = f12.isna().to_numpy() != fug.isna().to_numpy()
    mch = mch_mat.any(axis=1)
    n_mch = int(mch.sum())
    n_same = int((~mch).sum())
    print(f"  Test changed-missingness records (12SL vs Uni-G): {n_mch} / {len(ids_test)} (unchanged: {n_same})")

    # Feature breakdown of missingness changes
    feat_rows = []
    for j, k in enumerate(NUM_KEYS):
        c12_na = int(f12[k].isna().sum())
        cug_na = int(fug[k].isna().sum())
        c_diff = int(mch_mat[:, j].sum())
        if c_diff > 0:
            feat_rows.append(dict(feature=k, n_missing_12sl=c12_na, n_missing_unig=cug_na, n_changed=c_diff))
    pd.DataFrame(feat_rows).to_csv(OUT_DIR / "05a_missingness_feature_drivers.csv", index=False)

    # Identify all rhythm SCP codes from scp_statements.csv
    rhythm_codes = list(scp.index[scp["rhythm"] == 1.0])
    test_scp = cohort.loc[ids_test, "scp"]

    rhythm_rows = []
    # Individual rhythm codes + meaningful clinical composites
    composites = {
        "ANY_AFIB_AFLT": lambda c: ("AFIB" in c) or ("AFLT" in c),
        "ANY_AFIB_AFLT_PACE": lambda c: ("AFIB" in c) or ("AFLT" in c) or ("PACE" in c),
        "NON_SR_RHYTHM": lambda c: not any(k in c for k in ("SR", "SARRH", "SBRAD", "STACH")),
        "SR_FAMILY (SR/SARRH/SBRAD/STACH)": lambda c: any(k in c for k in ("SR", "SARRH", "SBRAD", "STACH")),
        "NO_RHYTHM_CODE_RECORDED": lambda c: not any(k in c for k in rhythm_codes),
    }

    checks = [(code, (lambda c, cd=code: cd in c), "scp_rhythm") for code in rhythm_codes] + [
        (name, fn, "composite") for name, fn in composites.items()
    ]

    for label, fn, kind in checks:
        has_code = test_scp.apply(fn).to_numpy(bool)
        a = int((mch & has_code).sum())        # changed & code
        b = int((mch & ~has_code).sum())       # changed & no code
        c = int((~mch & has_code).sum())       # same & code
        d = int((~mch & ~has_code).sum())      # same & no code
        odds_r, p_val = fisher_exact([[a, b], [c, d]])
        rhythm_rows.append(
            dict(
                analysis="post_hoc_exploratory_missingness_rhythm_crosstab",
                category=kind,
                rhythm_code=label,
                n_total_test=int(has_code.sum()),
                n_in_changed_211=a,
                pct_of_changed_211=100.0 * a / n_mch,
                n_in_unchanged_1987=c,
                pct_of_unchanged_1987=100.0 * c / n_same,
                pct_of_code_with_changed_miss=100.0 * a / max(int(has_code.sum()), 1),
                odds_ratio=float(odds_r),
                fisher_exact_p=float(p_val),
            )
        )

    df_rhythm = pd.DataFrame(rhythm_rows).sort_values(["category", "n_in_changed_211"], ascending=[True, False])
    df_rhythm.to_csv(OUT_DIR / "05b_missingness_rhythm_crosstab.csv", index=False, float_format="%.10g")

    # Flip-rate gaps stratified by changed-missingness AND AFIB/AFLT/PACE vs SR-family
    is_afib_pace = test_scp.apply(composites["ANY_AFIB_AFLT_PACE"]).to_numpy(bool)
    is_sr_fam = test_scp.apply(composites["SR_FAMILY (SR/SARRH/SBRAD/STACH)"]).to_numpy(bool)

    gap_rows = []
    for task in TASKS:
        cal_ids = calib_ids[task]
        y_va_sub = cohort.loc[cal_ids, f"y_{task}"].to_numpy(int)

        method_pairs = []
        # Rule
        r12 = rule_score(task, feats_float["12sl"].loc[ids_test]).to_numpy()
        rug = rule_score(task, feats_float["unig"].loc[ids_test]).to_numpy()
        method_pairs.append(("Rule", (r12 >= 0.0) != (rug >= 0.0)))
        # LR & HGB
        for m_name in ["LR", "HGB"]:
            c_full = cached_ml_scores[(task, m_name, "float__val_full_2183")]
            thr = c_full["thr"]
            s12 = c_full["test_scores"]["12sl"].to_numpy()
            sug = c_full["test_scores"]["unig"].to_numpy()
            method_pairs.append((f"{m_name}@12sl", (s12 >= thr) != (sug >= thr)))
        # Discriminating LLMs
        for m_llm in DISCRIMINATING_LLMS:
            for k in [0, 4]:
                v12 = load_llm_csv("val", m_llm, task, REFERENCE, "canonical", k).loc[cal_ids]["p_yes"].to_numpy()
                thr = youden_threshold(y_va_sub, v12)
                s12 = load_llm_csv("test", m_llm, task, REFERENCE, "canonical", k).loc[ids_test]["p_yes"].to_numpy()
                sug = load_llm_csv("test", m_llm, task, "unig", "canonical", k).loc[ids_test]["p_yes"].to_numpy()
                method_pairs.append((f"LLM:{m_llm}:k{k}:canonical", (s12 >= thr) != (sug >= thr)))

        for m_label, fl in method_pairs:
            fl = fl.astype(float)
            # 4 mutually exclusive cells: (changed vs same) x (AFIB/AFLT/PACE vs non-AFIB/AFLT/PACE)
            c_af = mch & is_afib_pace
            c_noaf = mch & ~is_afib_pace
            s_af = (~mch) & is_afib_pace
            s_noaf = (~mch) & ~is_afib_pace
            gap_rows.append(
                dict(
                    analysis="post_hoc_exploratory_missingness_flip_gaps",
                    task=task,
                    method=m_label,
                    flip_all=float(fl.mean()),
                    flip_changed_miss_211=float(fl[mch].mean()),
                    flip_unchanged_miss_1987=float(fl[~mch].mean()),
                    gap_changed_minus_unchanged_pp=100.0 * float(fl[mch].mean() - fl[~mch].mean()),
                    flip_afib_aflt_pace=float(fl[is_afib_pace].mean()),
                    flip_sr_family=float(fl[is_sr_fam].mean()),
                    n_changed_and_afib_pace=int(c_af.sum()),
                    flip_changed_and_afib_pace=float(fl[c_af].mean()) if c_af.any() else np.nan,
                    n_changed_non_afib_pace=int(c_noaf.sum()),
                    flip_changed_non_afib_pace=float(fl[c_noaf].mean()) if c_noaf.any() else np.nan,
                    n_same_and_afib_pace=int(s_af.sum()),
                    flip_same_and_afib_pace=float(fl[s_af].mean()) if s_af.any() else np.nan,
                    n_same_non_afib_pace=int(s_noaf.sum()),
                    flip_same_non_afib_pace=float(fl[s_noaf].mean()) if s_noaf.any() else np.nan,
                )
            )

    df_gaps = pd.DataFrame(gap_rows)
    df_gaps.to_csv(OUT_DIR / "05c_missingness_flip_gaps.csv", index=False, float_format="%.10g")
    return df_rhythm, df_gaps


# ---------------------------------------------------------------------------
# Main Entry Point
# ---------------------------------------------------------------------------
def main():
    t0 = time.perf_counter()
    print("=== Step 3A: Zero-GPU Exploratory Hardening Addendum (POST HOC / EXPLORATORY) ===")
    print(f"Environment: Python {platform.python_version()} | numpy {np.__version__} | pandas {pd.__version__} | sklearn {sklearn.__version__}")

    df_sha = verify_lf_checksums()
    print(f"SHA-256 check: raw_match={df_sha['raw_match'].sum()}/{len(df_sha)}, lf_match={df_sha['lf_match'].sum()}/{len(df_sha)}")

    cohort, scp, feats_float, feats_round, calib_ids = load_cohort_and_features()
    ids_test = cohort.index[cohort["split"] == "test"]
    test_boot_idx = make_patient_boot_indices(cohort.loc[ids_test, "patient_id"].to_numpy(), N_BOOT, SEED)

    df1, cached_ml_scores = run_analysis_1(cohort, feats_float, feats_round, calib_ids, test_boot_idx)
    df2a, df2b = run_analysis_2(cohort, calib_ids, cached_ml_scores, test_boot_idx)
    df3 = run_analysis_3(cohort, feats_float, calib_ids, cached_ml_scores, test_boot_idx)
    df4a, df4b = run_analysis_4(cohort, calib_ids, cached_ml_scores, test_boot_idx)
    df5b, df5c = run_analysis_5(cohort, scp, feats_float, calib_ids, cached_ml_scores)

    elapsed = time.perf_counter() - t0
    meta = dict(
        status="post_hoc_exploratory",
        elapsed_seconds=round(elapsed, 2),
        seed=SEED,
        n_boot=N_BOOT,
        python_version=platform.python_version(),
        numpy_version=np.__version__,
        pandas_version=pd.__version__,
        sklearn_version=sklearn.__version__,
        sha256_raw_matches=int(df_sha["raw_match"].sum()),
        sha256_lf_matches=int(df_sha["lf_match"].sum()),
        outputs_written=sorted([p.name for p in OUT_DIR.glob("*.csv")]),
    )
    (OUT_DIR / "run_metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"\nDone in {elapsed:.2f}s. Wrote {len(meta['outputs_written'])} CSVs + run_metadata.json to {OUT_DIR}")


if __name__ == "__main__":
    main()
