# Reference audit notes

Audit date: 2026-12-12. Companion table: `REFERENCE_AUDIT.csv` (45 bibliography entries plus 2 proposed entries).

Files audited (line numbers below refer to these exact versions):

- `manuscript/main.tex`, 1258 lines, modified 2026-12-12 22:07 local time, SHA-256 `74dac4febf68…161148d7`. The file was edited while the audit was running (it had 1306 lines when first read); every line number here and in the CSV was re-mapped to the 22:07 version. If the file changes again, the numbers shift.
- `manuscript/references.bib`, 45 entries, SHA-256 `47e71e48b950…06596232`.

Every entry was checked against a live record on the audit date: Crossref API, PubMed E-utilities, DataCite API, arXiv API, ACL Anthology, PMLR, NeurIPS proceedings pages, the OpenReview search API, the TMLR index, zbMATH Open, PhysioNet, nature.com article pages and the Hugging Face API. No manuscript file was edited.

Result in numbers (45 entries):

| Metadata status | n |
|---|---|
| verified | 42 |
| verified with correction needed | 3 (`smollm2`, `Gardner_2024`, `Efron_1993`) |
| could not verify | 0 |

| Claim support (worst case over the sentences citing the entry) | n |
|---|---|
| supported | 33 |
| partly supported | 7 |
| not supported | 0 |
| could not check | 5 |

All 45 keys are cited in `main.tex`, and `main.tex` cites no key that is missing from the bibliography. `supplementary.tex` contains no citations.

---

## (a) Entries needing a correction

Three kinds are distinguished: UPDATE (a peer-reviewed version now exists), CORRECTION (a field differs from the authoritative record) and OPTIONAL (style or consistency; nothing is wrong).

### a1. `smollm2` — UPDATE: peer-reviewed version exists (COLM 2025)

The arXiv preprint (arXiv:2502.02737, v1 only) is correctly described by the current entry. A peer-reviewed version is on OpenReview: forum `3JiCl2A14H`, venue "COLM 2025", venue id `colmweb.org/COLM/2025/Conference`, submission 477 with a camera-ready stage. Three things differ from the preprint:

- the title ends "… of a **Fully Open** Small Language Model";
- the author order differs from position 8 onwards (Piqueres Lajarín now precedes Kydlíček; Burtenshaw precedes Fourrier; Zhao precedes Larcher; Morlon precedes Zakka);
- the venue is the "Second Conference on Language Modeling".

The replacement entry is in section (b).

### a2. `Gardner_2024` — CORRECTION (minor): middle initial of the second author

The NeurIPS proceedings page and its official BibTeX give "Juan C. Perdomo". The Crossref deposit, which the current entry follows, omits the initial. Title, pages 45155–45205, DOI and year are correct.

```bibtex
@inproceedings{Gardner_2024,
  author = {Gardner, Josh and Perdomo, Juan C. and Schmidt, Ludwig},
  title = {Large scale transfer learning for tabular data via language modeling},
  booktitle = {Advances in Neural Information Processing Systems},
  volume = {37},
  pages = {45155--45205},
  publisher = {Curran Associates, Inc.},
  year = {2024},
  doi = {10.52202/079017-1435}
}
```

This version also uses the same `booktitle` / `volume` / `publisher` form as `dutta2024accuracy`, which comes from the same proceedings and is currently formatted differently. Both forms are correct (one is the Crossref deposit, the other the NeurIPS BibTeX); the two entries should match each other.

### a3. `Efron_1993` — CORRECTION (minor): year and publisher belong to the print edition, the DOI to the e-book

- Print edition: Chapman & Hall, New York, 1993 (Open Library catalogue record, LCCN 93004489; the Library of Congress site itself was blocked).
- DOI 10.1201/9780429246593: Chapman and Hall/CRC e-book, "1st Edition", dated 1994-05-15 (Crossref and the Taylor & Francis page).

The entry mixes the two. Either of the following is consistent:

```bibtex
@book{Efron_1993,
  author = {Efron, Bradley and Tibshirani, Robert J.},
  title = {An Introduction to the Bootstrap},
  publisher = {Chapman \& Hall},
  address = {New York},
  year = {1993}
}
```

```bibtex
@book{Efron_1993,
  author = {Efron, Bradley and Tibshirani, Robert J.},
  title = {An Introduction to the Bootstrap},
  publisher = {Chapman and Hall/CRC},
  year = {1994},
  doi = {10.1201/9780429246593}
}
```

