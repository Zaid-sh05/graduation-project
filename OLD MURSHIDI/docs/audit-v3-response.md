# Response to the v3 audit (2026-12-29)

Source: `Murshidi_AI_v3_Full_Audit_Summary_AR` (8 critical, 12 major, minor items). Status below is what the rebuilt draft contains; it is checked against the exported PDF, not assumed.

| Item | Change |
|---|---|
| C1 Chapter 2 empty, Table 3 sample rows cite [1], [2] | Sample rows no longer look like citations; Gantt shows Chapter 2 running to 3 Jan. **Chapter 2 text is still missing (Hesham, Ibraheem).** |
| C2 two broken cross-references | Memory budget now points to the pipeline section; sprints point to the sprint table |
| C3 Gantt vs sprint table | New Gantt (readable fonts, O5 and evaluation dates) and a dated sprint table that agree |
| C4 old QA count in Gantt | 100–130 questions |
| C5 annotation 40% vs 100% | All QA judgments and audited edits double-annotated; 40% overlap only for term, segment, claim and skill labels |
| C6 weak-span circularity | Stage 1 flags from the greedy decode only; Stage 2 samples only flagged windows and never flags |
| C7 bootstrap with 3 lecturers | No lecturer-level resampling; per-lecture results, stratified permutation test, within-lecture bootstrap, k-of-5 consistency |
| C8 question source | Written from the whole lecture; support sentences verified against audio |
| M1 A-turbo and G missing | Added to the phase table, sprint 3, Gantt, Chapter 1 schedule text |
| M2 B* rule | R2 vs R1 and R4 vs R3, answer-quality guard, 5 points described as relevance threshold |
| M3 chain and H1 | B-C-E-D chain stated; baselines named; C+N exploratory arm; H1 and Holm family include A-turbo and G |
| M4 weighted kappa citation | Cohen 1968; Krippendorff, Holm, McNemar, NLLB added |
| M5, M6 | OCR-only tier rule, LibreOffice rendering step, Arabic clitics, letter-name table for short acronyms |
| M7 data dictionary | run_id, coreq_expr, annotator choices, Glossary, Quality record |
| M8 figures | Sprints under GP2 only, course material, voice arrow, OCR on CPU, frames and retrieval arrows, Stage 1 and 2 labels |
| M9, M10 | Student-facing features paragraph, PDPL 24/2023, trial consent, mechanical claim withholding, keep-alive, T=0 repeats |
| M11 | Abbreviation table has full borders; unused entries removed, missing ones added |
| M12 | Download note; venue upgrades for four arXiv entries |

Not verified here: the three YouTube links (YouTube blocked automated checks), and the MaLa-ASR page range (Interspeech 2024 pages not found). EMNLP pages 16100–16110, NAACL short pages 550–564 and Findings of ACL pages 2318–2335 were confirmed on the ACL Anthology.
