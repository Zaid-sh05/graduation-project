# Handoff / progress log (written 2026-12-27, for resuming on another PC)

Read this first when starting a new Claude session. Replies to Zaid are in Arabic. Commits use Zaid's own identity, never AI trailers.

## 1. Where we are
- **Defence: 2027-01-09.** Report deadline before the defence is not set (we plan to freeze the report on 2027-01-04).
- Project 1 deliverable = 3 chapters: Introduction (Ahmed), Related Works (Ibraheem), Methodology (Zaid, hardest). Hesham: weekly forms, Report 3 and 4.
- Form_01, Form_02, Form_03 (week 10), Report 2 are filled in `filled-reports/`. Form_03 week 10 still lacks attendance, meeting mode and supervisor feedback. Weeks 8/9 forms say semester "Second 2025/2026"; the template says **First 2026/2027**.
- Form_04, 09, 11 not started (no data yet).
- Weekly deliverable due **2026-12-29**: methodology draft + updated Related Work draft.

## 2. Methodology chapter: decisions made
- Design = winner of a 6-agent tournament: `docs/methodology-design.md` (DRAFT v0, plans/hypotheses only, nothing measured, references must be re-opened and checked; [17] unverified).
- Framework: CRISP-DM adapted, nested in 2-week software sprints.
- Architecture kept (FastAPI + Postgres/pgvector + jobs table + outbound-polling GPU worker) with 5 changes: split step 6 into 6a candidates / 6b evidence gate with an `edits` table; store raw/corrected/evidence per sentence; chunk = topic segment over sentences; one multilingual embedding model (translation is an optional arm); per-token language spans.
- Research contribution (Idea A, approved by Zaid): evidence-gated, slide-grounded sentence-level correction of Arabic-English code-switched lecture ASR, judged by downstream QA. Systems A, A+, B, C, E, D compared (each adds one factor).
- Idea B (English as pivot language): Zaid's rationale = small LLMs understand English better than Arabic. Decision: keep as a **measured experiment (B\*)**, not as architecture. NOT yet tested; we can't claim it helps.
- Data for the pilot: **YouTube lectures** (Zaid approved), because AAU lecturers' recordings are not yet available. Zaid will ask the AAU lecturers tomorrow; written consent needed before any AAU clip is used in the report. Local files are deleted after the experiments.

## 3. Lab on Zaid's laptop (`C:\GP-Lab`, outside OneDrive and git)
Scripts are in `lab/` of this repo (no data). Recreate with `lab/install.ps1` (winget FFmpeg, Python 3.11 venv, faster-whisper, jiwer, scenedetect, yt-dlp, easyocr, CPU torch, nvidia cublas/cudnn pip packages). Whisper needs those cublas/cudnn DLL folders added with `os.add_dll_directory` (see `lab/probe.py`). Hardware: i5-13420H, 15.6 GB RAM, RTX 4050 6 GB.

Videos (local only, not in git; none are Creative Commons; cite URL + channel in the report, never redistribute):
| id | video | dialect | length | slides |
|---|---|---|---|---|
| v1 | https://youtu.be/mvWZdHi7raw (Elgouhary AI, Unsupervised Learning) | Egyptian | 7:17 | clear, English text |
| v2 | https://www.youtube.com/watch?v=9SFtiNMXf9A (Ibrahim Almosallam, Decision Trees) | Saudi | 22:12 | clear, full screen, mostly equations |
| v3 | https://www.youtube.com/watch?v=T7SU-9o7HCE (Ahmed Yousry, Decision Tree #31) | Egyptian | 31:08 | same deck as v2, screen recording inside a PDF viewer (needs cropping for OCR) |
Dropped: Ahmad Shhadeh NLP video (DRM protected, we did not bypass it).

Whisper benchmark, first 10 min of each video (v1 whole), one run each, beam 5, VAD, word timestamps (`lab/bench_results_2026-12-27.json`):
| model | v1 (437 s) | v2 (600 s) | v3 (600 s) | peak GPU memory (whole card) |
|---|---|---|---|---|
| small fp16 | 84 s | 67 s | 83 s | 1.05 GB |
| medium fp16 | 103 s | 74 s | 190 s | 2.79 GB |
Model load: medium 131 s the first time (download).

Observations (NO gold transcript yet, so these are impressions, not results):
- small writes English terms in Arabic letters ("سوبارفايز الليورنغ", "الكلاسفكيشن"); medium writes more of them in Latin (v1 Latin characters 219 -> 951) but still mixes. H0 of the design (a script bridge is needed) is partly supported and depends on model size.
- Failure types seen: repetition loop on small/v3 ("او" x28), invented English words in the v1 intro, CJK characters inside Arabic (small, probe), medium misheard benign/malignant as "B9 أم لجند". These motivate the evidence gate.
- Slides: v1/v2 clear; v3 small.