### a4. Optional changes (no error in the current entry)

- `Kligfield_2014`: the paper has 13 authors and the entry lists 12 followed by "and others", so the truncation hides one name. Listing all 13 is cleaner:

```bibtex
@article{Kligfield_2014,
  author = {Kligfield, Paul and Badilini, Fabio and Rowlandson, Ian and Xue, Joel and Clark, Elaine and Devine, Brian and Macfarlane, Peter and de Bie, Johan and Mortara, David and Babaeizadeh, Saeed and Gregg, Richard and Helfenbein, Eric D. and Green, Cynthia L.},
  title = {Comparison of automated measurements of electrocardiographic intervals and durations by computer-based algorithms of digital electrocardiographs},
  journal = {American Heart Journal},
  volume = {167},
  number = {2},
  pages = {150--159.e1},
  year = {2014},
  doi = {10.1016/j.ahj.2013.10.004}
}
```

- `kolbeinsson2026stability`: the arXiv entry is correct. A workshop version exists on OpenReview (forum `DwTXMaA50T`, venue "ICLR 2026 Trustworthy AI"). Its abstract differs from arXiv v1 and I checked the manuscript's claims against arXiv v1 only, so I do not recommend switching without re-reading it. The record gives:

```bibtex
@inproceedings{kolbeinsson2026stability,
  author = {Kolbeinsson, Arinbj{\"o}rn and Timbie, Daniel R. and Narsinghani, Sajjan and Hariharan, Sanjay},
  title = {Stability-Aware Prompt Optimization for Clinical Data Abstraction},
  booktitle = {ICLR 2026 Workshop on Principled Design for Trustworthy AI - Interpretability, Robustness, and Safety across Modalities},
  year = {2026},
  url = {https://openreview.net/forum?id=DwTXMaA50T}
}
```

- `zheng2024mcq`: correct. The official record is `https://openreview.net/forum?id=shr9PXz7T0` (ICLR 2024 spotlight); it could replace the arXiv URL.
- `fang2024tabular`: correct. The official record is `https://openreview.net/forum?id=IZnrCGF9WI`; it could replace the arXiv URL. TMLR's own index and BibTeX list 8 authors (Fang, Xu, Tan, Hu, Zhang, Qi, Sengamedu, Faloutsos), whereas the title page of the TMLR-formatted paper lists the 10 authors in the order the entry uses. The entry follows the paper; no change is needed.
- `Macfarlane_2005`: the paper's footer reads "Computers in Cardiology 2005;32:451−454"; `volume = {32}` could be added.
- `fan2025featuredb`: the key says 2025, the article is from 2026 (cosmetic).
- `Holm_1979`: author, title, journal, volume 6, pages 65–70 and year are confirmed by zbMATH Open (Zbl 0402.62058). The issue number "2" could not be confirmed, because JSTOR blocked the request and zbMATH and OpenAlex give no issue.
- `Surawicz_2009`, `Hancock_2009`: the author lists (4 and 6 names) match the publisher's Crossref deposit. PubMed lists the whole writing committee (19 names plus three organisations) for both. Pages e235–e240 and e251–e261 are confirmed by PubMed. No change needed.

---

## (b) Verified new BibTeX entries

### b1. PTB-XL dataset record, version 1.0.3

Verified on the PhysioNet page `https://physionet.org/content/ptb-xl/1.0.3/` (cite block and BibTeX) and in DataCite (`10.13026/kfzx-aw45`: five creators, publicationYear 2022, version 1.0.3, publisher PhysioNet). The dataset record has five authors; Kreiseler and Lunze, who are authors of the 2020 article, are not on it. PhysioNet's own BibTeX gives `month = nov`.

```bibtex
@misc{ptbxl_physionet,
  author = {Wagner, Patrick and Strodthoff, Nils and Bousseljot, Ralf-Dieter and Samek, Wojciech and Schaeffter, Tobias},
  title = {{PTB-XL}, a large publicly available electrocardiography dataset},
  year = {2022},
  publisher = {PhysioNet},
  note = {Version 1.0.3},
  doi = {10.13026/kfzx-aw45}
}
```

### b2. SmolLM2, COLM 2025 (replacement for `smollm2`)

Verified in the OpenReview record `3JiCl2A14H` (title, 22 authors and their order, venue "COLM 2025", `booktitle = {Second Conference on Language Modeling}`, year 2025). The record has no pages and no DOI.

