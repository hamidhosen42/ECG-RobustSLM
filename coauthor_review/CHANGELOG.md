# Changelog of the final revision

## 2026-12-12, integrity audit (this package)

**Analysis notebook** (CPU only; frozen protocol, scores and all reported numbers unchanged)
- New section 14g: audit of ties in Youden's J (`threshold_ties.csv`, `threshold_ties_alternatives.csv`, Table S29)
  and of the clinical-rule boundaries (`rule_boundary_cases.csv`), with assertions.
- Table S13 without the unclustered McNemar p-values.
- Figure 3 with a common logarithmic colour bar; no signed zeros in its labels.

**Manuscript**
- Threshold rule described as implemented (first maximum of J); tied alternatives reported.
- Threshold notation includes the model (tau_{theta,c}).
- Single spacing (Frontiers guidelines); short captions throughout; cost table moved to Supplementary Table S30;
  main PDF 29 pages. Two co-authors and Algorithm 1 added.
- Abstract 337 words; main text 10,940 words (from about 11,900) by removing repetition between Methods, Results and
  Discussion; implementation details moved to the Supplementary Methods.
- Claims restricted: similar AUROC does not show unchanged rankings; missingness association not causal; the
  probability-saturation explanation restricted to the four-shot LVH prompts; shared definitions and recalibration
  presented as untested options, not the only solutions; the matched positive rate described as a transductive,
  exploratory diagnostic.
- Eight citation sentences reworded to what the sources state; SmolLM2 cited in its COLM 2025 version; PTB-XL 1.0.3
  dataset record added; the Phi-4-mini pinning described as far as the records show.
- Generative AI statement restored with the actual uses (required by Frontiers; marked for author completion).
- Figure 1: design kept; label "Released measurements" corrected; caption shortened.

**Repository and archive**
- README rewritten (study design, main result from the result tables, data links and DOIs, reproduction steps).
- GitHub About section: description, Zenodo DOI and topics.
- Zenodo version 2.0.0 is current; a further version with this audit's tables is prepared but not published.

## 2026-12-12, final analysis pass
- Exploratory analyses of the flips, bootstrap-t check, ECGDeli definitions, Phi-4-mini endpoints; tables at full
  precision (Table S6 double rounding corrected). Zenodo version 2.0.0 published; repository made public.

## 2026-12-12, pre-submission review
- 136 review points checked; text, captions and references corrected.

## 2026-12-11
- Protocol frozen (19:51:10 UTC); test fold scored.
