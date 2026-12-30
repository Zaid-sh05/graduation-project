> **DRAFT v0, 2026-12-27.** Winner of a 6-agent design tournament (Arena). Plan and hypotheses only: no result here has been measured; every `[TBM]` is still empty. References were checked by research agents and must be re-opened by the team before use; [17] is unverified. Not yet agreed with the supervisor.

# Murshidi AI - Chapter 3 "Data and Methodology": design brief and content plan

## 0. Assumptions and short answer

Assumptions: (1) a proposal-stage chapter: every result is a plan until measured; numbers marked `[TBM]` (to be measured) stay empty until an experiment fills them; (2) the RQs are "proposed" until Dr. Hossam Almahasneh agrees them; (3) no raw lecture is published or committed to git.

**Answer.** Hybrid: CRISP-DM (adapted) for the data/AI work, nested in an iterative software lifecycle. Keep the architecture with five changes (section 2). The single research contribution: **evidence-gated, slide-grounded sentence-level correction of Arabic-English code-switched lecture ASR**, judged by downstream QA. Idea A is adopted and sharpened. Idea B is not adopted as a "numbers language"; it becomes two measured questions with multilingual embeddings as default.

**Analogy behind the design.** OCR post-correction and medical dictation checked against a drug formulary share this shape. Both: propose candidates from a lexicon, accept a change only when an independent source supports it, keep the original beside the correction, measure on the downstream task. The analogy breaks in two places: a formulary is closed while a lecture glossary is open, and "supported by the slide" is not "said by the lecturer". So the design has an abstain outcome, a time-aligned evidence rule, and a separate metric for wrong-but-supported edits.

---

## 1. Methodology framework decision

**Chosen: CRISP-DM (6 phases) inside 2-week software sprints.** The template requires hybrid projects to relate the AI workflow to the SDLC.

| Alternative | Why not primary |
|---|---|
| Pure CRISP-DM | Silent on UI, requirements, deployment |
| ML lifecycle / MLOps | Too heavy for a one-laptop demo; borrow only data versioning, seeds, experiment log |
| Waterfall | Cannot absorb ASR/LLM results that change the design |
| KDD / SEMMA | No business-understanding phase |

CRISP-DM fits: Business Understanding and Evaluation map to objectives and RQs; its loop-back arrows match "if term error stays high, change the correction stage".

| CRISP-DM phase | Project 1 (to Jan 2027) | Project 2 | Steps |
|---|---|---|---|
| Business understanding | Objectives, RQs, success criteria | Revisit with results | all |
| Data understanding | 3-clip pilot, EDA, plan/ESCO profiling | Full corpus profiling | 1-2 |
| Data preparation | Normalisation, glossary builder, segmenter prototype | Final set, full annotation | 2, 4, 5, 7 |
| Modelling | **Run: A, A+. Smoke test only: B (10 sentences, no claim). Specified, not run: C, D, E, gate** | C, D, E, gate implemented, tuned | 3, 6, 8 |
| Evaluation | Protocol frozen; dev-only numbers `[TBM]` | Dev/test, error analysis | all |
| Deployment | docker-compose skeleton | Demo mode, user trial | worker, API |

Rule: the AI track never edits the planner. Repeatability: an `experiments/` folder, one YAML per run (model id and revision, seed, prompt hash, data manifest SHA-256), results appended to `results.csv`.

---

## 2. Architecture verdict

**Keep:** one FastAPI service, PostgreSQL + pgvector, jobs-table queue, outbound-polling GPU worker, swappable LLM gateway, Next.js RTL client. Redis/Celery adds parts with no measured need.

| # | Change | Reason | Cost |
|---|---|---|---|
| 1 | Split step 6 into **6a candidate generation** and **6b evidence gate**, with an `edits` audit table | Makes the novelty a separable, countable module | 1 table, ~1 day |
| 2 | Store `raw_text`, `corrected_text`, `edit_evidence` per sentence | Auditability; citations fall back to raw | small |
| 3 | Chunk = **topic segment over sentences**; sentence is the stored atom | Idea A; a citation points to one sentence + timestamp | ~2 days |
| 4 | One multilingual embedding model (BGE-M3 or multilingual-e5) in pgvector; translation is an optional experiment arm, off by default | Idea B | none |
| 5 | `lang_span` tags (AR/Latin) per token at step 6 | Code-switch handling, term-level metrics | small |