Two limits on this verification. The record was read through the OpenReview search API; the forum page and the camera-ready PDF were blocked by a bot challenge, so the title page of the PDF was not seen. OpenReview writes some names without accents or in capitals ("Loubna Ben allal", "Gabriel Martin Blazquez", "Xuan Son NGUYEN", "Leandro Von Werra"); the entry below uses the spellings of the arXiv record of the same paper and keeps the family-name split of the existing `smollm2` entry. Whether "Ben Allal", "Martín Blázquez" and "Piqueres Lajarín" are compound family names is not stated in either record.

```bibtex
@inproceedings{smollm2,
  author = {Allal, Loubna Ben and Lozhkov, Anton and Bakouch, Elie and Blázquez, Gabriel Martín and Penedo, Guilherme and Tunstall, Lewis and Marafioti, Andrés and Lajarín, Agustín Piqueres and Kydlíček, Hynek and Srivastav, Vaibhav and Lochner, Joshua and Fahlgren, Caleb and Nguyen, Xuan-Son and Burtenshaw, Ben and Fourrier, Clémentine and Zhao, Haojun and Larcher, Hugo and Morlon, Mathieu and Zakka, Cyril and Raffel, Colin and von Werra, Leandro and Wolf, Thomas},
  title = {{SmolLM2}: When Smol Goes Big --- Data-Centric Training of a Fully Open Small Language Model},
  booktitle = {Second Conference on Language Modeling},
  year = {2025},
  url = {https://openreview.net/forum?id=3JiCl2A14H}
}
```

---

## (c) Claims judged partly supported

No claim was judged "not supported". Seven entries are "partly supported"; they affect nine places in the text.

### c1. `Kligfield_2018` — L94–96

> "Comparisons of commercial algorithms on the same recordings found small but systematic differences in intervals in normal ECGs and larger ones in abnormal ECGs, and recommended that serial comparisons use a single algorithm \citep{Kligfield_2014,Kligfield_2018,debie2020intervals}."

The findings are supported by all three abstracts. The recommendation appears only in the 2018 abstract, as "within-individual interval measurement comparisons should use comparable methods". "A single algorithm" is stronger than "comparable methods". The full texts are paywalled and were not opened, so stronger wording in the body cannot be ruled out.

Suggested: "… and larger ones in abnormal ECGs, and recommended that comparisons within an individual use comparable measurement methods \citep{…}."

### c2. `Xia_2026` — L109–110

> "some ECG-language work deliberately uses models below one billion parameters \citep{Xia_2026}"

Checked on the arXiv preprint (2509.12625 v1), because the published article was blocked (HTTP 403) and the PubMed abstract does not mention model size. The preprint names it as a limitation: "experiments were conducted only on LLMs with parameter sizes below 1B". The models are Gemma3-1B, Llama 3.2-1B and Qwen2.5-0.5B. Nothing says the choice was deliberate.

Suggested: "some ECG-language work has so far been evaluated only with models of about one billion parameters or fewer \citep{Xia_2026}."

### c3. `zhao2021calibrate` — L113–114 and L1096–1098

> "scoring answers through option letters introduces label-token and position biases \citep{zhao2021calibrate,zheng2024mcq,Pezeshkpour_2024}"
>
> "a permutation of the answer options, the kind of presentation change studied as label-token and position bias \citep{zhao2021calibrate,zheng2024mcq,Pezeshkpour_2024}"

Zheng et al. and Pezeshkpour and Hruschka support both sentences directly. Zhao et al. study few-shot prompts: the abstract reports a "bias of language models towards predicting certain answers, e.g., those that are placed near the end of the prompt or are common in the pre-training data". It does not concern option letters or permuted answer options.

Suggested for L113–114: "few-shot prompts bias a model towards particular answer tokens \citep{zhao2021calibrate}, and scoring answers through option letters introduces token and position biases \citep{zheng2024mcq,Pezeshkpour_2024};"

Suggested for L1096–1098: keep the sentence and cite only `\citep{zheng2024mcq,Pezeshkpour_2024}`.

### c4. `kolbeinsson2026stability` — L116–118 and L1092–1093

> "prompt changes that leave accuracy almost unchanged can still flip many individual decisions \citep{kolbeinsson2026stability}"
>
> "prompt changes can likewise flip many individual decisions while leaving accuracy almost unchanged \citep{kolbeinsson2026stability}"