## 4. Open items, in order
1. **Gold transcripts**: pick ~3 min per video (term-dense, slide visible), prepare annotation files in `C:\GP-Lab\gold\` (Whisper draft with timestamps + audio snippets), Zaid/Hesham/Ibraheem each correct one video. Rules: English terms in Latin script, Arabic without diacritics, no added/removed words, `[?]` if unclear. Then script for WER and term-error rate (jiwer).
2. **Mini test of Idea B\***: ~20 questions on v1/v2, compare retrieval R1 (multilingual embedding) vs R2 (translate to English, then embed), recall@3; indicative only (20 questions cannot prove a small effect). Needs BGE-M3 (~2 GB) and NLLB (~2-3 GB) downloaded to `C:\GP-Lab`; waiting for Zaid's yes.
3. EDA items (language mix, Latin-script share, whether Whisper writes terms in Arabic/Latin script, gate ceiling) once gold exists.
4. Write Chapter 3 into the official template (`report/Graduation_Project_1_TEMPLATE.docx`), cover page with names/IDs/supervisor, figures F1-F12 per `docs/methodology-design.md` section 5 (opaque white panel so they read in light and dark mode).
5. Ask supervisor: framework + RQ wording, harmful-edit criterion, consent route, report deadline.
6. Zaid's own to-dos: email the 3 AAU lecturers (Egyptian Data Mining, Jordanian Image Processing, Jordanian NLP) for written permission; they offered to help.

## 5. Other state
- Personal Claude setup (skills, agents, memory, plugin list, setup script) is in the private repo `Zaid-sh05/Zaids-Claude-Setups`; on a new PC run `setup.ps1`, sign in again, set `AICOLLAB_VAULT`.
- The project's own Dev folder lives in OneDrive: `C:\Users\Admin\OneDrive - AAU.edu.jo\Dev\`. Heavy folders (node_modules, .venv) were deleted; rebuild with `npm ci` / `pip install -r requirements.txt`.
- Arena tournament files were temporary and are gone; the winning design is saved here in `docs/methodology-design.md`.

## Preliminary evaluation status (2026-12-28)

Scripts: `lab/prelim/` (copy to `C:\GP-Lab`, same layout as `lab/README.md`). Order: `prep_gold.py` -> `ocr_slides.py` -> `run_systems.py` -> (gold corrected by hand) -> `evaluate.py` -> `bstar.py`.

- Done: seeded 3-min gold windows (seed 2026) for v1, v2, v3; slide OCR (GPU build of torch is required, CPU takes ~30 s/frame); all systems run (A, A+, G, B, C, E and D at tau 0.2/0.3/0.4, qwen3 4B Q4).
- Waiting on people: hand-corrected `GOLD_correct_here` column in `vN_gold.csv` (v1 Hesham, v2 Ibraheem, v3 Zaid) and `questions.csv` (q_id,video,lang,question,gold_rows).
- Descriptive finding (no gold needed): with the 4B model the gate applies almost nothing (1 of 31 proposed edits in E@0.3); most proposed edits are Arabic-to-Arabic rewrites with no Latin term, which the gate abstains on. The 4B model also translated Arabic into English until the prompt forbade it (outputs are now checked; 2 rejected across all 208 rows).
- Not yet done: a 7B model arm (qwen2.5:7b, fits only if peak VRAM <= 5.5 GB), A-turbo arm, sampled-decode disagreement for weak spans, perceptual-hash slide alignment (time-window alignment is used because no slide files exist for these videos).
- Do not commit: `gold/`, `runs/`, `slides/`, `videos/` (lecture content).

## Preliminary results on v1 + v2 (2026-12-29) — indicative only

Gold: v1 corrected by Hesham, v2 by Ibraheem; v3 (Zaid) still pending. Aggregates are in `lab/results/` (no transcripts). Scripts in `lab/prelim/` (`python evaluate.py v1,v2 [tag]`, `python bstar.py gold`).

- Raw Whisper medium (A): WER 0.214, term-error rate 0.504 over 123 gold Latin terms (124 rows, two lecturers).
- qwen3 4B (B, C) does not change WER or term errors measurably; the gate (E, D) applies 1 edit. qwen2.5 7B (peak whole-GPU memory 4.1 GB, within the 5.5 GB limit): ungated B/C make 61-74 edits with 15-20% harmful; gated E/D apply 1-4 edits, none harmful, term-error rate 0.504 -> 0.463 at tau 0.4 (at most a few terms; not significant).
- G (glossary replacement, no LLM) lowers term errors (0.341 at tau 0.3) but 53% of its edits are harmful. A+ (glossary prompt) helps v1 (term errors 0.529 -> 0.265) and hurts v2 (0.381 -> 0.476, ~68 words dropped).
- B* on gold rows with 24 draft questions per language: recall@3 R1 0.67 / R2 0.75 (ar), 0.58 / 0.62 (en). One or two questions of difference; inconclusive under the pre-set rule (5 points with a positive lower bound).
- Caveats: gold was post-edited from the Whisper medium output (favors A); only two lecturers; questions are drafts written from the same text (need independent review); metrics normalize at script boundaries and ignore the article before a Latin term.
- Open: v3 gold, review of v1 gold (residual "ديتا" in rows 49, 52, 64, 66; row 2 changed to "اهلا بكم يا شباب"), independent questions, A-turbo arm.