Arabic-specific handling:
- **ASR language:** detect language once from the first 30 s window; recent faster-whisper versions have a multilingual option (verify in the pinned version). Fallback: 30 s chunks decoded with language unset, detected language logged. Never force `ar` or `en` for a whole lecture.
- **Normalisation (matching and metrics only; display text unchanged):** remove tatweel and diacritics; unify alef forms; ya/alef maqsura; Arabic-Indic to ASCII digits; NFC; reversible map.
- **Dialect:** Jordanian/Levantine is not MSA. No dialect-to-MSA step; WER is measured on a hand-corrected set; dialect is a stated limitation.
- **Diacritics:** ASR output is unvocalised; ambiguity is resolved by sentence + slide context (Idea A's real justification). No diacritiser.
- **Script bridge (conditional).** *Hypothesis H0:* Whisper often writes English terms in Arabic letters while slides are Latin. This is not assumed. EDA item 7 measures how Whisper writes the terms in the gold set (Arabic script / Latin / dropped). Only if Arabic-script renderings are common is the bridge built: for each glossary term, generate 1-3 Arabic renderings from a small hand rule table (v to ف, p to ب, g to غ/ج/ق, short vowels dropped), reduce both sides to a consonant skeleton, compare by normalised edit distance. Rule-table recall is measured `[TBM]`. If Whisper outputs Latin, plain Latin fuzzy matching replaces the bridge.

**Separable novelty vs engineering**

| Engineering (must work, not novel) | Research contribution (to be measured) |
|---|---|
| FFmpeg, Whisper, scene detection, OCR, pgvector, API, UI, planner, ESCO difference | Evidence-gated, slide-grounded sentence-level correction for AR/EN lecture ASR and its effect on QA and retrieval |

---

## 3. The novel part

### 3.1 Contribution, gate, hypotheses

**Roles.** The LLM reads the sentence, neighbours and slide text and *proposes* repairs and ranks candidates. The gate only *vetoes*. Whether context helps is therefore tested by ablation, not assumed.

**Gate (step 6b).**
1. *Weak span:* word probability below a threshold, or an English-like term in Arabic script, or disagreement across k sampled decodes.
2. *Candidates:* LLM proposals plus glossary terms within distance tau (skeleton or Latin fuzzy).
3. *Evidence tiers.* **T1 (apply):** candidate appears in the slide text (OCR/PPTX) shown in that time window or an adjacent slide, OR repeats as a high-probability occurrence elsewhere in the same lecture; AND distance <= tau. **T2 (suggest only):** supported only by the global glossary. T2 is logged and shown as a hint, never applied, never used for citations.
4. Otherwise keep raw. Every decision goes to `edits`.

**Stated limits.** (a) The gate bounds fluency hallucination ("sensible but not said"), not a wrong substitution supported by a nearby slide term ("precision" for "decision" when both are on the slide). Mitigation: weak-span flag plus T1, original kept beside correction, and a separate count of **mis-supported edits**. (b) Recall ceiling: terms the lecturer says but never shows or repeats cannot be repaired by design. The share of gold term errors reachable by T1 is computed in EDA before any modelling (item 6); it is reported as the ceiling of the method.

**Systems compared** (each differs from the previous by one factor):
A raw Whisper; A+ Whisper with glossary `initial_prompt`; B LLM sentence correction, no context; C = B + current-slide text; **E = C + gate (no neighbours)**; D = E + window of 2-3 neighbouring sentences (sentence memory).
Contrasts: C vs B = slide context; E vs C = gate; D vs E = sentence memory (Idea A's actual claim).

**Hypotheses.**
- H1: D and E beat A and B on technical-term QA accuracy; D beats E only if sentence memory adds value (a null D = E is reportable).
- H2 (safety): among applied edits, the harmful share (unsupported or mis-supported) is low. Applied edits are pooled across dev and test runs (reported separately). With at least 60 annotated applied edits, report the exact one-sided 95% upper bound (0/60 gives 4.9%; the two-sided Clopper-Pearson would be about 6%, and we state which one we use). With fewer than 60, report counts only and make no threshold claim. The acceptable bound is a supervisor decision. Because T1 is strict, the edit count may fall short; the EDA ceiling tells us early, and the fallback is to widen the annotated span.

**Prior-art delta.** LLM correction of ASR output is established ([1] HyPoradise; [2] code-switching GER). Slide text as ASR context is also established: [8] SlideSpeech corpus, [9] MaLa-ASR (multimedia-assisted LLM-based ASR) and [10] a study of slides as context for conference-talk transcription. "Slides help ASR" is therefore not our claim. Open for us: (i) Arabic-English code-switched university lectures, (ii) an audited apply/suggest/abstain gate with harm metrics, (iii) downstream QA/citation effect rather than WER alone. A limited search cannot prove absence; Chapter 2 must write "to our knowledge".

**N-best.** faster-whisper returns one hypothesis, not an N-best list as in [1]. Plan: `word_timestamps=True` for per-word probability; alternatives = beam output plus k=3 sampled decodes (temperature 0.4-0.8, fixed seeds), about 4x ASR time, so on gold/pilot segments only; state the difference from [1].

### 3.2 Topic-coherent segmentation

| Method | Arabic fit | Verdict |
|---|---|---|
| TextTiling [5] | Lexical overlap; clitics hurt | Baseline with light clitic stripping |
| C99 [6] | Same weakness | Optional baseline |
| **Embedding-similarity valley detection** (multilingual embeddings, smoothed adjacent-window cosine, depth-thresholded minima; cf. [7]) | Language-agnostic, handles code-switching | **Primary** |
| LLM boundary detection | Costly, unstable at 6 GB | Optional |
| Slide-change prior (PySceneDetect) | Language-free, strong in lectures | **Combine:** slide change = boundary candidate; valleys refine inside a slide |

Evaluate with Pk and WindowDiff [11] on hand-labelled segments `[TBM]`. Slide boundaries may be hard to beat; report that if so.

### 3.3 Idea A and Idea B

**Idea A.** Sound; it is the core, with two corrections: "bigger tokens" should read "context-conditioned sentence-level processing" (the LLM tokenises anyway); memory is bounded (previous 2-3 sentences, current slide, top-k glossary slice), not the whole lecture.

**Idea B.** *Sound:* one shared space helps cross-lingual matching; multilingual encoders already provide it [3],[4],[12]. *Misconception 1:* Unicode code points identify characters, not meaning; useful numbers are learned embeddings. *Misconception 2:* translating first can hide dialect, code-switched terms and the very ASR errors being repaired. *Open question:* Etxaniz et al. [13] report that translating input to English can help some tasks; whether it does for Arabic-English lecture QA with a small local model is unknown and testable.

**Defensible version B\*, same question set in Arabic and English phrasings:**
- *Retrieval:* R1 native multilingual embedding; R2 translate Arabic sentences to English, then embed; R3 R1 on corrected text. Metrics recall@k, MRR.
- *Answer quality:* Q1 answer directly in the question language; Q2 translate question and sources to English, answer, return Arabic; Q3 answer in English then translate. Metrics: correctness (two annotators), citation precision.
- Translation tools to check at install: NLLB-200 distilled or a quantised Ollama LLM.
- *Decision rule:* adopt translation only if it beats native by a pre-set margin on a paired test within the latency budget. Unmeasured hypothesis: it does not win on code-switched sentences.
- *Power:* with 60-100 questions only large effects (roughly 15-20 points; about 25 discordant pairs) are detectable; smaller differences are "inconclusive", not "no effect". The 20-30 pilot questions debug the protocol only.

### 3.4 Realistic vs out of scope
By 2027-01-04 (Project 1): install, run Whisper on 3 short clips, EDA, segmentation draft, A vs A+ on about 8 gold minutes, B smoke test, question seeds. Project 2: C, D, E, gate and B\* on a frozen split. Out of scope: ASR fine-tuning, diacritisation, dialect ID, diarisation, own translation model, voice-assistant evaluation, multi-university generalisation.

### 3.5 Prior-art map (all arXiv/ACL pages opened this session unless marked)

| # | Reference | Status |
|---|---|---|
| [1] | C. Chen et al., "HyPoradise: An Open Baseline for Generative Speech Recognition with Large Language Models," NeurIPS 2023 (Datasets and Benchmarks), arXiv:2309.15701. https://arxiv.org/abs/2309.15701 | verified |
| [2] | C. Chen et al., "Generative error correction for code-switching speech recognition using large language models," arXiv:2310.13013, 2023. https://arxiv.org/abs/2310.13013 | verified (preprint) |
| [3] | J. Chen et al., "M3-Embedding (BGE-M3)," arXiv:2402.03216, 2024. https://arxiv.org/abs/2402.03216 | verified |
| [4] | L. Wang et al., "Multilingual E5 Text Embeddings: A Technical Report," arXiv:2402.05672, 2024. https://arxiv.org/abs/2402.05672 | verified |
| [5] | M. A. Hearst, "TextTiling," Computational Linguistics 23(1), 1997. https://aclanthology.org/J97-1003/ | verified |
| [6] | F. Y. Y. Choi, "Advances in domain independent linear text segmentation," NAACL 2000. https://aclanthology.org/A00-2004/ | verified |
| [7] | A. Solbiati et al., "Unsupervised Topic Segmentation of Meetings with BERT Embeddings," arXiv:2106.12978, 2021. https://arxiv.org/abs/2106.12978 | verified (preprint) |
| [8] | H. Wang, F. Yu, X. Shi, Y. Wang, S. Zhang, M. Li, "SlideSpeech: A Large-Scale Slide-Enriched Audio-Visual Corpus," ICASSP 2024, arXiv:2309.05396. https://arxiv.org/abs/2309.05396 | verified (arXiv page: title, authors, ICASSP 2024 comment) |
| [9] | G. Yang, Z. Ma, F. Yu, Z. Gao, S. Zhang, X. Chen, "MaLa-ASR: Multimedia-Assisted LLM-Based ASR," arXiv:2406.05839, 2024 (Interspeech 2024 per linked DOI; not stated on the page). https://arxiv.org/abs/2406.05839 | verified (title, authors); venue unconfirmed |
| [10] | S. Sinhamahapatra, J. Niehues, "Do Slides Help? Multi-modal Context for Automatic Transcription of Conference Talks," arXiv:2510.13979, 2025 (preprint). https://arxiv.org/abs/2510.13979 | verified |
| [11] | L. Pevzner, M. A. Hearst, "A Critique and Improvement of an Evaluation Metric for Text Segmentation," Computational Linguistics 28(1), 2002 (WindowDiff). https://aclanthology.org/J02-1002/ | verified; original Pk paper (Beeferman et al.) unverified |
| [12] | F. Feng et al., "Language-agnostic BERT Sentence Embedding," arXiv:2007.01852 (ACL 2022). https://arxiv.org/abs/2007.01852 | verified |
| [13] | J. Etxaniz et al., "Do Multilingual Language Models Think Better in English?," arXiv:2308.01223, 2023. https://arxiv.org/abs/2308.01223 | verified |
| [14] | A. Radford et al., "Robust Speech Recognition via Large-Scale Weak Supervision (Whisper)," arXiv:2212.04356, 2022. https://arxiv.org/abs/2212.04356 | verified |
| [15] | P. Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," NeurIPS 2020, arXiv:2005.11401. https://arxiv.org/abs/2005.11401 | verified |
| [16] | S. Es et al., "Ragas," arXiv:2309.15217, 2023. https://arxiv.org/abs/2309.15217 | verified (preprint) |
| [17] | P. Chapman et al., "CRISP-DM 1.0," SPSS, 2000 | **unverified**: confirm the document before submission; keep the citation but do not claim it is checked |

ArzEn and Mixat (code-switched Arabic-English corpora) are not cited: unverified; Chapter 2 owner checks them.

---

## 4. Section-by-section content plan

### 3.1 Overview (write now)
"This chapter adopts CRISP-DM [17] for the data and AI components, nested in an iterative software lifecycle, because Murshidi AI combines a deterministic rule engine with a data-driven lecture pipeline. It describes data sources, availability and ethics, preprocessing, validation design and the planned evaluation of one research component: evidence-gated sentence-level correction of code-switched lecture transcripts. No results are reported; planned experiments are marked as such." Figure 1 here.

### 3.2 Data Availability

| Dimension | Rating | Evidence / action |
|---|---|---|
| Data and permissions | Amber | Lectures: access exists via a student account, but rights belong to the lecturer and AAU; written instructor consent needed (see wording). Study plan: official AAU documents. ESCO/O*NET: open; check licence text, record version/date |
| Computing | Green pilot / Amber full | i5-13420H, 15.6 GB RAM, RTX 4050 6 GB: Whisper small/medium fit; large-v3 `[TBM]` |
| Technical skills | Amber | ASR/OCR on Windows is the risk; WSL fallback |
| Deployment | Green | docker compose on one laptop |
| Cost | Green | local/open models; free-tier API optional |

| Source | Type | Volume | Access |
|---|---|---|---|
| Recorded lectures + slides | video/audio, PPTX/PDF | Pilot 3 clips of ~10 min; Project 2 target 8 lectures `[TBM]` | University portal via team member's account; private storage; instructor consent |
| AAU study plan, course descriptions | PDF/web | 1 programme, ~40-60 courses | Official documents, transcribed to tables |
| ESCO / O*NET | CSV/DB | check counts at download | Open licences |
| Course PDFs/slides | PDF/PPTX | 2-3 courses | University material; glossary/context only, not redistributed |

**Ethics wording (copyable):** "Lecture recordings and slides are the intellectual property of the lecturers and Amman Arab University. A team member's account provides access only; it does not transfer rights. The recordings are used solely for academic research, and only after written consent from each lecturer and approval of the supervisor; no clip is used in the report before that consent is on file. Recordings are stored locally, are not redistributed or committed to version control, and only derived non-identifying artefacts (short transcript excerpts, metrics) appear in the report. Lecturers are referred to by codes (L1, L2); incidental student voices are not transcribed. The system is a study aid and makes no eligibility or grading decisions." Local models by default so no recording leaves the machine; check university terms before any external API. **Fallback:** if any consent is refused, the pilot uses a mock lecture recorded by the team.

### 3.3 Methodology Process (draft)
"The workflow follows CRISP-DM: business understanding (objectives O1-O6, RQ1-RQ3), data understanding (pilot EDA), preparation, modelling, evaluation, deployment, with loops back from evaluation when term-level error or harmful edits are high. A two-week-sprint software lifecycle delivers the planner, API, worker and UI; the AI track never modifies the planner. Every experiment is a YAML record (model revision, seed, prompt hash, data manifest hash) appended to a results file, so any figure can be regenerated." Objectives to evaluation: O1 rule-engine tests; O2-O3 RQ1-RQ2; O4 skill-gap tests; O5-O6 requirements. Requirements (short): FR upload lecture, cited summary, ask question, what-if plan, skill gap; NFR RTL correctness, citation on every generated claim, offline on the laptop, latency for a 10-minute clip `[TBM]`.

### 3.4 Data collection and dataset description
- **Lecture:** `lecture_id, course_code, lecturer_code, language_mix, duration_s, has_slides, slide_count, recording_date, consent_ref`
- **Sentence:** `sentence_id, lecture_id, t_start, t_end, raw_text, corrected_text, lang_spans, slide_id, segment_id`
- **Edit:** `edit_id, sentence_id, span, candidate, tier (T1/T2/abstain), evidence_ref, judged (ok/unsupported/mis-supported)`
- **Gold term:** `term_id, surface_raw, surface_gold, is_technical, lang, annotator`
- **Question:** `q_id, lecture_id, text, language, gold_sentence_ids, gold_answer, type`
- **Course/plan:** `course_code, credits, prerequisites, offered_term`; **Skill:** `skill_id, label_en, label_ar?, source, version`

There is no single target: gold transcript (ASR), gold answer/sentences (QA), rule outcome (planner). Quality items: silence, music, low SNR, missing slides, OCR failure rate.

### 3.5 EDA (all `[TBM]`)
1 Lecture inventory table. 2 Latin-script token share per lecture. 3 Detected-language timeline per 30 s window. 4 Speech-rate and silence histogram. 5 OCR quality (tokens per slide, term-like share). 6 Technical-term frequency and **gate ceiling**: share of gold technical terms present on slides or repeated in the lecture. 7 **How Whisper writes English terms** (Arabic script / Latin / dropped) to test H0. 8 Segment and sentence lengths. 9 Prerequisite-graph degrees; ESCO skills per path. No faces or raw audio in figures; short coded excerpts.

### 3.6 Preprocessing and features
16 kHz mono audio, optional VAD, ASR, normalisation (section 2), sentence split (Whisper punctuation, else pauses), script-based language tagging, slide text cleaning (drop page numbers and footers; prefer PPTX/PDF text layer, OCR otherwise), glossary build, embeddings. Gate features: word probability, distance, in-slide flag, repetition flag. Thresholds (tau, depth cutoff) tuned on dev lectures only.

### 3.7 Validation Design (draft)
"Splits are made by lecture, never by sentence, because neighbouring sentences and the glossary would leak. Lectures are grouped by lecturer; the test set includes at least one unseen lecturer. A lecture's glossary is built from its own slides and course material, never from its gold transcript. Thresholds and prompts are tuned on development lectures only, frozen with a commit hash, and run once on test lectures. Baselines: A, A+, B; BM25 for retrieval; a hand-written truth table for the planner. Uncertainty is reported with counts, paired bootstrap or McNemar tests on identical questions, and confidence intervals; conclusions are limited to the lecturers and courses sampled."

| Item | Project 1 pilot | Project 2 plan |
|---|---|---|
| Lectures | 3 clips (~10 min) | 8; dev 3, test 5 incl. 1 unseen lecturer |
| Gold transcript | ~8 min (3 clips, 2-3 min each) | ~40 min (8 x 5 min) |
| Effort | ~2-3 h per 10 gold min incl. checking `[TBM]` | ~7-10 h per annotator plus 20% double annotation |
| Questions | 20-30 (protocol debugging only) | 60-100, written by one student, checked by a second |
| Agreement | none claimed | Cohen's kappa on a 20% overlap |

| Task | Metric |
|---|---|
| ASR | WER, CER on normalised text (jiwer), per language span |
| Terms | term-error rate, term recall |
| Correction safety | unsupported and mis-supported edit shares, counts, exact one-sided 95% bound; min 60 edits for a threshold claim |
| QA | correctness (3-point) by 2 annotators, per system |
| RAG faithfulness | citation precision, claim coverage; Ragas [16] only as a secondary signal checked against humans |
| Retrieval | recall@k, MRR |
| Segmentation | Pk, WindowDiff [11] |
| Planner | pass rate on listed cases (proves only those cases) |
| Skill gap | precision/recall of set difference vs hand-made sets |

The LLM judge, if any, must not be the correcting model. LLM runs: temperature 0, fixed seed, one repeat to show variance.

### 3.8 Modelling approach (draft)
"Six systems are compared (A, A+, B, C, E, D; section 3.1), each adding one factor. The correcting model is a quantised 3-8B instruct model served by Ollama that fits 6 GB; Qwen2.5-7B and Llama-3.1-8B at 4 bit are candidates, tested for Arabic before commitment. ASR and LLM run sequentially because 6 GB cannot hold both. Retrieval embeds sentences with a multilingual model; the tutor answers only from retrieved sentences, cites ids, and suppresses claims without a source. The planner is plain Python rules over the study-plan tables; the skill gap is a SQL set difference between path skills and inferred student skills."

### 3.9 Tools, reproducibility, deployment
Python 3.11 (3.14 wheels for torch/ctranslate2/OCR may lag; verify), pinned faster-whisper, FFmpeg, PySceneDetect, EasyOCR (ar+en) or Tesseract, sentence-transformers, FastAPI, PostgreSQL+pgvector, Next.js, Docker Compose, pytest. Seeds fixed, model revisions pinned, `requirements.lock`, Git tag per milestone.

---

## 5. Figures and tables

**Style for light and dark viewers.** Every figure is exported with an opaque white panel, a 1 px grey border and dark text inside it; so it reads the same on light or dark pages (transparent PNGs with black text fail on dark). One palette: blue = deterministic/engineering, orange = research module, grey = storage, mid-grey arrows. Arabic and Latin fonts embedded. Diagrams: draw.io (one file, shared styles, SVG + 300 dpi PNG). Plots: matplotlib with one `style.mplstyle`, white facecolor, `arabic-reshaper` + `python-bidi` for Arabic labels.

| # | Caption | Purpose | Content spec | Tool |
|---|---|---|---|---|
| F1 | "Phases of the adopted methodology" | Template-required workflow figure | Six CRISP-DM boxes in a loop (Business, Data understanding, Preparation, Modelling, Evaluation, Deployment) with back-arrows Evaluation to Preparation and Modelling; below, a band of sprints 1-6 as the SDLC; vertical dashed line splitting Project 1 / Project 2 with shaded boxes for what is done in P1; artefact labels on arrows (data manifest, experiments YAML) | draw.io |
| F2 | "System architecture of Murshidi AI" | Architecture verdict | Left: Next.js client (RTL/EN, optional voice). Centre: FastAPI box with modules Planner, Lecture, Career, Tutor, LLM gateway. Right: PostgreSQL+pgvector (tables, jobs, embeddings) and file store. Bottom: GPU worker with an outbound-only arrow to jobs table; LLM gateway to Ollama/free API | draw.io |
| F3 | "Lecture pipeline with the research module outlined" | Show steps 1-8 and the novelty | Eight steps left to right; steps 3 and 4-5 as parallel lanes merging at step 6a/6b (orange outline); outputs to edits table, segmentation, embeddings, cited summary | draw.io |
| F4 | "Evidence gate decision flow" | Define apply/suggest/abstain | Flowchart: sentence to weak-span test; no = keep raw; yes = candidates; diamond "T1 evidence?" yes = apply, else "glossary only?" yes = suggest (T2), else abstain; all exits write to edits | draw.io |
| F5 | "Compared systems" | Ablation design | Matrix rows A, A+, B, C, E, D; columns: glossary prompt, LLM, slide text, gate, neighbours; filled cells = used; right column names the contrast it supports | matplotlib table or draw.io |
| F6 | "Validation split and leakage controls" | Show group-by-lecture split | Eight blocks (lectures) coloured dev/test, lecturer labels grouped, one unseen lecturer; arrows from each lecture's own slides to its own glossary; red crossed arrow from gold transcript to glossary | draw.io |
| F7 | "Data flow and privacy boundary" | Ethics evidence | Dashed box "laptop"; recordings and models inside; only metrics and coded excerpts crossing to the report; external API arrow crossed out by default | draw.io |
| F8 | "Entity-relationship diagram" | Data dictionary overview | Entities courses, prerequisites, lectures, sentences, edits, segments, jobs, skills with keys and 1-N arrows | draw.io or dbdiagram export |
| F9 | "Language mix per lecture" | EDA 1-3 | x: lecture; y: share of tokens 0-100%; stacked bars Arabic / Latin | matplotlib |
| F10 | "Detected language over time" | EDA 3 | x: minutes; y: lecture; coloured strips per 30 s window | matplotlib |
| F11 | "Gate ceiling and term script" | EDA 6, 7 | Two bar panels: x: lecture; y: share of gold terms on slide/repeated; second panel: how Whisper writes terms (3 stacked classes) | matplotlib |
| F12 | "Segment length distribution" | EDA 8 | x: seconds; y: count; histogram, slide-based vs valley-based overlaid | matplotlib |
| T1 | "Framework comparison" | Justify choice | section 1 alternatives table | Word |
| T2 | "Phase mapping, Project 1 vs 2" | Scope | section 1 mapping table | Word |
| T3 | "Feasibility assessment" | Template | section 3.2 tables | Word |
| T4 | "Data dictionary" | Template | section 3.4 fields with type, example | Word |
| T5 | "Metrics per task" | Validation | section 3.7 table | Word |
| T6 | "Requirements" | Template | FR/NFR table | Word |

---

## 6. Experiment plan for this machine

**Install:** `winget install Gyan.FFmpeg`; new Python 3.11 venv; `pip install faster-whisper jiwer scenedetect[opencv] easyocr`; `ollama pull` one small instruct model; use WSL if CTranslate2/CUDA wheels fail; check `nvidia-smi` first; leave Python 3.14 untouched.

**Sample:** 3 clips of ~10 min from 2 lecturers/courses (one heavily code-switched, one with dense slides), downloaded into a git-ignored folder outside OneDrive, only after instructor consent (section 3.2).

**Pitfalls:** FFmpeg not on PATH; CTranslate2/cuDNN DLL mismatch; Arabic console garbage (`PYTHONUTF8=1`); reversed RTL text in matplotlib; mixed-order Arabic OCR; Whisper and a 7B LLM cannot share 6 GB; OneDrive locking big files; sleep mode killing runs.

| Risk | Fallback |
|---|---|
| Whisper medium too slow | `small`; large-v3 on CPU for the gold clip only |
| Poor Arabic slide OCR | PPTX/PDF text layer (python-pptx, pymupdf installed) |
| LLM Arabic weak | Correct English-term spans only; Arabic left raw |
| Too few T1 edits for H2 | Widen annotated span; report counts only |
| Correction shows no gain | Report as finding; contribution is gate, audit, protocol |
| Consent refused | Team-recorded mock lecture |
| Supervisor rejects RQ1 | RQ2 (cited RAG faithfulness) becomes the core |

---

## 7. Schedule to 2027-01-04 (Chapter 3 only; pilot scope matches section 1)

| Date | Work | Output |
|---|---|---|
| 12-27 | Supervisor meeting on decisions; request instructor consent; fix F1; installs | Decisions, F1 |
| 12-28 | FFmpeg + Whisper small/medium on clip 1 (time, VRAM); text 3.1, 3.3 | Runtime table |
| 12-29 | Clips 2-3; EDA items 1-5, 7; draft 3.4, 3.5 | F9-F11 |
| 12-30 | Gold-correct about 8 min total (split between 2 people); draft 3.2 | Gold v1 |
| 12-31 | **Build day:** glossary builder, slide-text extraction, B prompt; EDA item 6 (gate ceiling); WER/CER and term errors for A and A+ | First dev numbers `[TBM]` |
| 01-01 | Segmentation: valley vs slide boundaries vs TextTiling, Pk on hand-labelled segments; draft 3.6, 3.7; F5-F6 | Segmentation table |
| 01-02 | B smoke test on 10 sentences (prompt check, no claim); draft 3.8, 3.9; F2-F4, F7-F8 | Pilot only |
| 01-03 | Integrate with Chapters 1-2; check IEEE order; mark `[TBM]`; RQ consistency | Full draft |
| 01-04 | Proofread; figures checked on a dark background; submit | Final |

**Decisions with the supervisor:** (1) hybrid framework and RQ wording; (2) RQ1 as research core and the harmful-edit criterion; (3) consent route for lecturers and use of external APIs; (4) gold size and lecture count for Project 2; (5) whether B\* is an experiment or a design decision; (6) acceptable ASR/LLM sizes for the demo; (7) whether planner accuracy is an RQ or only a test result.

## 8. How to treat numbers
Every figure here is a plan or hypothesis. Keep `[TBM]` until a result is in `results.csv`. Reference status is stated per row in section 3.5.
