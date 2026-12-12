# Original versus updated numerical comparison

Original: outputs of the run committed as 8651702 (its result tables are archived, byte-identical, in Zenodo version 1.0.0, doi:10.5281/zenodo.25122668). Updated: outputs of the final analysis pass.

## 1. Result tables (CSV)

| File | Status | Shared numeric cells | Largest absolute difference | Explained by | New columns |
|---|---|---|---|---|---|
| cutoff_discordance.csv | updated | 48 | 0.0049 | rounding of the old file to 2 decimals |  |
| dev_val_baselines.csv | identical | 448 | 0 | identical |  |
| ecgdeli_audit_amplitudes.csv | new file | | | | |
| ecgdeli_audit_correlations.csv | new file | | | | |
| ecgdeli_audit_durations.csv | new file | | | | |
| efficiency.csv | updated | 70 | 0.000497 | rounding of the old file to 3 decimals |  |
| example_record.csv | identical | 0 | 0 | identical |  |
| extractor_agreement.csv | updated | 576 | 0.000495 | rounding of the old file to 3 decimals |  |
| feature_missingness.csv | updated | 72 | 4.59e-05 | rounding of the old file to 4 decimals |  |
| feature_source_columns.csv | new file | | | | |
| runtime_projection.csv | identical | 34 | 0 | identical |  |
| table1_cohort.csv | identical | 39 | 0 | identical |  |
| test_contrasts.csv | updated | 720 | 5e-07 | rounding of the old file to 6 decimals | se_cluster, t_stat, p_boot_t, t_degenerate_share, p_holm_t |
| test_explo_flip_analysis.csv | new file | | | | |
| test_explo_margin_groups.csv | new file | | | | |
| test_extractor_robustness.csv | updated | 4360 | 5e-05 | rounding of the old file to 4 decimals |  |
| test_fixed_specificity.csv | updated | 558 | 5e-07 | rounding of the old file to 6 decimals |  |
| test_order_sensitivity.csv | updated | 480 | 5e-05 | rounding of the old file to 4 decimals |  |
| test_performance.csv | updated | 3744 | 5e-05 | rounding of the old file to 4 decimals |  |
| test_replication_contrasts.csv | updated | 180 | 5e-07 | rounding of the old file to 6 decimals | se_cluster, t_stat, p_boot_t, t_degenerate_share, p_holm_t |
| test_replication_extractor_robustness.csv | updated | 896 | 4.98e-05 | rounding of the old file to 4 decimals |  |
| test_replication_order_sensitivity.csv | updated | 120 | 4.99e-05 | rounding of the old file to 4 decimals |  |
| test_replication_performance.csv | updated | 768 | 4.99e-05 | rounding of the old file to 4 decimals |  |
| test_score_feature_spearman.csv | updated | 378 | 5e-05 | rounding of the old file to 4 decimals |  |
| test_sensitivity_certain_labels.csv | updated | 780 | 5e-05 | rounding of the old file to 4 decimals |  |
| val_contrasts.csv | identical | 600 | 0 | identical |  |
| val_extractor_robustness.csv | identical | 3464 | 0 | identical |  |
| val_order_sensitivity.csv | identical | 480 | 0 | identical |  |
| val_performance.csv | identical | 2976 | 0 | identical |  |

Tables whose differences are not explained by the rounding of the old file: **0**.

## 2. Numbers of the paper (LaTeX macros)

Original macros: 6244. Updated macros: 9097. Removed: 0. Added: 2853. Changed: 68.