The paper measures flip rates under paraphrased prompts and finds that "higher accuracy does not guarantee prompt stability" (abstract) and that "prompts with similar accuracy can have very different flip rates" (Section 5.2). It compares prompts with each other; it does not report that a paraphrase leaves accuracy almost unchanged while flipping many decisions. The third use, L136–137 ("the flip rate itself has been used for prompt changes in clinical language models"), is fully supported.

Suggested for L116–118: "and prompts of similar accuracy can differ widely in how many individual decisions flip when the prompt is paraphrased \citep{kolbeinsson2026stability}."

Suggested for L1092–1093: "accuracy and stability under prompt changes are likewise decoupled: prompts of similar accuracy can have very different flip rates \citep{kolbeinsson2026stability}."

### c5. `Wagner_2020` — L221–223 and L229–230

> "PTB-XL (version 1.0.3) contains 21{,}799 ten-second 12-lead ECGs from 18{,}869 patients. Its diagnostic statements were derived from reports that were written by a cardiologist or generated by the recording device and, for a large part of the records, validated by a second cardiologist \citep{Wagner_2020}."

The 2020 article reports "21837 records from 18885 patients". The counts 21,799 and 18,869 are those of the version 1.0.3 PhysioNet record, which the manuscript does not cite. The article supports the first half of the second sentence ("67.13% manual interpretation by a human cardiologist", "31.2% automatic interpretation by ECG-device"). On the second validation it is more guarded: "A potential second validation … was carried out by a second independent cardiologist" and "there is no precise record of the ECGs that underwent the second validation". The phrase "A large fraction of the records was validated by a second cardiologist" is on the PhysioNet record.

Suggested: "PTB-XL (version 1.0.3) contains 21{,}799 ten-second 12-lead ECGs from 18{,}869 patients \citep{ptbxl_physionet}. Its diagnostic statements were derived from reports that were written by a cardiologist or generated by the recording device and, for a large part of the records, validated by a second cardiologist \citep{Wagner_2020,ptbxl_physionet}."

> "Both datasets are public and pseudonymised and were released with the approval of the responsible ethics committee \citep{Wagner_2020}"

Supported for PTB-XL ("approved the publication of the anonymous data in an open-access database (PTB-2020-1)"; names "were pseudonymized"). For PTB-XL+ the statement is on its PhysioNet record. Suggested: `\citep{Wagner_2020,ptbxlplus_physionet}`.

The other two uses (L129–131 and L1248–1249) are supported; L1248–1249 reproduces the article's sentence.

### c6. `Strodthoff_2023` — L1249–1250

> "PTB-XL+ is derived from the same records and relies on the same approval \citep{Strodthoff_2023}."

The Scientific Data article has no ethics-approval statement; its "Ethics declarations" section contains only competing interests. The sentence is supported by the PhysioNet record of PTB-XL+: "This is a derivative dataset of the PTB-XL project. The Institutional Ethics Committee approved the publication of the source data in an open-access database (PTB-2020-1)."

Suggested: cite `\citep{ptbxlplus_physionet}` here, alone or together with `Strodthoff_2023`.

The other five uses of `Strodthoff_2023` (L129, L132–133, L226–227, L1120–1121, L1131–1132) are supported by the open-access full text.

### c7. `bateni2026hybrid` — L1149–1150

> "This is consistent with designs in which a calibrated conventional model makes the decision and the language model serves as the interface \citep{bateni2026hybrid}"

The design is as described (an LLM extracts features and an XGBoost classifier decides). The classifier was not calibrated: Section 4.4 reports that its "raw predicted probabilities were not perfectly calibrated" and that recalibration was an "exploratory post hoc analysis".

Suggested: "… designs in which a conventional model trained on structured features makes the decision and the language model serves as the interface \citep{bateni2026hybrid}".

The other use (L114–116, sentence-order permutation of a clinical narrative) is supported.

### c8. Supported, with a caveat worth knowing

- `fan2025featuredb`, L98–99. Table 1 of the article supports the sentence: for first-degree AV block "based on PR", accuracy is 0.934 with 12SL, 0.913 with Uni-G and 0.037 with ECGDeli (AUC 0.859, 0.812, 0.501). This is the manuscript's reading of a benchmark table. The paper's subject is a single-lead method, it does not state this conclusion, and the cut-off values are not given in the text I could read. L125 then calls the effect on fixed criteria "established" on the strength of this one table.
- `Liu_2024`, L114–116. The paper perturbs tables by transposition and row shuffling and states that "Column shuffling was not employed". Rows are supported by this paper; columns rest on `dong2026order`.
- `Tang_2024` and `zheng2024mcq`, L121–123 and L1108. Both describe aggregation over permutations. "Standard" is the manuscript's word.

