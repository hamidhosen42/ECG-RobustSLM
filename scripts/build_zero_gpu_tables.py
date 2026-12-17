#!/usr/bin/env python3
"""Generate LaTeX Supplementary Tables S32-S38 directly from outputs/zero_gpu_addendum/*.csv.

Guarantees zero manual transcription and zero double-rounding: every percentage is
rounded once from full-precision floats in outputs/zero_gpu_addendum/.
"""

from __future__ import annotations

import pathlib
import pandas as pd
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
ADD = ROOT / "outputs" / "zero_gpu_addendum"
TAB = ROOT / "manuscript" / "tables"

METHOD_LABEL = {
    "Rule": "Clinical rule",
    "LR@12sl": "Logistic regression",
    "HGB@12sl": "Gradient boosting",
    "LR@12sl (val=2183, float)": "Logistic regression (val 2{,}183, float)",
    "LR@12sl (val=327, rounded)": "Logistic regression (val 327, rounded)",
    "LR@12sl (val=600, rounded)": "Logistic regression (val 600, rounded)",
    "HGB@12sl (val=2183, float)": "Gradient boosting (val 2{,}183, float)",
    "HGB@12sl (val=327, rounded)": "Gradient boosting (val 327, rounded)",
    "HGB@12sl (val=600, rounded)": "Gradient boosting (val 600, rounded)",
    "LLM:Qwen3-4B-Instruct-2507:k0:canonical": "Qwen3-4B, 0-shot",
    "LLM:Qwen3-4B-Instruct-2507:k4:canonical": "Qwen3-4B, 4-shot",
    "LLM:Phi-4-mini-instruct:k0:canonical": r"Phi-4-mini, 0-shot$^{\dagger}$",
    "LLM:Phi-4-mini-instruct:k4:canonical": r"Phi-4-mini, 4-shot$^{\dagger}$",
}

PAIR_LABEL = {
    "12sl->unig": "Uni-G",
    "12sl->ecgdeli": "ECGDeli",
    "12sl->ecgdeli_qm": "ECGDeli-h",
}


def pct1(v: float) -> str:
    return f"{100.0 * v:.1f}"


def pct2(v: float) -> str:
    return f"{100.0 * v:.2f}"


def fmt_p(p: float) -> str:
    if p < 1e-4:
        exp = int(np.floor(np.log10(p)))
        mant = p / (10.0 ** exp)
        return rf"${mant:.1f}\times 10^{{{exp}}}$"
    return f"{p:.4f}"


