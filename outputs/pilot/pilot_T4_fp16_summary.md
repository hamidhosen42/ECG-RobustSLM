# Validation pilot (development data; not for the paper's results)

Run 2026-12-11, Colab T4, fp16, transformers 5.24.1, torch 2.14.1+cu130. 100 validation records per task
(50 positive + 50 negative, subset of the calibration set), all conditions. Read from the pilot notebook's printed
tables (Drive: Colab Notebooks/ECG_RobustSLM_pilot_v2.ipynb, saved with outputs).

## Throughput (T4 fp16)
| model | k | prompts/s | mean tokens | peak GiB |
|---|---|---|---|---|
| Qwen2.5-0.5B | 0 | 58.1 | 328 | 1.67 |
| Qwen2.5-0.5B | 4 | 46.7 | 1479 | 1.41 |
| Qwen2.5-1.5B | 0 | 19.2 | 328 | 4.22 |
| Qwen2.5-1.5B | 4 | 18.0 | 1479 | 3.88 |
| SmolLM2-1.7B | 0 | 14.8 | 349 | 4.60 |
| SmolLM2-1.7B | 4 | 12.8 | 1580 | 8.14 |
Projection (3 models): calibration 0.68 h, test 3.21 h on T4.
A/B probability mass: Qwen 0.996-1.000; SmolLM2 0.98 (k0), 0.96 (k4).

## AUROC on pilot records (extractor columns: 12sl / ecgdeli / ecgdeli_qm / unig)
CBBB: HGB@12sl .987/.580/.844/.956; LR@12sl .977/.932/.903/.979; Rule .956/.885/.887/.964
CBBB Qwen0.5B k0 can .306/.571/.177/.341; k4 can .182/.249/.217/.172
CBBB Qwen1.5B k0 can .613/.766/.625/.654; k4 can .385/.616/.777/.383; k4 rev .625/.641/.681/.603
CBBB SmolLM2 k0 can .257/.407/.203/.194; k4 can .347/.355/.598/.427
LVH: HGB@12sl .947/.924/.880/.940; LR@12sl .935/.904/.882/.924; Rule .863/.827/.664/.853
LVH Qwen0.5B k0 can .280/.370/.402/.301; k4 can .452/.482/.384/.444
LVH Qwen1.5B k0 can .589/.576/.375/.583; k4 can .795/.790/.445/.760; k4 agg .769/.767/.536/.743
LVH SmolLM2 k0 can .499/.492/.423/.476; k4 can .473/.583/.444/.530

## Flip rate 12sl -> ecgdeli / ecgdeli_qm / unig (thresholds: Youden on pilot 12sl)
CBBB HGB@12sl .694/.128/.036; LR@12sl .658/.133/.010; Rule .689/.102/.036
LVH  HGB@12sl .158/.128/.020; LR@12sl .138/.061/.026; Rule .276/.240/.010
LLMs: 0 for several configurations because the Youden threshold is degenerate (balanced accuracy 0.50) when
AUROC < 0.5; otherwise 0.06-0.37.

## Diagnostic (k0/k4 canonical, 12SL; Spearman of d = z_A - z_B with features)
Qwen0.5B CBBB: rho(age) -0.43 (k0) / -0.81 (k4); rho(qrs) -0.33 / -0.41
SmolLM2 CBBB: rho(age) -0.49 / -0.50; rho(qrs) -0.34 / -0.09; rho(n_tokens) -0.62 / +0.63
Qwen1.5B LVH k4: rho(sokolow) +0.86 (AUROC .795)
CBBB positives have more missing panel values (mean 0.48 vs 0.16 per record).
Conclusion: <=1.7B models mostly do not use the measurements for CBBB; Qwen3-4B-Instruct-2507 added before freeze.