---

## (d) Model identifiers and software versions

### d1. Hugging Face models (API queried 2026-12-12)

| Model id | Exists | Gated | Licence | Parameters on the card | Parameters in the weights file |
|---|---|---|---|---|---|
| `Qwen/Qwen2.5-0.5B-Instruct` | yes | no | apache-2.0 | 0.49B | 494,032,768 |
| `Qwen/Qwen2.5-1.5B-Instruct` | yes | no | apache-2.0 | 1.54B | 1,543,714,304 |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | yes | no | apache-2.0 | 1.7B | 1,711,376,384 |
| `Qwen/Qwen3-4B-Instruct-2507` | yes | no | apache-2.0 | 4.0B | 4,022,468,096 |
| `microsoft/Phi-4-mini-instruct` | yes | no | mit | 3.8B | 3,836,021,760 |

These agree with the manuscript: "0.5--4B parameters" (L47), "Four openly licensed, ungated instruction-tuned models" (L281), "at most 1.7 billion parameters" (L408), "3.8 billion parameters" (L427).

One detail: the Qwen2.5 model cards ask for the Qwen2.5 blog post and the "Qwen2 Technical Report" (arXiv:2407.10671) to be cited. The manuscript cites the Qwen2.5 Technical Report (arXiv:2412.15115), which does cover the 0.5B and 1.5B models. No change is needed.

### d2. Pinned commits

Each hash was checked with `/api/models/<id>/revision/<sha>` (HTTP 200, returned `sha` identical) and against the commit listing of `main`.

| Model | Pinned commit | Exists | Where it is recorded |
|---|---|---|---|
| Qwen2.5-0.5B-Instruct | `7ae557604adf67be50417f59c2c2f167def9a775` | yes | `outputs/logs/model_revisions.json`, `outputs/protocol_frozen.json` |
| Qwen2.5-1.5B-Instruct | `989aa7980e4cf806f80c7fef2b1adb7bc71aa306` | yes | same |
| SmolLM2-1.7B-Instruct | `31b70e2e869a7173562077fd711b654946d38674` | yes | same |
| Qwen3-4B-Instruct-2507 | `cdbee75f17c01a7cc42f958dc650907174af0554` | yes | same |
| Phi-4-mini-instruct | `cfbefacb99257ffa30c83adab238a50856ac3083` | yes | notebook only (`REPLICATION_REVISIONS`) |

Each of the five is the newest commit on `main` of its repository on the audit date.

Gap: `outputs/logs/model_revisions.json` holds only the four protocol models. The Phi-4-mini commit is not in that file, not in `protocol_frozen.json` and not in `run_summary.json`; within the repository it appears only in the notebook. The manuscript says (L428) that "The model and its Hugging Face commit were fixed before any of its scores were computed". Adding the fifth hash to `model_revisions.json`, or to a separate replication log, would put that commit on record with the outputs.

### d3. Software versions in the "Implementation" subsection (L609–622)

| Statement in the manuscript | Log | Value in the log | Match |
|---|---|---|---|
| Colab scoring: Python 3.13 | `environment_colab_scoring.json` | 3.13.18 | yes, to the precision stated |
| PyTorch 2.14.1 | same | 2.14.1+cu130 | yes (the log adds the CUDA build tag) |
| Transformers 5.24.1 | same | 5.24.1 | exact |
| scikit-learn 1.6.1 "used on Colab" | same | 1.6.1 | exact |
| CPU evaluation: Python 3.12 | `environment.json` | 3.12.14 | yes, to the precision stated |
| scikit-learn 1.10.0 | same | 1.10.0 | exact |

No stated version contradicts the logs. Python is given to the minor version only, and the PyTorch build tag is omitted. `protocol_frozen.json` carries the same environment as the Colab log, and `run_summary.json` the same as `environment.json`.

Not determinable from the logs: which environment scored Phi-4-mini. Neither file names the session in which the replication model was scored.

### d4. Dataset statements in the Data Availability Statement (L1238–1240)

PTB-XL 1.0.3 at `10.13026/kfzx-aw45` and PTB-XL+ 1.0.1 at `10.13026/g6h6-7g88` both resolve in DataCite to the stated versions, and both PhysioNet pages show the Creative Commons Attribution 4.0 International licence.