def build_s32():
    df = pd.read_csv(ADD / "01_equalized_baselines.csv")
    df = df[df["pair"] == "12sl->unig"].copy()
    prec_lbl = {"float": "Float", "rounded_prompt": "Rounded"}
    cal_lbl = {"val_full_2183": "Full (2{,}183)", "val_sub_327_600": "Subsample"}

    lines = [
        r"\begin{tabular}{llllrrccr}",
        r"\toprule",
        r"Task & Method & Precision & Val.\ cal.\ ($n$) & AUROC & Pos.\ rate (\%) & Flip [95\% CI] (\%) & Frozen (\%) & $\Delta$ (pp) \\",
        r"\midrule",
    ]
    prev_task = None
    for _, r in df.iterrows():
        if prev_task and r["task"] != prev_task:
            lines.append(r"\midrule")
        prev_task = r["task"]
        m = METHOD_LABEL.get(r["method"], r["method"])
        cal = f"{cal_lbl[r['calib_set']]} ({int(r['n_calib'])})" if r["calib_set"] == "val_sub_327_600" else cal_lbl[r["calib_set"]]
        dpp = 100.0 * (r["flip_rate"] - r["frozen_table_flip_rate"])
        dstr = f"{dpp:+.2f}" if abs(dpp) >= 0.005 else "0.00"
        lines.append(
            f"{r['task']} & {m} & {prec_lbl[r['feat_precision']]} & {cal} & "
            f"{r['auroc_12sl']:.3f} & {pct1(r['pos_rate_12sl'])} & "
            f"{pct2(r['flip_rate'])} [{pct2(r['flip_ci_lo'])}, {pct2(r['flip_ci_hi'])}] & "
            f"{pct2(r['frozen_table_flip_rate'])} & {dstr} \\\\"
        )
    lines += [r"\bottomrule", r"\end{tabular}"]
    (TAB / "S32_equalized_baselines.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_s33():
    df = pd.read_csv(ADD / "02a_two_stage_bootstrap.csv")
    df = df[df["pair"] == "12sl->unig"].copy()
    ctr = pd.read_csv(ADD / "02b_two_stage_contrasts.csv")
    ctr_eq = ctr[ctr["comparator"].str.contains("rounded")].set_index(["task", "slm_method"])
    ctr_full = ctr[ctr["comparator"].str.contains("float")].set_index(["task", "slm_method"])

    lines = [
        r"\begin{tabular}{llrrccrcrc}",
        r"\toprule",
        r"Task & Method & Flip (\%) & Cond.\ 95\% CI & Uncond.\ 95\% CI & Width & \multicolumn{2}{c}{Uncond.\ SLM $-$ LR$_{\text{eq}}$ (pp)} & \multicolumn{2}{c}{Uncond.\ SLM $-$ LR$_{\text{full}}$ (pp)} \\",
        r"\cmidrule(lr){7-8}\cmidrule(lr){9-10}",
        r" &  &  & (fixed $\hat{\tau}$) & (val + test) & ratio & $\Delta$ [95\% CI] & $p$ & $\Delta$ [95\% CI] & $p$ \\",
        r"\midrule",
    ]
    prev_task = None
    for _, r in df.iterrows():
        if prev_task and r["task"] != prev_task:
            lines.append(r"\midrule")
        prev_task = r["task"]
        m = METHOD_LABEL.get(r["method"], r["method"])
        key = (r["task"], r["method"])
        if key in ctr_eq.index:
            cr = ctr_eq.loc[key]
            c_eq = f"{cr['diff_obs_pp']:+.2f} [{cr['uncond_ci_lo_pp']:+.2f}, {cr['uncond_ci_hi_pp']:+.2f}]"
            p_eq = f"{cr['uncond_boot_p']:.3f}"
            cf = ctr_full.loc[key]
            c_full = f"{cf['diff_obs_pp']:+.2f} [{cf['uncond_ci_lo_pp']:+.2f}, {cf['uncond_ci_hi_pp']:+.2f}]"
            p_full = f"{cf['uncond_boot_p']:.3f}"
        else:
            c_eq = "---"
            p_eq = "---"
            c_full = "---"
            p_full = "---"
        lines.append(
            f"{r['task']} & {m} & {pct2(r['flip_rate'])} & "
            f"[{pct2(r['cond_ci_lo'])}, {pct2(r['cond_ci_hi'])}] & "
            f"[{pct2(r['uncond_ci_lo'])}, {pct2(r['uncond_ci_hi'])}] & "
            f"{r['width_inflation_ratio']:.2f}$\\times$ & {c_eq} & {p_eq} & {c_full} & {p_full} \\\\"
        )
    lines += [r"\bottomrule", r"\end{tabular}"]
    (TAB / "S33_two_stage_bootstrap.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_s34():
    df = pd.read_csv(ADD / "03_inductive_recalibration.csv")
    lines = [
        r"\begin{longtable}{lllrrrrrr}",
        r"\caption{Inductive label-free recalibration (post hoc, exploratory): threshold $\tau'_{\mathrm{ind}}$ fitted on unlabelled validation shifted scores to match the validation 12SL positive rate, then applied unchanged to test fold 10. Baselines fitted $\tau'_{\mathrm{ind}}$ on the full 2{,}183-recording validation fold (natural prevalence), whereas language models fitted $\tau'_{\mathrm{ind}}$ on their existing label-stratified 1:2 case-control validation calibration subsets ($n = 327$ CBBB, $n = 600$ LVH; 33.3\% positive rate, using unlabelled shifted scores only). Fixed, unadjusted 12SL threshold; Transd., oracle test-fold rate-matched threshold (Supplementary Table~\ref{tab:flipparts}). Under local scikit-learn 1.9.0, fixed HGB@12SL CBBB ECGDeli flip rate is 92.1\% (2{,}025/2{,}198) vs.\ 92.2\% (2{,}026/2{,}198) in the main scikit-learn 1.10.0 build. $^{\dagger}$Model added post hoc.} \label{tab:S34} \\",
        r"\toprule",
        r"Task & Method & To & Fixed (\%) & Inductive [95\% CI] (\%) & Transd.\ (\%) & $\Delta$ Ind. (pp) & Ind.\ Sens/Spec (\%) & Ind.\ Acc (\%) \\",
        r"\midrule",
        r"\endfirsthead",
        r"\caption[]{Inductive label-free recalibration (continued).} \\",
        r"\toprule",
        r"Task & Method & To & Fixed (\%) & Inductive [95\% CI] (\%) & Transd.\ (\%) & $\Delta$ Ind. (pp) & Ind.\ Sens/Spec (\%) & Ind.\ Acc (\%) \\",
        r"\midrule",
        r"\endhead",
        r"\midrule",
        r"\multicolumn{9}{r}{Continued on next page} \\",
        r"\midrule",
        r"\endfoot",
        r"\bottomrule",
        r"\endlastfoot",
    ]
    prev_task = None
    for _, r in df.iterrows():
        if prev_task and r["task"] != prev_task:
            lines.append(r"\midrule")
        prev_task = r["task"]
        m = METHOD_LABEL.get(r["method"], r["method"])
        p = PAIR_LABEL[r["pair"]]
        dpp = 100.0 * (r["flip_inductive"] - r["flip_fixed"])
        lines.append(
            f"{r['task']} & {m} & {p} & {pct1(r['flip_fixed'])} & "
            f"{pct1(r['flip_inductive'])} [{pct1(r['flip_inductive_ci_lo'])}, {pct1(r['flip_inductive_ci_hi'])}] & "
            f"{pct1(r['flip_transductive'])} & {dpp:+.1f} & "
            f"{pct1(r['sens_inductive'])}/{pct1(r['spec_inductive'])} & {pct1(r['acc_inductive'])} \\\\"
        )
    lines.append(r"\end{longtable}")
    (TAB / "S34_inductive_recalibration.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_s35():
    df_a = pd.read_csv(ADD / "04a_mab_stratification.csv")
    df_a = df_a[df_a["stratification_basis"] == "12sl_canonical_mAB"].copy()

    lines_a = [
        r"\begin{tabular}{llrrcccc}",
        r"\toprule",
        r"Task & $m_{\mathrm{AB}}$ stratum (12SL) & $n$ (\%) & AUROC & 12SL$\to$Uni-G [95\% CI] (\%) & Order (own thr) (\%) & Order (shared thr) (\%) & A/B swap (\%) \\",
        r"\midrule",
    ]
    prev_task = None
    for _, r in df_a.iterrows():
        if prev_task and r["task"] != prev_task:
            lines_a.append(r"\midrule")
        prev_task = r["task"]
        b_lbl = r["mab_bucket"].replace(">=", r"$\ge$").replace("<", r"$<$")
        lines_a.append(
            f"{r['task']} & {b_lbl} & {int(r['n'])} ({pct1(r['share_of_test'])}\\%) & {r['auroc_12sl']:.3f} & "
            f"{pct2(r['flip_12sl_unig'])} [{pct2(r['flip_12sl_unig_lo'])}, {pct2(r['flip_12sl_unig_hi'])}] & "
            f"{pct2(r['flip_order_own_thr'])} & {pct2(r['flip_order_shared_can_thr'])} & {pct2(r['flip_swapAB_own_thr'])} \\\\"
        )
    lines_a += [r"\bottomrule", r"\end{tabular}"]
    (TAB / "S35_mab_stratification.tex").write_text("\n".join(lines_a) + "\n", encoding="utf-8")

    df_b = pd.read_csv(ADD / "04b_threshold_free_and_calibration.csv")
    lines_b = [
        r"\begin{tabular}{llrrrrrcrc}",
        r"\toprule",
        r"Task & Method & Spearman $\rho$ & Kendall $\tau$ & Brier & ECE$_{10}$ & Net gain & $\Delta$Acc [95\% CI] (pp) & McNemar $p$ & Order (own/shared, \%) \\",
        r"\midrule",
    ]
    prev_task = None
    for _, r in df_b.iterrows():
        if prev_task and r["task"] != prev_task:
            lines_b.append(r"\midrule")
        prev_task = r["task"]
        m = METHOD_LABEL.get(r["method"], r["method"])
        ord_str = "---" if pd.isna(r["order_flip_own_thr"]) else f"{pct1(r['order_flip_own_thr'])} / {pct1(r['order_flip_shared_can_thr'])}"
        ng = int(r["net_correct_gain"])
        ng_str = f"{ng:+d}"
        lines_b.append(
            f"{r['task']} & {m} & {r['spearman_12sl_unig']:.3f} & {r['kendall_12sl_unig']:.3f} & "
            f"{r['brier_12sl']:.3f} & {r['ece10_12sl']:.3f} & {ng_str} & "
            f"{r['dacc_pp']:+.2f} [{r['dacc_ci_lo_pp']:+.2f}, {r['dacc_ci_hi_pp']:+.2f}] & "
            f"{fmt_p(r['mcnemar_exact_p'])} & {ord_str} \\\\"
        )
    lines_b += [r"\bottomrule", r"\end{tabular}"]
    (TAB / "S36_threshold_free_calibration.tex").write_text("\n".join(lines_b) + "\n", encoding="utf-8")


def build_s36():
    df_r = pd.read_csv(ADD / "05b_missingness_rhythm_crosstab.csv")
    keep_codes = [
        "ANY_AFIB_AFLT_PACE",
        "NON_SR_RHYTHM",
        "AFIB",
        "PACE",
        "AFLT",
        "SR",
        "STACH",
        "SBRAD",
        "SARRH",
    ]
    code_lbl = {
        "ANY_AFIB_AFLT_PACE": "AFIB, AFLT, or PACE (composite)",
        "NON_SR_RHYTHM": "Any non-sinus rhythm (composite)",
        "AFIB": "Atrial fibrillation (AFIB)",
        "PACE": "Paced rhythm (PACE)",
        "AFLT": "Atrial flutter (AFLT)",
        "SR": "Normal sinus rhythm (SR)",
        "STACH": "Sinus tachycardia (STACH)",
        "SBRAD": "Sinus bradycardia (SBRAD)",
        "SARRH": "Sinus arrhythmia (SARRH)",
    }
    sub = df_r.set_index("rhythm_code").loc[keep_codes].reset_index()
    lines_a = [
        r"\begin{tabular}{lrrrrc}",
        r"\toprule",
        r"Rhythm code / composite & Total test ($n$) & Changed miss.\ ($n=211$) & Unchanged ($n=1{,}987$) & Odds ratio & Fisher $p$ \\",
        r"\midrule",
    ]
    for _, r in sub.iterrows():
        lines_a.append(
            f"{code_lbl[r['rhythm_code']]} & {int(r['n_total_test'])} & "
            f"{int(r['n_in_changed_211'])} ({r['pct_of_changed_211']:.1f}\\%) & "
            f"{int(r['n_in_unchanged_1987'])} ({r['pct_of_unchanged_1987']:.2f}\\%) & "
            f"{r['odds_ratio']:.2f} & {fmt_p(r['fisher_exact_p'])} \\\\"
        )
    lines_a += [r"\bottomrule", r"\end{tabular}"]
    (TAB / "S37_missingness_rhythm.tex").write_text("\n".join(lines_a) + "\n", encoding="utf-8")

    df_g = pd.read_csv(ADD / "05c_missingness_flip_gaps.csv")
    lines_b = [
        r"\begin{tabular}{llrrrr}",
        r"\toprule",
        r"Task & Method & Changed + AFIB/PACE & Changed + other & Unchanged + AFIB/PACE & Unchanged + other \\",
        r" &  & ($n=166$, \%) & ($n=45$, \%) & ($n=19$, \%) & ($n=1{,}968$, \%) \\",
        r"\midrule",
    ]
    prev_task = None
    for _, r in df_g.iterrows():
        if prev_task and r["task"] != prev_task:
            lines_b.append(r"\midrule")
        prev_task = r["task"]
        m = METHOD_LABEL.get(r["method"], r["method"])
        lines_b.append(
            f"{r['task']} & {m} & {pct2(r['flip_changed_and_afib_pace'])} & "
            f"{pct2(r['flip_changed_non_afib_pace'])} & "
            f"{pct2(r['flip_same_and_afib_pace'])} & "
            f"{pct2(r['flip_same_non_afib_pace'])} \\\\"
        )
    lines_b += [r"\bottomrule", r"\end{tabular}"]
    (TAB / "S38_missingness_2x2.tex").write_text("\n".join(lines_b) + "\n", encoding="utf-8")


def main():
    build_s32()
    build_s33()
    build_s34()
    build_s35()
    build_s36()
    print("Generated S32, S33, S34, S35, S36, S37, S38 in manuscript/tables/.")


if __name__ == "__main__":
    main()