| Macro | Original | Updated |
|---|---|---|
| `LVH|LLM:SmolLM2-1.7B-Instruct:k0:agg|12sl->unig|dauc` | 0.023 [\ensuremath{-}0.000, 0.050] | 0.023 [0.000, 0.050] |
| `LVH|LLM:SmolLM2-1.7B-Instruct:k0:canonical|12sl->ecgdeli|dauc` | \ensuremath{-}0.000 [\ensuremath{-}0.027, 0.029] | 0.000 [\ensuremath{-}0.027, 0.029] |
| `LVH|LLM:SmolLM2-1.7B-Instruct:k0:canonical|12sl->ecgdeli|dauc-pt` | \ensuremath{-}0.000 | 0.000 |
| `LVH|LR@12sl|12sl->unig|dauc` | \ensuremath{-}0.000 [\ensuremath{-}0.004, 0.004] | 0.000 [\ensuremath{-}0.004, 0.004] |
| `LVH|LR@12sl|12sl->unig|dauc-pt` | \ensuremath{-}0.000 | 0.000 |
| `sens|CBBB|HGB@12sl|12sl->ecgdeli_qm|flip-pt` | 5.5 | 5.6 |
| `sens|CBBB|HGB@ecgdeli|auroc-pt` | 0.597 | 0.596 |
| `sens|CBBB|LLM:Qwen2.5-0.5B-Instruct:k4:canonical|12sl->unig|flip-pt` | 0.4 | 0.5 |
| `sens|CBBB|LLM:Qwen2.5-1.5B-Instruct:k0:reversed|12sl->ecgdeli|flip-pt` | 6.0 | 6.1 |
| `sens|CBBB|LLM:Qwen2.5-1.5B-Instruct:k4:canonical|12sl->ecgdeli_qm|flip-pt` | 7.5 | 7.6 |
| `sens|CBBB|LLM:Qwen2.5-1.5B-Instruct:k4:reversed|auroc-pt` | 0.527 | 0.528 |
| `sens|CBBB|LLM:SmolLM2-1.7B-Instruct:k0:aggl|auroc-pt` | 0.305 | 0.306 |
| `sens|CBBB|LLM:SmolLM2-1.7B-Instruct:k4:agg|12sl->unig|flip-pt` | 0.4 | 0.5 |
| `sens|CBBB|LLM:SmolLM2-1.7B-Instruct:k4:agg|12sl->ecgdeli|flip-pt` | 0.1 | 0.0 |
| `sens|CBBB|LLM:SmolLM2-1.7B-Instruct:k4:agg|12sl->ecgdeli_qm|flip-pt` | 0.1 | 0.0 |
| `sens|CBBB|LLM:SmolLM2-1.7B-Instruct:k4:aggl|12sl->unig|flip-pt` | 0.4 | 0.5 |
| `sens|CBBB|LLM:SmolLM2-1.7B-Instruct:k4:aggl|12sl->ecgdeli|flip-pt` | 0.1 | 0.0 |
| `sens|CBBB|LLM:SmolLM2-1.7B-Instruct:k4:aggl|12sl->ecgdeli_qm|flip-pt` | 0.1 | 0.0 |
| `sens|CBBB|Rule|12sl->ecgdeli_qm|flip-pt` | 6.0 | 6.1 |
| `sens|LVH|LLM:Qwen2.5-0.5B-Instruct:k0:aggl|auroc-pt` | 0.475 | 0.476 |
| `sens|LVH|LLM:Qwen2.5-0.5B-Instruct:k0:canonical|12sl->ecgdeli_qm|flip-pt` | 1.1 | 1.2 |
| `sens|LVH|LLM:Qwen2.5-0.5B-Instruct:k4:agg|12sl->unig|flip-pt` | 0.1 | 0.0 |
| `sens|LVH|LLM:Qwen2.5-1.5B-Instruct:k0:agg|auroc-pt` | 0.513 | 0.514 |
| `sens|LVH|LLM:Qwen2.5-1.5B-Instruct:k0:agg|12sl->ecgdeli_qm|flip-pt` | 20.1 | 20.0 |
| `sens|LVH|LLM:Qwen2.5-1.5B-Instruct:k4:canonical|12sl->ecgdeli_qm|flip-pt` | 40.1 | 40.0 |
| `sens|LVH|LLM:Qwen3-4B-Instruct-2507:k0:reversed|12sl->ecgdeli_qm|flip-pt` | 28.1 | 28.2 |
| `sens|LVH|LLM:SmolLM2-1.7B-Instruct:k0:canonical|12sl->ecgdeli_qm|flip-pt` | 13.0 | 12.9 |
| `sens|LVH|LLM:SmolLM2-1.7B-Instruct:k4:agg|12sl->ecgdeli_qm|flip-pt` | 1.1 | 1.2 |
| `sens|LVH|LLM:SmolLM2-1.7B-Instruct:k4:aggl|12sl->ecgdeli_qm|flip-pt` | 1.1 | 1.2 |
| `sens|LVH|LLM:SmolLM2-1.7B-Instruct:k4:canonical|12sl->ecgdeli_qm|flip-pt` | 7.0 | 7.1 |
| `CBBB|12sl->ecgdeli|C1 agg - canonical | Qwen2.5-0.5B-Instruct k4` | \ensuremath{-}0.2 pp [\ensuremath{-}0.5, +0.0], $p_{\mathrm{Holm}}=1.000$ | \ensuremath{-}0.2 pp [\ensuremath{-}0.5, 0.0], $p_{\mathrm{Holm}}=1.000$ |
| `CBBB|12sl->ecgdeli_qm|C1 agg - canonical | Qwen2.5-0.5B-Instruct k4` | \ensuremath{-}0.3 pp [\ensuremath{-}0.6, +0.0], $p_{\mathrm{Holm}}=1.000$ | \ensuremath{-}0.3 pp [\ensuremath{-}0.6, 0.0], $p_{\mathrm{Holm}}=1.000$ |
| `LVH|12sl->unig|C1 agg - canonical | Qwen2.5-0.5B-Instruct k4` | +0.1 pp [+0.0, +0.2], $p_{\mathrm{Holm}}=1.000$ | +0.1 pp [0.0, +0.2], $p_{\mathrm{Holm}}=1.000$ |
| `LVH|12sl->ecgdeli|C1 agg - canonical | Qwen2.5-0.5B-Instruct k4` | +0.0 pp [+0.0, +0.1], $p_{\mathrm{Holm}}=1.000$ | 0.0 pp [0.0, +0.1], $p_{\mathrm{Holm}}=1.000$ |
| `LVH|12sl->ecgdeli_qm|C1 agg - canonical | Qwen2.5-0.5B-Instruct k4` | +0.0 pp [+0.0, +0.1], $p_{\mathrm{Holm}}=1.000$ | 0.0 pp [0.0, +0.1], $p_{\mathrm{Holm}}=1.000$ |
| `ctr|CBBB|12sl->ecgdeli|C1|Qwen2.5-0.5B-Instruct|k4` | \ensuremath{-}0.2 [\ensuremath{-}0.5, +0.0] pp | \ensuremath{-}0.2 [\ensuremath{-}0.5, 0.0] pp |
| `ctr|CBBB|12sl->ecgdeli_qm|C1|Qwen2.5-0.5B-Instruct|k4` | \ensuremath{-}0.3 [\ensuremath{-}0.6, +0.0] pp | \ensuremath{-}0.3 [\ensuremath{-}0.6, 0.0] pp |
| `ctr|LVH|12sl->unig|C1|Qwen2.5-0.5B-Instruct|k4` | +0.1 [+0.0, +0.2] pp | +0.1 [0.0, +0.2] pp |
| `ctr|LVH|12sl->ecgdeli|C1|Qwen2.5-0.5B-Instruct|k4` | +0.0 [+0.0, +0.1] pp | 0.0 [0.0, +0.1] pp |
| `ctr|LVH|12sl->ecgdeli_qm|C1|Qwen2.5-0.5B-Instruct|k4` | +0.0 [+0.0, +0.1] pp | 0.0 [0.0, +0.1] pp |
| `agree|12sl->unig|hr|bias` | \ensuremath{-}0 | 0 |
| `agree|12sl->unig|p_dur|bias` | \ensuremath{-}0 | 0 |
| `agree|12sl->unig|qtc|bias` | \ensuremath{-}0 | 0 |
| `agree|12sl->unig|r_avl|bias` | \ensuremath{-}0.01 | 0.00 |
| `agree|12sl->unig|s_v3|bias` | \ensuremath{-}0.00 | 0.00 |
| `agree|12sl->ecgdeli|hr|bias` | +0 | 0 |
| `agree|12sl->ecgdeli|r_avl|r` | 0.89 | 0.88 |
| `agree|12sl->ecgdeli|s_v3|loa` | \ensuremath{-}2.21 to +0.81 | \ensuremath{-}2.22 to +0.81 |
| `agree|12sl->ecgdeli_qm|hr|bias` | \ensuremath{-}0 | 0 |
| `agree|12sl->ecgdeli_qm|qt|bias` | +0 | 0 |
| `agree|12sl->ecgdeli_qm|qtc|bias` | \ensuremath{-}0 | 0 |
| `agree|12sl->ecgdeli_qm|r_v1|bias` | +0.00 | 0.00 |
| `agree|12sl->ecgdeli_qm|s_v1|bias` | \ensuremath{-}0.00 | 0.00 |
| `agree|12sl->ecgdeli_qm|r_v6|r` | 0.96 | 0.97 |
| `agree|12sl->ecgdeli_qm|r_avl|bias` | +0.00 | 0.00 |
| `agree|12sl->ecgdeli_qm|r_avl|r` | 0.95 | 0.96 |
| `agree|12sl->ecgdeli_qm|sokolow|bias` | \ensuremath{-}0.01 | 0.00 |
| `agree|12sl->ecgdeli_qm|cornell|bias` | \ensuremath{-}0.01 | 0.00 |
| `agree|unig->ecgdeli|hr|bias` | +0 | 0 |
| `agree|unig->ecgdeli|r_v6|loa` | \ensuremath{-}0.62 to +0.39 | \ensuremath{-}0.63 to +0.39 |
| `agree|unig->ecgdeli|r_avl|r` | 0.78 | 0.77 |
| `agree|unig->ecgdeli|cornell|bias` | \ensuremath{-}0.81 | \ensuremath{-}0.82 |
| `agree|unig->ecgdeli|t_v6|loa` | \ensuremath{-}0.30 to +0.17 | \ensuremath{-}0.30 to +0.18 |
| `cut|12sl->unig|pr200|disc` | 4.2 | 4.3 |
| `cut|12sl->ecgdeli_qm|sok35|disc` | 7.0 | 6.9 |
| `LVH|LLM:Phi-4-mini-instruct:k0:aggl|unig->ecgdeli|dauc` | \ensuremath{-}0.000 [\ensuremath{-}0.019, 0.019] | 0.000 [\ensuremath{-}0.019, 0.019] |
| `LVH|LLM:Phi-4-mini-instruct:k0:aggl|unig->ecgdeli|dauc-pt` | \ensuremath{-}0.000 | 0.000 |
| `fs|CBBB|LLM:Phi-4-mini-instruct:k4:canonical|12sl->unig|dlr` | +0.0 [\ensuremath{-}1.2, +1.3] pp | 0.0 [\ensuremath{-}1.2, +1.3] pp |