---

## (e) What could not be verified, and why

### e1. Claim support not checked (5 entries)

| Entry | Lines | Claim | Why |
|---|---|---|---|
| `Surawicz_2009` | L364–365, L367–368 | QRS ≥ 120 ms for complete bundle branch block; the full criteria also require a QRS morphology | No abstract in PubMed or Crossref. `ahajournals.org` and the co-published JACC page returned HTTP 403. |
| `Hancock_2009` | L368–369 | Voltage criteria have limited sensitivity and are not proof of hypertrophy | Same. |
| `Sokolow_1949` | L365–366 | Sokolow–Lyon voltage ≥ 3.5 mV | No abstract; ScienceDirect returned HTTP 403. |
| `Youden_1950` | L384–390 | J = Se + Sp − 1 | No abstract; Wiley returned HTTP 403. Author and title identify the paper as the source of the index, but the formula was not read. |
| `Efron_1993` | L506–507, L575–577 | Percentile intervals, bootstrap-t, resampling of patients | Book not openly available; only the publisher's abstract was read. |

For these five the bibliographic record is verified and the title matches the use made of the reference. The text itself was not opened. A request to an archived copy of the AHA pages was refused by the session's permission system and was not retried by other means.

One point for the author to check in the original: the manuscript and the code apply the Sokolow–Lyon criterion as "≥ 3.5 mV". The abstract of `Casale_1987`, the manuscript's own source for the Cornell criterion, describes the "standard Sokolow-Lyon voltage (SLV) criteria (SV1 + RV5 or RV6 greater than 3.5 mV)", a strict inequality. I could not open Sokolow and Lyon (1949) to see which form it uses.

### e2. Claims checked on a version other than the cited one

- `Xia_2026`: model sizes checked on arXiv preprint v1, not on the published article.
- `kolbeinsson2026stability`, `smollm2`: checked on arXiv v1; the workshop and COLM versions were not opened.
- `Pilia_2021`: abstract read through OpenAlex, because the ScienceDirect page was blocked.
- `Bland_1986`: text read on the first author's own web page, which reproduces the Lancet paper.
- `Kligfield_2014`, `Kligfield_2018`, `debie2020intervals`: abstracts only (paywalled).

### e3. Records reached only in part

- OpenReview: the search API answered; the note, forum and PDF endpoints returned "Challenge verification required" (HTTP 403). The records for `smollm2` (COLM), `zheng2024mcq`, `fang2024tabular` and the Kolbeinsson workshop paper come from the search API, which returns the full record including the venue and the official BibTeX.
- DBLP: blocked by a bot check; not used.
- JSTOR (`Holm_1979`): blocked by a client challenge; zbMATH Open was used instead, which leaves the issue number unconfirmed.
- Library of Congress (`Efron_1993`): blocked; the Open Library catalogue record was used for the 1993 print edition.

### e4. Search for peer-reviewed versions of the preprints

For `bateni2026hybrid`, `dong2026order`, `irankhah2026ragtrace`, `qwen25`, `qwen3` and `phi4mini` no peer-reviewed version was found on 2026-12-12 in the arXiv record (no journal reference or DOI link), the DataCite record of the arXiv DOI (no related identifier), a Crossref title search, the OpenReview search API or Semantic Scholar. OpenReview lists an earlier version of the Dong et al. paper as a rejected ICLR 2026 submission (`py5LKl2ALZ`). This is a search on one day in five indexes; a version published elsewhere or indexed later would not show up.

The other recent entries are already cited in their published form, and each was confirmed: `fan2025featuredb` (npj Cardiovascular Health 3:43, published 10 July 2026), `nguyen2026numeracy` (Findings of ACL 2026, pp. 18113–18129), `Zhou_2026`, `Tang_2026`, `Xia_2026`, `Zhou_2025`, `Yang_2025`, `pollard2026physionet` and `fang2024tabular`. `pollard2026physionet` is an article of type "Comment" in Nature Health; its page does not say whether it was externally peer reviewed.

### e5. Outside the 45 entries

The GE 12SL program is named at L130 without a reference, while Uni-G and ECGDeli each have one. The PTB-XL+ PhysioNet record cites "GE Healthcare (2019). Marquette 12SL ECG Analysis Program: Physician's Guide. General Electric Company. 2056246-002C." I did not verify that document.