## 3. LaTeX tables

| File | Status |
|---|---|
| S10_cutoffs.tex | 2 of 15 lines differ |
| S11_format_check.tex | 4 of 16 lines differ |
| S12_contrasts.tex | 126 of 138 lines differ |
| S13_shift_endpoints.tex | 3 of 132 lines differ |
| S14_aggregation.tex | identical |
| S15_demonstrations.tex | 10 of 14 lines differ |
| S16_replication.tex | identical |
| S17_replication_order.tex | identical |
| S18_replication_contrasts.tex | 32 of 36 lines differ |
| S19_fixed_specificity.tex | 1 of 30 lines differ |
| S1_panel.tex | identical |
| S20_replication_metrics.tex | new |
| S21_flip_parts.tex | new |
| S22_flips_by_label.tex | new |
| S23_margins.tex | new |
| S24_bootstrap_t.tex | new |
| S25_source_columns.tex | new |
| S26_ecgdeli_durations.tex | new |
| S27_amplitude_signs.tex | new |
| S28_flips_by_missingness.tex | new |
| S2_precision.tex | identical |
| S3_missingness.tex | identical |
| S4_metrics_CBBB.tex | identical |
| S5_metrics_LVH.tex | identical |
| S6_sensitivity.tex | 12 of 44 lines differ |
| S7_spearman.tex | identical |
| S8_baselines_by_extractor.tex | identical |
| S9_agreement.tex | 12 of 66 lines differ |
| auroc_CBBB.tex | identical |
| auroc_LVH.tex | identical |
| cohort.tex | identical |
| contrasts.tex | identical |
| efficiency.tex | identical |
| flips_CBBB.tex | identical |
| flips_LVH.tex | identical |
| order_control.tex | identical |
| summary_main.tex | new |
