# Murshidi-AI: Bridging The Gap Between Academia And Real World
## Pivot Architecture v2 (`docs/pivot-architecture-v2.md`)

Status: design document for the 4-student AAU team and the graduation committee. Written 2026-12-31 against the repository state of that day. Nothing in it has been implemented in `prototype/`; every number that appears below is either a constant defined by this design, a value produced by running the formulas written here (marked *reference computation*), or a proposed acceptance target (marked *target*). There are no measured results in this document.

---

## 0. Summary and how to read

**What changes.** Murshidi-AI stops being "plan + lecture summaries + tutor + career" and becomes "plan + a three-stage active-learning loop + career":

```
Stage 1  What did you study today?   -> classify slide range / topic into ConceptNodes     (deterministic classifier + catalog)
Stage 2  Try it yourself             -> live parameterized simulation inside a chat-style shell (6 pre-built kernels, no LLM needed)
Stage 3  Solve a company problem     -> MarketGapTask run on the same kernel with hidden scenarios, graded by criteria, feeds a skill ledger
            |                                                                         |
            +---------------------- Career Pathfinder reads the ledger <--------------+
Academic Advising (plan + What-If) stays a separate, pure, deterministic module that no AI code can write to.
```

**Evidence labels used throughout**

| Label | Meaning |
|---|---|
| `[REPO]` | Fact verified by opening the named file on 2026-12-31. |
| `[A-n]` | Assumption. Listed once, in section 7, with the question to the user. |
| `[D-n]` | Design decision. Each carries a one-line "chosen over" rationale (table in 4.1). |
| `[SIMPLIFICATION]` | A deliberate model shortcut with a known ceiling. |
| `[VERIFY]` | A name or claim the team must open and check before citing it anywhere. |

**Reading order for the committee:** section 0, 1.5, 2.1, 2.2, 5.2. **Reading order for the builders:** 4, then 2.4, then 6.

**What this document does not decide** (isolated in section 7): Hugging Face versus Higgsfield AI; GP1/GP2 handling of the already written chapters; whether any package may be added; whether "ChatGPT-style" means free-form LLM chat in V1.

---

## 1. Rebrand, Keep/Retire Map and GP1/GP2 Risk Check

### 1.1 Name and strings

- English name: **Murshidi-AI: Bridging The Gap Between Academia And Real World**.
- Arabic short name stays «مرشدي». Arabic tagline: «مرشدي: جسر بين ما تدرسه وما تحتاجه سوق العمل» `[A-1]` (the brief gave no Arabic tagline; this is a draft for approval).
- Strings that carry the old positioning and must change when the prototype is touched `[REPO]`: `prototype/index.html` meta description («فهم الخطة والمحاضرة والمسار المهني»); `prototype/public/manus-routes.json` (routes `/lectures`, `/tutor`); `main.tsx` search placeholder («ابحث في خطتك أو محاضراتك»), nav labels «ذكاء المحاضرات» and «المساعد التعليمي», dashboard copy («راجعي محاضرة هندسة البيانات», «ملخص جاهز»), `demoSteps` 03 and 04; `prototype/plan.md` and `prototype/TODO.md` titles.
- Strings **outside** `prototype/` (README tagline "An intelligent platform for academic planning, lecture understanding, and career guidance", GP1 report titles, forms) are not touched by this document; changing them is an ask-first item (section 7, O-2).

### 1.2 Repository facts this design stands on

| # | Fact | Source |
|---|---|---|
| R1 | `prototype/` is one React + TypeScript + Vite app; dependencies are `react`, `react-dom`, `vite`, `typescript`, `@vitejs/plugin-react`, `lucide-react`, all declared `"latest"`. No chart, router, state or test library. | `prototype/package.json` |
| R2 | `package-lock.json` is tracked and pins react 19.3.1, vite 8.3.8, typescript 7.0.2; `Dockerfile` installs with `npm ci`, so builds are reproducible only if `npm ci` (not `npm install`) is used. | `prototype/package-lock.json`, `prototype/Dockerfile` |
| R3 | `tsconfig.app.json`: `strict: true`, target ES2022, `jsx: react-jsx`; no `noUnusedLocals`, so dead imports do not fail the build. | `prototype/tsconfig.app.json` |
| R4 | `main.tsx` (384 lines) holds every page. `type Page = 'dashboard' \| 'plan' \| 'lectures' \| 'tutor' \| 'adaptive' \| 'career' \| 'demo'`; routing is manual `history.pushState`; state is `useState` in `App`. | `main.tsx` L43, L137-200 |
| R5 | `courses` has 6 demo entries: AI-201 (passed), DS-210 (passed), DE-310 (current, prereq DS-210), ML-320 (current, prereq AI-201), MLO-401 (next, prereq **ML-320**), CV-402 (next, prereq AI-201). `prereq` is a single `string`. | `main.tsx` L46-62 |
| R6 | What-If is a boolean toggle that prints a fixed sentence: "defer DE-310 to semester 5 pushes MLOps one semester". It is not computed, and in the data MLO-401 depends on ML-320, not DE-310, so the sentence contradicts the repository's own `courses`. | `main.tsx` L310-317 vs L55-62 |
| R7 | Dashboard/plan numbers are literals: "12 / 18" earned hours, 68% and 67%, "٣ مواد متبقية". From `courses`, passed credits are 6, current 6, next 6; "12" counts current courses as earned. | `main.tsx` L64-71, L259-278, L314 |
| R8 | `demoSteps` has 5 entries: 01 plan, 02 What-If, 03 "نفكك المحاضرة" (page `lectures`), 04 quiz (`tutor`), 05 career. `advanceDemo` special-cases indices 1, 3, 4. | `main.tsx` L73-79, L171-188 |
| R9 | `LecturesPage` is a simulated player (`lecturePlaying`, `lectureProgress`) with hard-coded summary text; `TutorPage` is a chat panel plus a 3-option quiz (`quizAnswered`, `quizScore`); `AdaptivePage` derives its "1/3" figure from `quizScore`; `CareerPage` has literal skill percentages (82, 42, 36, 18). The `paths` array (L87-91) has four paths with exactly four skills each (Data Engineer: SQL, ETL / ELT, Data Modeling, Cloud Basics; Data Scientist: Python, Statistics, ML, Storytelling; MLOps: Docker, CI/CD, Monitoring, Kubernetes; Computer Vision: OpenCV, CNNs, PyTorch, Image Data) and literal `match` values 82, 68, 54, 47. There is no NLP path. | `main.tsx` L87-91, L323-357 |
| R10 | `styles.css` (51,839 bytes) line 1 is `@import url('https://fonts.googleapis.com/...')` (IBM Plex Sans Arabic/Mono). It already defines `.panel`, `.badge-*`, `.chat-panel`, `.chat-bubble`, `.ai-response`, `.suggestion-chips`, `.chat-composer`, `.quiz-options`, `.toggle-control`, `.disclaimer-banner`, `.skill-pills`, `.demo-step`, `.course-table`. Font weights used: 500 (25x), 600 (5x), 700 (2x). Three `@media` blocks; no `prefers-reduced-motion`. | `styles.css` |
| R11 | `docs/architecture.md` says "No internet dependency for the demo" and lists the Web UI as **Next.js**; the actual prototype is Vite and loads fonts from Google. Both statements are inaccurate for the prototype. | `docs/architecture.md`, `styles.css` L1 |
| R12 | README modules: Academic planner, Lecture intelligence (speech-to-text + slide OCR), Learning assistant (RAG + quizzes), Career Pathfinder (ESCO / O*NET), optional Voice assistant. Design principle: deterministic academic rules separate from AI text; every output points to its source. | `README.md` |
| R13 | `docs/HANDOFF.md` (2026-12-27): GP1 = Introduction, Related Works, Methodology only (`CLAUDE.md`); Chapter 3 is built on the lecture pipeline (evidence-gated, slide-grounded correction of code-switched Arabic-English lecture ASR); a pilot on three YouTube lectures with preliminary results labelled "indicative only"; defense **2027-01-09**; planned report freeze **2027-01-04**; backend FastAPI + PostgreSQL/pgvector + jobs table + outbound-polling GPU worker (RTX 4050 6 GB, Ollama). | `docs/HANDOFF.md`, `CLAUDE.md` |
| R14 | HANDOFF records that the 4B local model "translated Arabic into English until the prompt forbade it" and that small-model arms barely changed outputs; a 7B arm fits only if peak VRAM <= 5.5 GB. | `docs/HANDOFF.md` section "Preliminary evaluation status" |
| R15 | `filled-reports/` contains `Murshidi_AI_GP1_Report_Final.docx/.pdf`; `report/` contains `Chapter3_Methodology_Murshidi_AI.docx/.pdf` and three GP1 report drafts. **This document did not open them.** Their contents and whether "Final" means frozen are unverified. | directory listing |
| R16 | `prototype/public/manus-routes.json` lists the seven routes including `/lectures` and `/tutor`; `prototype/Dockerfile` serves `vite preview` on port 3000. | files |

R6, R7 and R11 matter for the design: the committee will be told that Advising is deterministic, but R6/R7 show it is currently hard-coded. Section 6 step S2 fixes this before anything else is built on top.

### 1.3 Keep / Retire / Transform / New map

| Module | Today `[REPO]` | Decision | Pivot form | Where it lands |
|---|---|---|---|---|
| Academic planner (`PlanPage`, `courses`) | static table, literals (R5, R7) | **KEEP** | Same page and visuals; numbers derived by `planStats(courses)`; `prereq: string` becomes `prereqs: string[]` | `advising/plan.ts`, `main.tsx` |
| What-If prerequisite simulation | fixed sentence (R6) | **KEEP, make real** | `simulateDeferral(courses, code, toTerm)` pure function; output lists every shifted course and the rule that caused it | `advising/plan.ts` |
| Dashboard | lecture-centred actions | **TRANSFORM** | Actions become "continue Stage 2 for DE-310#s09-14", "task waiting", "gap in `dist.failover-design`" | `main.tsx` |
| Lecture intelligence page, player state, upload card | `LecturesPage`, `lecturePlaying`, `lectureProgress` (R9) | **RETIRE** | Deleted, route `/lectures` redirects to `/topics` | `main.tsx`, `manus-routes.json` |
| Video slicing, scene detection, ASR (faster-whisper), ASR correction/gate, video-frame OCR, GPU worker, `lecture` job type | `docs/architecture.md`, `docs/methodology-design.md`, `lab/` | **RETIRE** | Not built, not mocked, not mentioned in the product UI. Code stays in git history; tag it `archive/lecture-pipeline` before deleting (D-10) | git tag only |
| Learning assistant: chat panel | `TutorPage` | **TRANSFORM** | Its CSS and layout become the Lab Chat Shell (2.4.1) | `ui/LabShell.tsx`, reuse `.chat-*` classes |
| Learning assistant: RAG over course material, MCQ quiz | `TutorPage` quiz (R9) | **RETIRE the static quiz; DEFER RAG to V2** | Quiz replaced by prediction probes derived from simulation runs (D-14); RAG needs a slide corpus that V1 deliberately does not store | V2 section 4.6 |
| Adaptive learning page | quiz-score driven (R9) | **TRANSFORM** | Reads the skill ledger; recommends next lab/task by a deterministic rule (3.3) | `main.tsx`, `core/skills.ts` |
| Career Pathfinder | literal percentages and `match` values (R9) | **KEEP, rewire** | Same four paths, now data in `core/careerPaths.ts`; a skill shows a level only when the ledger holds evidence, otherwise "unassessed"; readiness is shown with coverage; one conceptual skill is added to the Data Engineer path (2.5.4, `[A-13]`) | `main.tsx`, `core/skills.ts`, `core/careerPaths.ts` |
| Demo Mode | 5 steps (R8) | **REPLACE steps 03 and 04** | Section 5.2 | `main.tsx` |
| Voice assistant (optional) | not in prototype | **DEFER, unchanged** | No change; not part of V1 | none |
| FastAPI + PostgreSQL/pgvector + LLM gateway (Ollama) | design only | **KEEP stack, not required by the V1 demo** | V2 persistence, embedding classifier, optional LLM narration (4.6) | none in V1 |
| **NEW** Topic Intake (Stage 1) | none | **NEW** | `ConceptNode` taxonomy, `SlideTopicUnit` catalog, keyword-weighted classifier | `core/taxonomy.ts`, `catalog.ts`, `classify.ts`, `ui/TopicsPage.tsx` |
| **NEW** Lab Engine + Lab Chat Shell (Stage 2) | none | **NEW** | 6 kernels behind one `LabKernel` interface | `labs/*`, `ui/*` |
| **NEW** Market-Gap Task Engine (Stage 3) | none | **NEW** | `MarketGapTask` data + deterministic grader | `tasks/*`, `labs/*/task.ts` |
| **NEW** Skill ledger + Interest profile + career path data | none | **NEW** | Evidence-gated levels; interest as data; the four repo paths as typed data with skill targets | `core/skills.ts`, `core/profile.ts`, `core/careerPaths.ts` |
| **NEW** Local telemetry export | none | **NEW** | JSON export of interaction events for the GP2 evaluation | `core/telemetry.ts` |

Slide OCR was listed with Lecture intelligence in R12. Slides here are never OCR'd, because V1 stores no slide content (3.1). Whether a V2 upload may read a PDF text layer is open `[A-8]`.

### 1.4 Separation contract: Advising versus generative AI

Rules, each with a pass/fail check (Appendix A, checks P-01 to P-04):

1. All Advising logic lives in `prototype/src/advising/` as pure functions of plain data. `advising/` imports nothing from `labs/`, `tasks/`, `ui/`, or any file that mentions an LLM client.
2. Labs, tasks and the skill ledger may **read** `courseCode` and course status; they never write to `courses`.
3. No Advising output is produced by a language model, in V1 or V2. The `Rules engine` badge (already in `DemoPage` for steps < 2) appears on every Advising result; narration produced by templates or, in V2, by a language model carries a different badge `Generated narration`.
4. Advising results have a "because" line naming the rule (prerequisite edge, credit sum), as the repo's design principle demands (R12).

Check P-01: `grep -rE "from '\.\./(labs|tasks|ui)" prototype/src/advising` returns nothing. Check P-02: `grep -rEi "llm|ollama|fetch\(" prototype/src/advising` returns nothing.

### 1.5 GP1 / GP2 impact assessment (facts, options, risks; no decision)

**Facts (R13, R14, R15).** GP1 is graded on Introduction, Related Works and Methodology. The Methodology chapter and its preliminary evaluation are built around the lecture pipeline that the new direction retires. The defense is 2027-01-09 and the report freeze was planned for 2027-01-04. Today is 2026-12-31: **4 days to the planned freeze, 9 days to the defense.** The files named `...GP1_Report_Final...` exist (R15) and were not read.

**Impact per GP1 element** (what the retirement does to work already done; "unverified" means the document was not opened):

| GP1 element | Source | Effect of the pivot | Reusable after the pivot |
|---|---|---|---|
| Problem statement ("disconnected tools; code-switched Arabic-English lectures") | `report/chapter-outline.md` | The code-switched-lecture half no longer describes the product; the "no link between plan, understanding and job market" half still does. | The plan-understanding-market framing. |
| Objectives with WER and recall@k criteria | outline: "6 objectives from Form_01" | WER/recall@k objectives refer to a retired module. Form_01/02 were filled with the old objectives (not opened). | Rule-engine test-pass objective. |
| Research question (Idea A, evidence-gated sentence correction) | `HANDOFF.md` section 2 | Becomes a completed pilot, not the project's contribution. | The experiment discipline: seeds, gold sets, abstention gate, harmful-edit accounting. |
| Chapter 2 related work on lecture summarization, ASR, code-switching | outline | Partly obsolete. | RAG in education, skills taxonomies (ESCO/O*NET), degree planning. New related work is needed: interactive simulation for teaching, predict-observe-explain, skill-gap modelling (section 5.1 lists candidate prior art, all `[VERIFY]`). |
| Chapter 3 Methodology | `report/Chapter3_...docx` (not opened) | Pipeline description, systems A/A+/B/C/E/D, WER validation are about the retired module. | CRISP-DM-in-sprints framing; FastAPI/Postgres/pgvector architecture; reproducibility conventions. |
| Preliminary results | `HANDOFF.md` (2026-12-29) | Indicative only; with the 4B/7B models the gate applied 1-4 edits. They can be reported honestly as a feasibility pilot that limited the lecture direction. They cannot be reported as a product contribution. | Everything in `lab/results/` as archived evidence. |

**Options** (the architecture in this document is independent of which one is chosen; only the report text and forms differ):

| Option | What it means | Gains | Risks (qualitative judgement, not measured) |
|---|---|---|---|
| **O-A** Defend GP1 as written; present this pivot as the GP2 design in the final chapter/slides | Report and forms untouched | No rewrite in a 4-day window; consistent with the committee-approved scope | Committee may ask why the shipped direction differs from the chapters; the "retired" modules are still the formal GP1 contribution; must state plainly that GP2 changes direction |
| **O-B** Rewrite Chapters 1-3 around the new scope before the freeze | Report, abstract, objectives and possibly forms change | One coherent story | Highest schedule risk: Chapter 3 is the hardest chapter and its owner is also running the pilot; forms already filled; needs supervisor and department agreement; a new methodology with no pilot data |
| **O-C** Hybrid: keep the lecture pilot as a documented feasibility study with its honest limits, add a clearly labelled "Project direction after the pilot" subsection (scope, architecture summary, evaluation plan) | Small additions to Ch1 scope/boundaries and Ch3 | Keeps sunk work valuable, discloses the pivot, bounded editing | Needs supervisor agreement on wording; any edit to filed forms is ask-first |

**Decision request:** pick O-A, O-B or O-C and say whether GP1 forms/reports may be edited, **by 2027-01-02** so a 2027-01-04 freeze is still possible. Until then this document edits nothing outside `docs/pivot-architecture-v2.md`.

**GP2 positioning (CLAUDE.md: Results and Conclusion belong to GP2).** Everything measurable in section 5.1 is a GP2 *Results* item; its protocol is GP1-eligible *Methodology*. No result, SUS score, accuracy or learning gain may be written into a GP1 form. The prototype's `README.md` disclaimer ("sample data only; no official registration or graduation-eligibility checks") stays true and is repeated in the demo footer (existing `demo-footer-note`).

---

## 2. Three-Stage Active Learning Pipeline

### 2.1 End-to-end trace (one student, one topic)

Persona: «رُبى أحمد» (existing demo student, primary interest `data-engineering`, existing default career path "Data Engineer" `[REPO main.tsx L146]`). JSON for every artifact is in 4.4.

| Hop | Artifact | Concrete content |
|---|---|---|
| 1 | `StudiedInput` | `{mode:'text', courseCode:'DE-310', slideRange:{from:9,to:14}, text:'replication failover shards'}`; the user's own bare example `"Machine Learning, Slides 1-15"` is classified in 2.3 (worked example B) |
| 2 | `ClassificationResult` | candidates `dist.replication`, `dist.failover`, `dist.sharding`, `dist.consistency`; decision `accepted`; `unitIds:['DE-310#s09-14']` |
| 3 | `SlideTopicUnit` | catalog entry `DE-310#s09-14`, `labPlan:[{configId:'dist-failover/basic', presetId:'three-node-quorum'}]` |
| 4 | Interest framing | `data-engineering` selects scenario text «طلبات الدفع تمر عبر 3 عقد» and the preset `three-node-quorum` |
| 5 | `SimulationConfig` | `dist-failover/basic`, seed 42, params N=3, S=6, RF=3, CL=QUORUM, lambda=600 req/s, `failed` = [] (the lab opens with every node up; p95 8.93 ms) |
| 6 | Probe | «ماذا سيحدث لـ p95 إذا أوقفنا العقدة 1؟» student answers "increase" |
| 7 | Student action | chip «أوقف العقدة 1» posts `{param:'failed', from:[], to:[0]}` |
| 8 | Run | kernel `evaluate` -> `p95BaselineMs 8.93`, `p95PeakMs 12.50`, `availabilityMin 1`, `underReplicatedMax 6`, `rebuildPlanned 0` (reference computation G1, 2.4.2) |
| 9 | Narration | rules `dist-latency-up` and `dist-no-spare` fire; text cites run id and `DE-310#s09-14` |
| 10 | Probe grading | truth computed from runs: increase; correct; ledger +1 point on `dist.failover-design` |
| 11 | `MarketGapTask` | `task.dist.checkout-drill` ranked first (interest match + gap + same concepts) |
| 12 | Student design | N=4, S=8, RF=3, CL=QUORUM, auto-rebuild off |
| 13 | Hidden scenarios | baseline, single-failure, double-failure re-run on the same kernel: `utilBaselineMax 0.66`, `p95PeakMs 27.78`, `availabilityMin 1`, `acks 2` |
| 14 | `TaskResult` | criteria c1-c4 pass; deliverable fields validated against recomputed numbers |
| 15 | Skill ledger | `dist.failover-design` points 1 + 6 = 7 -> level 3 |
| 16 | Career | Data Engineer path shows its added skill «Distributed Systems Design» (`dist.failover-design`) as assessed level 3 of target 3; the four repo skills (SQL, ETL / ELT, Data Modeling, Cloud Basics) remain "unassessed" with the coverage text «تم قياس 1 من 5 مهارات» |

### 2.2 Topic-to-simulation-to-task mapping (six rows, target format)

Each row: Studied input / Stage 2 simulation / Stage 3 task / tradeoff rationale. Course codes in the `in-plan` column exist in `courses` (R5); `demo-only` codes (DL-350, NLP-410) do not exist in the repository and are labelled as such `[A-5]`.

1. **Studied Input:** `ML-320 | Slides 1-15 (Supervised Learning: Linear/Logistic Regression, Decision Trees)` (in-plan)
   **Stage 2:** `Live Decision-Boundary & Depth Lab` — student adjusts tree depth (1-12), noise (0-40%), min leaf size (1-50), and dataset (moons, circles, xor, blobs), watching train versus validation accuracy and the axis-aligned boundary update live, plus a depth-sweep curve with the best validation depth marked. For the linear-regression slides the same lab switches to mode `regression1d` (polynomial degree 1-9, noise 0-1.0, target line/quadratic/sine) with live train and validation MSE (2.4.7).
   **Stage 3:** `Telecom Customer Churn Challenge (Kaggle-style archetype; synthetic data)` — handle 11% class imbalance by class weight and decision threshold, minimise expected retention cost, submit a metric justification.
   **Tradeoff:** parameterized client-side CART kernel chosen over arbitrary LLM-generated JavaScript to prevent demo crashes and XSS.

2. **Studied Input:** `DE-310 | Slides 9-14 (Distributed storage: replication, sharding, failover, consistency levels)` (in-plan; slide range is demo-authored `[A-5]`)
   **Stage 2:** `Cluster Failover Lab` — student stops node 1 while nodes 2 and 3 stay up and watches failover, shard/replica rebalancing and latency (2.4.2).
   **Stage 3:** `Flash-Sale Checkout Outage Drill (fictional Nakheel Retail)` — design N, RF, consistency and shard count to survive one node loss under a latency and cost budget.
   **Tradeoff:** closed-form, deterministic latency/availability model chosen over a Docker-based real cluster because a laptop demo cannot afford container start-up, ports or failure variance.

3. **Studied Input:** `DL-350 | Slides 1-12 (Neural networks: perceptron, MLP, activations, backpropagation, overfitting)` (demo-only code)
   **Stage 2:** `Neural Network Playground` — add/remove hidden layers (0-4), neurons (1-8), activation, learning rate, L2, and edit an individual weight; watch decision boundary, per-neuron activation maps, train/validation loss and the overfitting flag.
   **Stage 3:** `Predictive-Maintenance Startup with 60 Labeled Samples (fictional Rimal Sensors)` — meet a validation target under a parameter budget and a train/validation gap cap.
   **Tradeoff:** hand-written 40-line MLP in TypeScript chosen over TensorFlow.js because adding a package is ask-first and a 1 MB+ bundle risks the offline demo.

4. **Studied Input:** `CV-402 | Slides 5-14 (Convolution, edge filters, pooling, feature maps)` (in-plan, status `next`: shown as "preview")
   **Stage 2:** `Convolution Workbench` — student edits a 3x3 kernel, stride, padding, activation, pooling, noise, and clicks any output pixel to see the nine multiplications.
   **Stage 3:** `Visual Inspection of Scratches (fictional Qasr Metalworks)` — pick filters and a threshold that flag scratched parts on 20 synthetic images at two noise levels.
   **Tradeoff:** procedural 16x16 synthetic images chosen over uploaded photos so results are reproducible and no student data leaves the browser.

5. **Studied Input:** `DL-350 | Slides 21-30 (Sequence models: RNN, vanishing gradients, gated memory)` (demo-only code)
   **Stage 2:** `Hidden-State Propagation Lab` — student types a sentence, sets the recurrent weight scale (0.2-3.0), cell type (vanilla or gated-lite) and gate z (0.05-1.0), and watches the hidden-state heatmap, the sensitivity of the final state to each earlier token, and the effect of changing one word.
   **Stage 3:** `Support-Ticket Escalation on Long Messages (fictional Wadi Telecom)` — keep an early cue influential at distance 15 without saturating or exploding.
   **Tradeoff:** a hand-constructed untrained RNN with exact Jacobians chosen over training an LSTM in the browser, because the point is to expose dynamics, and training adds unpredictable demo time.

6. **Studied Input:** `NLP-410 | Slides 3-12 (Text representation: tokenization, BPE, TF-IDF, cosine similarity, Arabic normalization)` (demo-only code)
   **Stage 2:** `Text Understanding Lab` — tokenizer panel (whitespace, character n-gram, BPE-lite with 0-60 merges) and similarity panel (binary/tf/tf-idf, normalization toggles, top-k ranking with per-term contributions).
   **Stage 3:** `Arabic-English Helpdesk Ticket Router (fictional Wadi Telecom)` — choose tokenizer and weighting to maximise macro-F1 on held-out tickets.
   **Tradeoff:** sparse TF-IDF vectors chosen over loading a transformer in the browser, labelled honestly as a stand-in for dense embeddings.

### 2.3 Stage 1: Studied-topic classification

**Goal.** Turn "what I studied today" into `ConceptNode` ids that select labs and tasks, without storing lecturer content.

**Inputs (two modes)**

- *Catalog mode* (demo-safe): choose a course, then one of its `SlideTopicUnit` chips. Method `catalog-lookup`, decision `accepted`.
- *Text mode*: type or paste free text, optionally with `courseCode` and a slide range, e.g. "ML-320 slides 1-15 supervised learning decision trees", "Machine Learning, Slides 1-15" or just "Computer Vision". Text stays in browser memory; it is not stored, logged or sent anywhere.

**Resolving range and course (runs before scoring).** (1) *Slide range*: if `slideRange` is absent, the range is parsed from the **raw** text, before normalization (normalization splits on non-alphanumerics and would destroy the hyphen), after mapping Arabic-Indic digits ٠-٩ to 0-9. The first match of `(?:slides?|شرائح|شريحة)\s*(\d{1,3})(?:\s*(?:-|–|—|to|إلى)\s*(\d{1,3}))?` is used: group 2 absent means a single slide (`slide 7` becomes 7-7); `from > to` is swapped; values above 999 are not matched. If nothing matches, `rangeSource` is `none`. The parsed range is shown in an editable field so the student can correct it. (2) *Course*: if `courseCode` is absent, a catalog code found in the text (`ML-320`) is used; otherwise the text is matched, as whole phrases after normalization, against the `CourseAlias` table below. Exactly one matching course resolves; two or more leave the course unresolved, no unit prior is applied, and the result lists the matching courses as chips. (3) The result records how each was obtained in `resolved` (4.3) so the UI can say «فهمتُ المقرر ML-320 والشرائح 1-15».

| Course | `aliasesEn` | `aliasesAr` |
|---|---|---|
| ML-320 | machine learning | تعلم الآلة |
| DE-310 | data engineering | هندسة البيانات |
| CV-402 | computer vision | الرؤية الحاسوبية, رؤية حاسوبية |
| DL-350 (demo-only) | deep learning | التعلم العميق |
| NLP-410 (demo-only) | natural language processing | معالجة اللغة الطبيعية |

The real Arabic course titles are in the `courses` array of `main.tsx`; the alias strings above are team-authored and must be checked against those titles when the catalog is written `[A-5]`. Whole-phrase matching means "ml" alone matches nothing; abbreviations are not aliases.

**Taxonomy (V1: 6 domains, 29 nodes).** `tool` = the lab kind that opens; `null` means concept-only in V1 and shows a text card plus the nearest lab, never a fake simulation.

| Domain | ConceptNode ids | Lab kind / preset |
|---|---|---|
| `dist` | `dist.replication`, `dist.sharding`, `dist.failover`, `dist.consistency`, `dist.load` | `dist-failover` / `three-node-quorum`, `rf2-rebuild`, `quorum-loss` |
| `ml` | `ml.linreg`, `ml.logreg`, `ml.decision-tree`, `ml.overfitting`, `ml.imbalance-metrics` | `tree-boundary` / `moons-depth` (`ml.decision-tree`, `ml.overfitting`), `churn-threshold` (`ml.imbalance-metrics`), `linreg-degree` (`ml.linreg`, mode `regression1d`: ordinary least squares, MSE); `ml.logreg` -> `nn-playground` / `zero-hidden-layers` (a network with no hidden layer, sigmoid output and cross-entropy loss is exactly logistic regression) |
| `dl` | `dl.perceptron-mlp`, `dl.activation`, `dl.backprop-gd`, `dl.regularization`, `dl.overfitting-nn` | `nn-playground` / `circles-2x4`, `linear-vs-tanh`, `overfit-xor` |
| `cv` | `cv.convolution`, `cv.edge-filters`, `cv.pooling`, `cv.feature-maps`, `cv.cnn-architecture` | `cnn-convolution` / `sobel-step-edge`, `blur-noise`, `pool-compare`; `cv.cnn-architecture` -> same lab, text card explains stacking |
| `seq` | `seq.rnn`, `seq.vanishing-gradient`, `seq.gated-memory` | `rnn-hidden-state` / `vanilla-s06`, `gated-z02` |
| `nlp` | `nlp.tokenization`, `nlp.bpe`, `nlp.tfidf-cosine`, `nlp.arabic-normalization`, `nlp.embeddings-concept`, `nlp.attention-concept` | `nlp-text` / `tokenize-mixed`, `cosine-rank`; `nlp.attention-concept` -> `null` (V2 lab) |

Every node has `aliasesEn` and `aliasesAr`, and every domain has `phrasesEn` / `phrasesAr` (for example `ml`: "machine learning", «تعلم الآلة»; `cv`: "computer vision"; `dist`: "distributed systems", "big data"; `dl`: "deep learning", "neural networks"; `seq`: "sequence models"; `nlp`: "natural language processing", "nlp"). Examples: `dist.failover` aliases: "failover", "fault tolerance", "high availability", "node failure", «تحمل الأعطال», «تعطل عقدة». HDFS-style words ("block replication", "NameNode") map to `dist.replication` because slides may use them, although the lab's consistency vocabulary (ONE, QUORUM, ALL) follows Cassandra-style systems.

**Normalization (applied to input and aliases).** Lowercase Latin; remove Arabic diacritics U+064B-U+0652 and U+0670; remove tatweel U+0640; map alef variants أ إ آ -> ا; map ى -> ي; keep ة unchanged; split on anything that is not a letter or digit. Normalization is idempotent (check P-09).

**V1 unit catalog (the `conceptIds` each unit carries).** `ML-320#s01-15`: `ml.linreg`, `ml.logreg`, `ml.decision-tree`, `ml.overfitting`, `ml.imbalance-metrics` (primary `ml.decision-tree`); `DE-310#s09-14`: `dist.replication`, `dist.sharding`, `dist.failover`, `dist.consistency` (primary `dist.failover`); `DL-350#s01-12`: `dl.perceptron-mlp`, `dl.activation`, `dl.backprop-gd`, `dl.regularization`, `dl.overfitting-nn`; `CV-402#s05-14`: `cv.convolution`, `cv.edge-filters`, `cv.pooling`, `cv.feature-maps`, `cv.cnn-architecture`; `DL-350#s21-30`: `seq.rnn`, `seq.vanishing-gradient`, `seq.gated-memory`; `NLP-410#s03-12`: `nlp.tokenization`, `nlp.bpe`, `nlp.tfidf-cosine`, `nlp.arabic-normalization`. `dist.load`, `nlp.embeddings-concept` and `nlp.attention-concept` belong to no unit and are reachable only by text.

**Scoring.** For each node and each alias found as a whole-word (or whole-phrase) match: contribution `(1 + 0.5*(wordCount-1)) * min(count, 3)`, plus 0.5 if the matched alias equals the node's English title. Unit prior: for each catalog unit of the resolved course whose slide range overlaps the resolved range, every concept of that unit gets `+4 * overlapFraction`, where `overlapFraction = |typed ∩ unit| / |typed|` over inclusive integer slide numbers; a concept in two units takes the larger bonus. When no range was resolved (`rangeSource: 'none'`) the prior is 0 by definition (the 0/0 case), so a bare course name or a bare domain such as "Computer Vision" can never reach `accepted` through the prior. The prior equals the `accepted` threshold on purpose: a course plus a slide range that fully lies inside exactly one catalog unit is enough on its own, which is what the brief's own input shape `ML-320 | Slides 1-15` is. A domain phrase found in the text adds 1.0 to every node of that domain (once per domain, not per occurrence). A course alias is used only to resolve the course; it adds nothing by itself. Candidates are sorted by score, ties by concept id. A domain phrase alone (no prior) gives every node 1.0, so it can never reach `accepted`.

**Decision rule** (initial constants; calibrated on the labelled set of 5.1, metric M-3, then frozen):

- `unrecognized` if no node scores at least 1.0 -> UI shows the taxonomy tree for manual choice.
- `accepted` if the top score is at least 4.0 **and** `margin` is at least 1.5, where `margin` = top score minus the best score of any node in a *different* domain (several nodes of one unit may tie; that is not ambiguity).
- otherwise `needs-confirmation`: UI shows the top 3 with the matched aliases as evidence and requires one click.

`confidence` is the share of the total score mass that lies in the top domain. The result always lists `evidence` (matched aliases and the unit prior) so the student can see why. Four cases were computed by hand from this rule (check P-12 must reproduce them in code; no implementation has been run for this document): "DE-310 slides 9-14 replication failover shards" gives `accepted` (scores 5.5, 5.5, 5.0, 4.0; margin 5.5; confidence 1.0; 4.4 shows the full instance); `ML-320 | Slides 1-15` (the brief's own shape, no topic words) gives `accepted`: course from the code, range 1-15, `overlapFraction` 1, so each of the five `ml.*` nodes scores exactly 4.0, margin 4.0; "Computer Vision" gives `needs-confirmation` (no range, so no prior; every `cv.*` node scores 1.0, margin 1.0) and offers unit `CV-402#s05-14` with its `cv.*` nodes; "Marketing mix 4Ps" gives `unrecognized`.

**Worked example B: the user's own bare input** `"Machine Learning, Slides 1-15"` (no course code). Resolution: the range regex gives 1-15; the alias "machine learning" matches only ML-320, so the course resolves to ML-320 with `courseSource: 'alias'`. Scoring (hand-computed from the rules above; check P-12 must reproduce it): unit `ML-320#s01-15` has range 1-15, `overlapFraction = 15/15 = 1`, so its five concepts get +4; the domain phrase "machine learning" adds +1.0 to all five `ml.*` nodes; no alias of a node occurs. Result: `ml.linreg`, `ml.logreg`, `ml.decision-tree`, `ml.overfitting`, `ml.imbalance-metrics` each score 5.0 (tied, ordered by id); no other domain scores, so `margin` = 5.0 and `confidence` = 1.0; the decision is `accepted` with `unitIds: ['ML-320#s01-15']`. The labs offered are `tree-boundary` (presets `moons-depth`, `churn-threshold`, `linreg-degree`) and `nn-playground` (`zero-hidden-layers`), so linear regression, logistic regression and decision trees all open a lab. The same unit without topic words (`ML-320 | Slides 1-15`) scores exactly 4.0 and is still `accepted`; it is the case closest to the threshold, so the constants must be re-checked after calibration (M-3): if calibration raises the threshold above 4.0, that input becomes `needs-confirmation` with the same unit offered, never a wrong unit. With a range that only half overlaps ("Machine Learning, Slides 8-22": the typed range has 15 slides, 8 of them inside the unit, `overlapFraction` 8/15) the prior is `4 x 8/15` = 2.13, plus 1.0 for the phrase gives 3.13, and the result is `needs-confirmation`, which is the intended abstention.

**Why not an LLM or embeddings in V1.** `[D-5]` The classifier must be evaluable with a confusion matrix and run offline in a browser; a keyword-weighted scorer is both, and V2 adds an embedding classifier behind the same `ClassificationResult` contract (4.6).

**Slide content policy.** `SlideTopicUnit` stores only metadata the team authors (course code, slide-number range, titles, concept ids). It never stores slide text or images, which removes the lecturer-consent dependency that HANDOFF section 3 recorded for lecture media. The six V1 units are demo-authored; slide ranges are illustrative until a lecturer's actual deck ranges are chosen `[A-5]`.

### 2.4 Stage 2: Interactive Simulation Lab

#### 2.4.1 The Lab Chat Shell ("ChatGPT-style", exact meaning in V1)

"ChatGPT-style" is implemented as a **conversation thread whose messages embed live controls**, not as free-form generative chat. `[D-2]` Rationale: HANDOFF R14 shows the local 4B model drifting out of the prompt's language policy, so a live demo cannot depend on it; the interface style is kept and the unpredictability is removed. Whether the committee expects free-text LLM conversation is open `[A-9]`.

Message types (full TypeScript in 4.3): `lab-card` (the interactive widget), `action` (auto-posted when a control changes: «غيّرتَ RF من 2 إلى 3»), `narration` (templated explanation with `runId` and `slideRef`), `probe` (predict-before-run), `suggestions` (chips), `text` (student typed), `system` (fallback replies).

Typed input is matched against a **closed intent grammar** (regexes in Arabic and English): `set-param` («اجعل RF يساوي 2», "set RF 2"), `inject-failure` («أوقف العقدة 1», "stop node 1", "kill node2"), `reset`, `explain-metric` («ما هو p95؟»), `next-stage`. No match -> a `system` message «لم أفهم الطلب. جرّب أحد الاقتراحات» plus chips. The shell never invents an answer.

Layout (RTL page; chart interiors are always left-to-right, 4.5 rule S-8):

```
+--------------------------------------------------------------------------+
| DE-310#s09-14  ·  Cluster Failover Lab           [Reset] [Stage 3 ->]     |
+---------------------------+----------------------------------------------+
| thread (scroll)           |  lab-card (sticky)                            |
|  student: action          |   controls (start side)  | outputs (end side) |
|  murshidi: probe          |   [sliders][chips]       | cards, strip,      |
|  murshidi: narration      |                          | timeline, log      |
|  murshidi: suggestions    |                          |                    |
+---------------------------+----------------------------------------------+
| composer: free text (closed grammar)   [send]                             |
+--------------------------------------------------------------------------+
```

Narration is produced by `narrate(config.narration, metrics)`: each `NarrationRule` has `all: Condition[]`, a template with `{metric|format}` placeholders, and no code. Every narration cites the source the repository's design principle requires: `unit.id` and `runId` (R12). Threshold constants in rules are teaching heuristics set by the team, not empirical findings.

**Prediction probes (predict-observe-explain).** Before a probed change is applied the student picks `increase | decrease | unchanged`; the truth is computed by running the kernel twice (`base` params with and without the change) and comparing the named metric with a tolerance. Correctness therefore follows the model, not a stored answer key `[D-14]`.

**Common lab rules.** Seeded PRNG (`mulberry32`, 4.3) for every random draw; headless `evaluate()` used by probes, tasks and golden tests; every interactive control is a native `<input>`/`<button>` (keyboard operable); narration is in an `aria-live="polite"` region; results never rely on color alone (icons plus text).

#### 2.4.2 Big Data / Distributed Systems: Cluster Failover Lab (`dist-failover`)

Studied input `DE-310#s09-14`. A replicated, sharded store with Cassandra-style consistency vocabulary. The UI numbers nodes from 1; code uses index 0 for "node 1".

**Controls**

| Key | Label | Range / options | Default |
|---|---|---|---|
| `N` | nodes | 3-5 | 3 |
| `S` | shards | 3-12 | 6 |
| `RF` | replication factor | 1-3 (<= N) | 3 |
| `CL` | consistency level | ONE, QUORUM, ALL | QUORUM |
| `readFrac` | read share of traffic | 0.50-1.00 step 0.05 | 0.80 |
| `lambda` | total load | 100-1500 req/s step 50 | 600 |
| `failed` | nodes taken offline | subset of 1..N (checkbox per node / chip) | {} (every node up) |
| `tf` | failure time | 0-30 s | 10 |
| `trSec` | recovery time (0 = never) | 0-60 s | 0 |
| `auto` | auto re-replicate | on/off | off |
| `delay` | re-replication start delay | 0-10 s | 3 |
| `shardGB` | shard size | 1-8 GB | 2 |

The lab opens healthy: no node is failed, p95 is the baseline (8.93 ms in the default configuration) and nothing is degraded. The student's first act, chip «أوقف العقدة 1» or the typed phrase, posts `{param:'failed', from:[], to:[0]}`, which is the change the probe `dist-p1` asks about. Golden configurations G1-G5 below set `failed` explicitly, so none relies on the default.

**Model (all constants fixed):** capacity `MU = 1000` req/s per node; base service time `s0 = 5` ms; copy bandwidth `BW = 0.5` GB/s; copy load `+0.15` utilization on source and destination while a copy runs; utilization cap `0.95`.

```
placement:      replicas(s) = [ (s + i) mod N  for i in 0..RF-1 ]
required acks:  k = 1 (ONE) | floor(RF/2)+1 (QUORUM) | RF (ALL)
at time t:      D = failed set if tf <= t and (trSec = 0 or t < trSec), else empty
                aliveOrig(s) = replicas(s) minus D
rebuild plan (if auto and D non-empty, computed once at tf):
                U = shards with 1 <= |aliveOrig| < RF, sorted by (|aliveOrig| asc, s asc)
                target(s) = lowest-index alive node not in replicas(s); if none, shard is skipped
                j-th planned copy runs from tf+delay+j*c to tf+delay+(j+1)*c, c = shardGB / BW seconds
                a copy that has ended adds target(s) to the shard's replica set while D stays non-empty
replicaSet(s,t) = aliveOrig(s) + finished target(s);  a_s = |replicaSet(s,t)|
available(s) iff a_s >= k     (unavailable shards receive no load; clients fail fast)
node load:      for each available s, each node in replicaSet(s):
                  load += (lambda*readFrac/S) * k / a_s  +  lambda*(1-readFrac)/S
utilization:    util_n = load_n / MU  (+0.15 if node n is source/destination of a running copy)
node latency:   l_n = s0 / (1 - min(util_n, 0.95))        (so 100 ms when saturated)
shard latency:  k-th smallest l_n among replicaSet(s)
p95:            smallest latency L with at least 95% of available shards at or below L
```

Interpretation: the model is a closed-form M/M/1-style approximation, not a queue simulation. `[SIMPLIFICATION]` list: S-1 no network partitions; S-2 a recovered node returns with intact data, no write staleness and no hinted handoff; S-3 uniform traffic per shard; S-4 one failure instant for all failed nodes; S-5 rebuilds run one at a time; S-6 extra rebuilt replicas vanish when the node recovers. The lab is not a benchmark of Cassandra, HDFS or Kafka and says so in a disclaimer banner.

**Observable outputs** (`outputs[]`): per-node cards (state UP/DOWN, utilization %, hosted shard ids); shard strip (`a_s/RF` with status OK, DEGRADED, or UNAVAILABLE for the current `CL`); metrics table (availability %, error rate %, average and p95 latency ms, under-replicated shards, single-copy shards, rebuild end time s); a 0-60 s timeline (p95 line, availability steps, markers for failure, rebuild start/end, recovery); an event log («t=10s: العقدة 1 توقفت؛ 6 shards ناقصة النسخ»). Headless metrics over the window t = 0..60 at 1 s steps: `availabilityMin`, `errorRateMax`, `p95BaselineMs` (t=0), `p95PeakMs`, `p95SteadyMs` (t=60), `utilBaselineMax`, `utilPeakMax`, `underReplicatedMax`, `singleCopyMax`, `rebuildPlanned`, `rebuildEndS` (-1 if none), `acks`.

**Narration rules** (ids): `dist-latency-up` (p95Peak > 1.2 x p95Baseline), `dist-quorum-lost` (availabilityMin < 1), `dist-no-spare` (underReplicatedMax > 0 and rebuildPlanned = 0, meaning N = RF), `dist-saturated` (utilPeakMax >= 0.95), `dist-rebuild-cost` (rebuildPlanned > 0 and p95Peak > 1.15 x p95Steady).

**Probes** (each lists in `base` every non-default value it needs, so `change.from` always equals the value actually in force; validator V-10): (1) failed {} -> {1}, metric `p95PeakMs`; (2) base failed {1}, CL QUORUM -> ALL, metric `availabilityMin`; (3) base failed {1} and RF 2, CL ONE -> QUORUM, metric `availabilityMin`.

**Reference computation** (formulas above, N=3, S=6, readFrac 0.8, lambda 600, tf 10, delay 3, shardGB 2, computed with a throwaway implementation; the team must reproduce these, tolerance 0.01; they are golden tests, not measurements):

| Id | Config | Result |
|---|---|---|
| G1 | RF 3, CL QUORUM, auto off, failed {1} | util 0.44 on all nodes before; 0.60 on nodes 2 and 3 after; p95 8.93 -> 12.50 ms; availabilityMin 1.00; underReplicatedMax 6; rebuildPlanned 0 (no spare node) |
| G2 | RF 2, CL ONE, auto on, failed {1} | util 0.24 -> 0.32; singleCopyMax 4; rebuildPlanned 4; rebuildEndS 29; p95Peak 11.11 ms at t=25; p95Steady 7.81 ms (util 0.36); availabilityMin 1.00 |
| G3 | RF 2, CL QUORUM (acks 2), auto on, failed {1} | availability 0.333 for t=10-16, 0.500 at t=17, 0.667 at t=21, 0.833 at t=25, 1.000 at t=29; availabilityMin 0.333; errorRateMax 0.667 |
| G4 | RF 3, failed {1,2}: QUORUM / ONE | QUORUM: availabilityMin 0, errorRateMax 1. ONE: availabilityMin 1, node 3 util 0.60, p95Peak 12.50 ms |
| G5 | lambda 1200, RF 3, CL QUORUM, failed {1}: (N 4, S 8) / (N 3, S 6) | (4, 8): utilBaselineMax 0.66, p95Peak 27.78 ms, availabilityMin 1. (3, 6): utilBaselineMax 0.88, p95Peak 100.00 ms (saturated), availabilityMin 1 |

Teaching points the numbers expose: QUORUM with RF 2 equals ALL (G3); N = RF leaves nothing to rebuild onto (G1); rebuilding costs latency while it runs (G2 peak above steady); consistency choice moves availability (G4).

**Invariants (property tests):** availability is in [0,1]; with no failures `rebuildPlanned = 0`; raising `lambda` never lowers any utilization; for fixed other params, moving CL from ONE to QUORUM to ALL never raises availability; with CL = ONE and `auto` off, every surviving node's utilization after the failure is at least its utilization before (reads per replica rise as `a_s` falls, writes per replica are unchanged).

**Failure modes handled:** `failed` containing nodes >= N is clamped; `RF > N` is clamped to N and the UI says so; all nodes down gives availability 0 and no p95 (`null` renders as «غير متاح»).

#### 2.4.3 Deep Learning: Neural Network Playground (`nn-playground`)

Studied input `DL-350#s01-12`. Binary classification on 2-D points. Data: 200 training and 200 validation points, drawn independently with the dataset's generator and the same label noise (each label flipped with probability `noise`); datasets `circles`, `xor`, `spiral` (two turns), `blobs`.

**Controls**

| Control | Range / options | Default |
|---|---|---|
| dataset | circles, xor, spiral, blobs | circles |
| label noise | 0-40% step 5 | 10% |
| hidden layers | 0-4 (buttons «+ طبقة» / «- طبقة») | 2 |
| neurons per layer | 1-8 each | [4, 4] |
| activation | tanh, relu, linear | tanh |
| learning rate | 0.003, 0.01, 0.03, 0.1, 0.3, 1 | 0.1 |
| L2 coefficient | 0, 0.001, 0.01, 0.1 | 0 |
| speed | 1-20 epochs per frame | 5 |
| Play / Pause / Step (1 epoch) / Reset | | paused |
| weight inspector | click a connection, slider -3 to 3 step 0.1 (training pauses); recorded as the param `weightEdits` (below), at most 8 edits | `[]` |
| seed | 1-99 | 42 |

**Model.** Full-batch gradient descent on binary cross-entropy with a sigmoid output; Xavier-uniform initialisation from the seeded PRNG; L2 added as `0.5 * L2 * sum(W^2)`; hand-written forward and backward passes; at most 4 layers x 8 neurons = 32 hidden units, which is 249 parameters in the largest network (24 + 3 x 72 + 9).

**How a weight edit is represented (so it is a parameter like any other).** The param `weightEdits: number[]` is a flat list of 5-tuples `[epoch, layer, from, to, value]` (layer 0 = input-to-first-hidden, `from`/`to` are unit indices, bias edits are not offered), at most 8 tuples (40 numbers). `ParamSpec` has a control `weight-edit` with `maxItems: 40` and `min -3`, `max 3` for the `value` slots, so `validateParams` (S-2) accepts the key, clamps the values and rejects out-of-range indices (checked against the current layer sizes). The kernel applies a tuple when its `epoch` is reached: tuples with epoch 0 modify the initial weights, later ones modify the live weights mid-training. Because the edit is just a param, it is recorded as an `action` message (`change: {param: 'weightEdits', from: [...], to: [...]}`), written to `LabEvent.payload`, and replayed identically by the headless `evaluate(params, seed)` used by probes and tasks. The weight inspector UI appends a tuple with `epoch` = the current epoch; the shown `delta loss` is the difference between two `evaluate` runs with and without the new tuple. Instance in 4.4.

**Observable outputs.** Decision-boundary heatmap on a 50x50 grid with both point sets; per-neuron 16x16 activation maps (the "activations" requirement); train and validation loss curves and accuracy curves; epoch counter; parameter count; gap `trainAcc - valAcc`; flags: *overfitting onset* (validation loss has risen for 5 consecutive checks after its minimum while training loss fell), *dead neuron* (relu neuron with zero output on all grid points), *divergence* (loss is NaN or above 1000), *vanishing gradient* (mean |grad| of the first layer under 1% of the last layer's). Weight edit: immediate boundary redraw and the loss change `delta loss` shown beside the slider.

**Narration rules:** `nn-overfit` (gap > 0.15 and epoch >= 100), `nn-linear-limit` (activation linear and layers >= 1: "a stack of linear layers is still one linear boundary"), `nn-diverged`, `nn-dead-neuron`, `nn-underfit` (train accuracy < 0.7 after 300 epochs).

**Probes:** (1) activation tanh -> linear on `circles`, metric `valAcc` after 300 epochs; (2) L2 0 -> 0.1 on `xor`, metric `gap`; (3) learning rate 0.1 -> 1, metric `trainLoss` (may diverge: truth computed from the run); (4) weight edit on `circles`: `weightEdits` `[]` -> `[0,0,0,0,0]` (set the first first-layer connection to 0 at epoch 0), metric `valAcc` after 300 epochs, tolerance 0.02 (the truth, including "unchanged", is computed from the two runs).

**Invariants:** (I-1) gradient check: analytic versus central-difference gradient on a 2-2-1 net, relative error < 1e-5; (I-2) with `lr = 0` the loss is constant; (I-3) same seed and params give identical loss after 50 epochs on the same machine; (I-4) with all-linear activations the pre-sigmoid output is affine, so along any sampled segment it changes sign at most once. Cross-browser bit-exactness of `Math.tanh`/`Math.exp` is not guaranteed, so cross-machine checks use relative tolerance 1e-6 `[SIMPLIFICATION]`.

**Compute budget:** each frame advances epochs in a loop that stops at 8 ms (`performance.now()`); if measurement M-4 shows the frame budget is missed on the demo laptop, move `step` into a module Web Worker (native in Vite, no package).

#### 2.4.4 Computer Vision: Convolution Workbench (`cnn-convolution`)

Studied input `CV-402#s05-14`. Images are 16x16 grayscale in [0,1]: `step-edge` (columns 0-7 = 0, 8-15 = 1), `scratch-line` (diagonal 1-px line over texture), `checker`, `glyph-7` (hand-authored bitmap). Seeded Gaussian noise with standard deviation `sigma` is added before filtering.

**Controls:** 3x3 kernel, nine numeric cells (-4 to 4 step 0.25); preset (Identity, Box blur, Gaussian blur, Sobel-X, Sobel-Y, Laplacian, Sharpen, Emboss); filters 1-4 (a tab per filter); stride 1 or 2; padding valid or same (zero); activation none or ReLU; pooling none, max 2x2, avg 2x2; noise `sigma` 0-0.5 step 0.05; image choice; click on an output pixel selects it.

**Model.** Cross-correlation (the kernel is not flipped, as in deep-learning libraries; the UI says so). Output size `floor((n + 2p - k)/s) + 1`, pooling size `floor(m/2)`.

**Observable outputs.** Input grid; kernel heat strip; feature map per filter on a diverging scale symmetric around 0; post-ReLU map; post-pool map; the size at each stage written as «16x16 -> 14x14 -> 7x7»; for the selected output pixel an arithmetic panel with the nine products and their sum; statistics `min`, `max`, `meanAbs`; `kernelSum`.

**Narration rules:** `cnn-zero-sum` (|kernelSum| < 0.01: no response on flat regions), `cnn-blur-keeps-brightness` (all cells >= 0 and sum = 1), `cnn-noise-amplified` (high-pass kernel and sigma >= 0.2), `cnn-border-artifact` (padding same and an edge response of opposite sign at the border), `cnn-stride-halves` (stride 2).

**Probes:** (1) Identity -> Sobel-X on `step-edge`, metric `meanAbs`; (2) Sobel-X sigma 0 -> 0.3 on `step-edge`, metric `meanAbs`; (3) pooling none -> max2, metric output size.

**Reference computation (golden):** `step-edge`, Sobel-X `[[-1,0,1],[-2,0,2],[-1,0,1]]`, stride 1: valid padding gives 14x14 with row values 0 except columns 7 and 8 (1-based) equal to 4; same padding gives 16x16 and, on row 1, value 3 at columns 8 and 9 and -3 at column 16 (zero-padding border artifact); stride 2 valid gives 7x7; Sobel-Y on `step-edge` gives all zeros; box blur row 1 (valid) is 0 x6, 0.333, 0.667, then 1 x6; ReLU then max 2x2 on the valid Sobel-X map gives 7x7 whose first row is `0,0,0,4,0,0,0`.

**Invariants:** output size equals the formula for every (n, k, s, p) in a grid; Identity kernel with same padding returns the input; ReLU output is >= 0; every max-pool output equals the maximum of its 2x2 window.

#### 2.4.5 Sequence Models: Hidden-State Propagation Lab (`rnn-hidden-state`)

Studied input `DL-350#s21-30`. The lab is an **untrained, hand-constructed RNN** that exposes dynamics; it is not a language model and says so.

**Controls:** sentence (1-24 whitespace tokens, Arabic or English; presets «الطلاب في المختبر…», "the refund was not approved …"); cell `vanilla-tanh` or `gated-lite`; recurrent scale `s` 0.2-3.0 step 0.1; gate `z` 0.05-1.0 step 0.05 (used by `gated-lite`; `z = 1` equals vanilla); probe token (click a token); replacement word (type another token).

**Model (H = 8).** Token embedding `x_t`: 8 draws of N(0,1) x 0.8 from `mulberry32(fnv1a(token))`. `W_xh`: 8x8 from `mulberry32(11)`, row-major N(0,1) x 0.5. `W_hh = s * Q`, where `Q` is the Gram-Schmidt orthogonalisation (rows in order) of an 8x8 N(0,1) matrix from `mulberry32(7)`, so every singular value of `W_hh` equals `s`. `a_t = W_xh x_t + W_hh h_{t-1}`, `c_t = tanh(a_t)`, `h_t = (1-z) h_{t-1} + z c_t`, `h_0 = 0`. Jacobian `J_t = (1-z) I + z diag(1 - c_t^2) W_hh`. Sensitivity of the final state to the state at distance `d` is `sens(d) = ||J_T ... J_{T-d+1}||_F` for `d = 1..T-1`. **Ratio:** `ratio(d) = sens(d) / sens(1)`, the share of the one-step sensitivity that survives `d` steps, so `ratio(1) = 1` by definition. `maxRatio = max over d of ratio(d)` (always >= 1). Metric names exported by the kernel: `sens1`, `sens10`, `sens19`, `ratio10`, `ratio15`, `maxRatio`, `satFrac`, `dState`. `ratio(d)` is only defined for `d <= T-1`; a sentence shorter than 16 tokens reports `ratio15 = null` and the tasks use 24-token tickets.

**Observable outputs.** Hidden-state heatmap (tokens x 8 units); `||h_t||` per token; bar chart of sensitivity versus distance on a log scale; for the probe token, `||h_T - h_T'||_2` after replacing it (the cause-and-effect view); labels `vanishing` (`ratio(d)` at d = min(10, T-1) below 0.05) and `exploding` (`maxRatio` above 2); `satFrac` (share of |h| > 0.95).

**Why the range 0.2-3.0 is guaranteed informative:** with orthogonal `W_hh` of scale `s < 1`, `||product||_2 <= s^d` (so decay is provable, up to the factor sqrt(8) between Frobenius and spectral norms); for `s > 1` growth is possible and is bounded in the state only by tanh saturation, so the lab shows a saturated state with a still-growing sensitivity.

**Narration rules:** `rnn-vanishing` (`ratio10` < 0.05), `rnn-exploding` (`maxRatio` > 2), `rnn-gate-retains` (z < 0.5 and `ratio10` > 0.1), `rnn-saturated` (satFrac > 0.3).

**Probes:** (1) `s` 1.0 -> 0.6, metric sensitivity at d=10; (2) cell vanilla -> gated-lite with z=0.2, metric sensitivity at d=10; (3) replace the first token, metric `||h_T - h_T'||`.

**Reference computation (golden)** under exactly the definitions above (re-computed independently with a throwaway implementation for this revision; the team must reproduce them), 20 tokens `w0..w6` repeating (`'w' + (i mod 7)`), tolerance 1% relative: vanilla `s=0.6, z=1`: sensitivity d=1: 1.34, d=10: 1.69e-4, d=19: 1.74e-8; gated `s=1.0, z=0.2`: d=1: 2.40, d=10: 0.738, d=19: 0.275 (so `ratio10` = 0.307). For the 24-token ticket in 2.5 (token 1 is `refund`; token i+1 is `w` followed by `i mod 7`, for i = 1..23): `s=1,z=1`: `ratio15` 0.0009 (below 0.005), `maxRatio` 1.00, satFrac 0.208; `s=1,z=0.2`: `ratio15` 0.176, `maxRatio` 1.00, satFrac 0.000; `s=2,z=1`: `ratio15` 0.479, `maxRatio` 1.94, satFrac 0.380. These are the numbers the task `task.rnn.escalation` (2.5.3) is calibrated on.

**Invariants:** `z = 1` reproduces vanilla exactly; for `z = 1` and `s < 1`, sensitivity at distance d is at most `sqrt(8) * s^d` (every factor of the product has spectral norm at most `s`); embedding is deterministic per token string; Gram-Schmidt rows have unit norm and are mutually orthogonal within 1e-9.

#### 2.4.6 NLP: Text Understanding Lab (`nlp-text`)

Studied input `NLP-410#s03-12`. Corpus: 40 sentences written by the team (20 Arabic, 10 English, 10 code-switched with Latin technical terms) about a university IT helpdesk; no third-party text.

**Panel A, Tokenizer.** Controls: text (up to 200 characters); method `whitespace`, `char-ngram` (n 2-5, default 3), `bpe-lite` (merges 0-60 step 5, default 20); normalization toggles: diacritics, alef variants, ya/alef-maqsura, lowercase. BPE-lite is standard byte-pair merging on corpus words (end-of-word marker, pair frequencies weighted by word frequency, ties broken by lexicographically smallest pair), applying merges in learned order to new words `[VERIFY: cite the original BPE-for-NMT paper after opening it]`. Outputs: token chips; token count; **fertility** (tokens per word); vocabulary size; **OOV rate** (share of held-out corpus words not covered by the training vocabulary; 0 by construction for char-ngram and BPE with enough merges).

**Panel B, Similarity.** Controls: query; weighting `binary`, `tf`, `tf-idf`; tokenizer from panel A; stopword toggle (30 built-in AR/EN words); top-k 1-10 (default 5). Outputs: ranked sentences with cosine score (3 decimals); for the top hit, the five terms contributing most to the dot product and their products; number of non-zero dimensions in the query vector; `unmatchedQueryTermsPct`. Sparse TF-IDF is labelled a stand-in for dense embeddings (V2 uses a real embedding model, 4.6). Attention weights are a V2 panel `[D-16]`.

**Narration rules:** `nlp-normalization-gain` (top-1 changes when normalization toggles on), `nlp-whitespace-oov` (whitespace and OOV > 20%), `nlp-bpe-merges-plateau` (fertility change below 2% over the last 10 merges), `nlp-prefix-miss` (a query word with an Arabic prefix «ال / و / ب / ل» fails to match its stem under whitespace tokenization).

**Probes:** (1) normalization off -> on, metric top-1 score; (2) tokenizer whitespace -> char-ngram 3, metric `unmatchedQueryTermsPct`; (3) merges 0 -> 40, metric fertility (decrease).

**Invariants:** merges = 0 gives characters plus the end marker; token count is non-increasing as merges grow; cosine is symmetric, in [0,1], and 1 for a vector with itself; normalization is idempotent; ranking ties are broken by sentence id so results are deterministic.

#### 2.4.7 Machine Learning: Decision-Boundary & Depth Lab (`tree-boundary`)

Studied input `ML-320#s01-15`. This is the user's own target-format example and shares the 2-D dataset generator and boundary renderer with the neural network lab, so it is the cheapest kernel after the shared code exists.

**Controls:** mode `plane2d` (default), `tabular` or `regression1d`. `plane2d`: dataset (moons, circles, xor, blobs; default moons); noise 0-40% step 5 (default 20%); max depth 1-12 (default 4); min leaf size 1-50 (default 1). `tabular` adds class weight 1-20, decision threshold 0.05-0.95 step 0.05, and the cost inputs of the churn task. `regression1d` (linear regression and polynomial fit, for `ml.linreg`): target function `linear` (`y = 2x + 1`), `quadratic` (`y = 1.5x^2 - 0.5`) or `sine` (`y = sin(pi x)`; default linear); noise sigma 0-1.0 step 0.1 (default 0.3); polynomial degree 1-9 (default 1); training size 20-100 step 10 (default 40).

**Model.** Greedy CART (2 features in `plane2d`; the five churn features in `tabular`), Gini impurity (class-weighted in `tabular`), thresholds at midpoints, strict improvement required, feature 0 tried before feature 1, ties keep the first candidate, leaf prediction majority with ties to class 1 (so results are reproducible). `moons`: class 0 `(cos a, sin a)`, class 1 `(1 - cos a, 0.5 - sin a)`, `a = pi * u`, jitter N(0, 0.12^2) per coordinate from Box-Muller with two fresh uniforms per normal (draw order per sample: `a`, x-jitter, y-jitter, label flip). Training set n=300 with seed 42, validation set n=300 with seed 43.

**Model, `regression1d`.** `x = -1 + 2u` on [-1, 1]; `y = f(x) + sigma * gauss`; draw order per sample: `u`, then one `gauss`; training set of the chosen size with seed 42, validation set of 200 with seed 43 (the same noise draws are made when sigma = 0, so the x values do not depend on sigma). Fit: ordinary least squares on the monomials `1, x, ..., x^degree`, normal equations solved by Gauss-Jordan elimination with partial pivoting `[SIMPLIFICATION: degree <= 9 on [-1, 1] is well conditioned enough; a QR solver is the upgrade if a coefficient check fails]`. Metrics: `trainMse`, `valMse`, `valR2 = 1 - valMse / Var(y_val)` (can be negative), `bestDegree` (degree 1-9 with the lowest `valMse` at the current target and noise), `coef`. Outputs: scatter of training points, the fitted curve and the true function (dashed), a coefficient table, train and validation MSE, `valR2`, and a degree-sweep chart (train and validation MSE for degrees 1-9, best validation degree marked). Narration: `lin-underfit` (degree 1 and `valR2` < 0.5: "a line cannot follow a curved target"), `lin-overfit` (degree above `bestDegree` and `valMse` > 1.05 x the best `valMse`), `lin-noise-floor` (`valMse` is about sigma^2 at the best degree; the text says "about"). Probes: (1) linear, sigma 0.3, degree 1 -> 9, metric `valMse` (increase); (2) sine, sigma 0.3, degree 1 -> 3, metric `valMse` (decrease); (3) linear, degree 1, sigma 0.3 -> 0.9, metric `valMse` (increase). All probes carry skill `ml.model-evaluation`.

**Observable outputs (`plane2d` and `tabular`).** Rectangular regions of the tree over the plane with both point sets; train and validation accuracy; number of leaves; split list; depth-sweep chart (train and validation accuracy for depths 1-12 at the current noise, best validation depth marked); in tabular mode: confusion matrix, precision, recall, F1 and expected cost.

**Reference computation (golden), `plane2d`**, moons, tolerance 0.02: noise 0.20: depth 1: train 0.73 / val 0.65; depth 3: 0.77 / 0.71 (best validation depth 3); depth 12: 1.00 / 0.61. Noise 0: depth 1: 0.85 / 0.82; depth 5 and above: 1.00 / 1.00. Noise 0.40: depth 3: 0.66 / 0.55; depth 12: 0.94 / 0.53.

**Narration rules:** `tree-overfit` (depth above the best validation depth and gap > 0.1), `tree-noise-floor` (validation accuracy cannot exceed about `1 - noise`; the text says "about" and never states it as a guarantee), `tree-accuracy-paradox` (tabular mode: accuracy of predicting no churn exceeds model accuracy).

**Probes:** (1) depth 3 -> 12 at noise 20%, metric `valAcc`; (2) noise 0 -> 40%, metric `trainAcc`; (3) tabular: threshold 0.5 -> 0.15, metric recall.

**Reference computation (golden), `regression1d`**, training n = 40 (seed 42), validation n = 200 (seed 43), tolerance 0.005 absolute (computed with a throwaway implementation of the formulas above): `linear`, sigma 0.3: degree 1 gives intercept 1.017, slope 2.051, train MSE 0.080, val MSE 0.092, `valR2` 0.939; degree 9: 0.064 / 0.123; best validation degree 1. `sine`, sigma 0.3: degree 1: 0.208 / 0.346, `valR2` 0.421; degree 3: 0.067 / 0.114 (best validation degree 3); degree 9: 0.064 / 0.123. `quadratic`, sigma 0.3, degree 1: `valR2` -0.029. `linear`, sigma 0: every degree gives both MSE below 1e-9.

**Invariants:** training accuracy is non-decreasing in depth (a split cannot reduce the majority count of a leaf); depth 1 has at most 2 leaves; leaves <= `2^depth`; in `regression1d`, `trainMse` is non-increasing in degree (nested models, tolerance 1e-9) and, with `linear` and sigma 0, degree 1 recovers slope 2 and intercept 1 within 1e-6.

### 2.5 Stage 3: Real-World Market-Gap & Company Tasks Engine

#### 2.5.1 What a task is

A `MarketGapTask` is **data**: a company-style brief, a pointer to a lab config with some parameters locked, hidden evaluation scenarios, pass/fail criteria over kernel metrics, and a justification form. The student works in the same shell and the same kernel as Stage 2; pressing «سلّم» re-runs the kernel under each hidden scenario and grades deterministically. So Stage 3 costs data and one `TaskRunner` component, not six new simulators.

All companies are **fictional archetypes**; no real firm, partnership, job posting or benchmark is claimed `[D-6]`.

#### 2.5.2 Kaggle and Hugging Face handling (no invented APIs)

- V1 makes **no network call**. Datasets are seeded generators in the repository (`generatorId` + `seed`). A task may say it is *modelled on a class of public challenge*; it never ships Kaggle or Hugging Face data, never claims leaderboard comparability, and prints «بيانات اصطناعية — النتائج غير قابلة للمقارنة مع أي لوحة ترتيب».
- **Two levels of platform reference, so V1 does carry both ecosystems without inventing anything.** (a) `platformStyle` (ships in V1): a *generic archetype label* with no dataset title, no URL, no data and no leaderboard claim. It says which public workflow the task rehearses: Kaggle-style = a tabular or image prediction challenge scored on a held-out split with a fixed metric; Hugging Face-style = choosing a tokenizer and evaluating on a held-out split the way a model/dataset hub's workflow does (pending O-1). The Tasks page shows a badge «على نمط تحديات Kaggle» or «على نمط سير عمل Hugging Face» plus one sentence, `workflowTransferAr`, naming what carries over to the real platform (for example «المقياس والعتبة نفسهما اللذان يطلبهما أي تحدٍّ تصنيفي على Kaggle»). This asserts a workflow similarity, not a partnership, data source or comparable score. (b) `inspiredBy?: { platform; title; url?; verifiedByTeam }` (a specific public competition or dataset or model card) is filled only after a team member opens the page and records its title and licence; until then it is omitted and the UI shows nothing for it. Step S16 assigns this verification to named owners (section 6).
- V2 option, not designed in detail: offline import of a small CSV the team has downloaded and whose licence permits redistribution in an academic demo; or a model/dataset card reader for Hugging Face pages. Neither is in V1.
- Which platform name is correct is open `[O-1]`: the draft said "Higgs Field". Hugging Face is a model and dataset hub, consistent with the brief's phrase "benchmark ecosystems"; Higgsfield AI appears to be a generative-media product `[VERIFY]` and would not fit that phrase. Impact on the architecture: one string value in one union (`platform`); nothing else changes.

#### 2.5.3 The six V1 tasks

All thresholds below were checked by the calibration rule: a reference solution must pass every required criterion and the lab's default configuration must fail at least one. T-DIST, T-TREE and T-RNN were checked with the throwaway reference implementation used for the goldens in 2.4. T-NN, T-CNN and T-NLP carry *provisional* thresholds that the team must calibrate with this same rule before the task ships (Appendix A, P-17).

| Task id | Company (fictional) | Student controls | Criteria (scenario: metric op threshold) | Reference solution / default |
|---|---|---|---|---|
| `task.dist.checkout-drill` | Nakheel Retail, e-commerce, flash sale lambda=1200, readFrac 0.8 | N (3-5), S, RF, CL, auto | c1 baseline: `utilBaselineMax <= 0.70`; c2 single-failure {1}: `availabilityMin >= 1`; c3 single-failure: `p95PeakMs <= 30`; c4 single-failure: `acks >= 2` | **verified.** N=4,S=8,RF=3,QUORUM,auto off: 0.66 / 1 / 27.78 / 2 pass. Default N=3,S=6: 0.88 and 100.00 fail c1, c3. N=4,RF=2,ONE fails c4; N=4,RF=2,QUORUM fails c2 (availability 0.50) |
| `task.tree.churn` | Wadi Telecom retention team | depth 1-12, min leaf 1-50, class weight 1-20, threshold 0.05-0.95 | validation, cost FN=100, FP=10 (assumed business ratio `[A-6]`): c1 `recall >= 0.55`; c2 `precision >= 0.25`; c3 `costRatio <= 0.55` where `costRatio = cost / (positives x 100)` | **verified** on the churn generator below: depth 4, weight 5, threshold 0.5, min leaf 20 gives recall 0.61, precision 0.32, costRatio 0.52. Default depth 12, weight 1, threshold 0.5, leaf 1 gives recall 0.34, precision 0.36, costRatio 0.72 and fails c1 and c3. Validation positive rate is 0.122, so "predict nobody churns" scores accuracy 0.878, above every model listed here (0.725-0.871): the accuracy paradox |
| `task.rnn.escalation` | Wadi Telecom chat support, 24-token tickets, cue `refund` first | cell, s (0.2-3.0), z | c1 `ratio15 >= 0.10`; c2 `maxRatio <= 3`; c3 `satFrac <= 0.10` (metrics defined in 2.4.5) | **verified.** `gated-lite, s=1, z=0.2`: `ratio15` 0.176 / `maxRatio` 1.00 / `satFrac` 0.000 pass. Default vanilla `s=1`: `ratio15` 0.001, satFrac 0.208 fails c1, c3. Vanilla `s=2`: satFrac 0.380 fails c3 |
| `task.nn.sensor-budget` | Rimal Sensors, 60 training samples | layers, neurons, activation, lr, L2, epochs <= 300 | c1 `valAcc >= 0.85`; c2 `gap <= 0.10`; c3 `paramCount <= 60` | provisional; calibrate (P-17) |
| `task.cnn.scratch-detect` | Qasr Metalworks | 1-2 filters (3x3), ReLU, threshold tau | F1 over 20 synthetic 16x16 images (10 scratched with a 1-px line in H/V/diagonal orientation, 10 clean): c1 sigma 0.05: `F1 >= 0.85`; c2 sigma 0.15: `F1 >= 0.70` | provisional; calibrate (P-17) |
| `task.nlp.ticket-router` | Wadi Telecom Arabic-English helpdesk | tokenizer, merges/n, normalization toggles, weighting | 60 training and 40 held-out synthetic tickets, 4 classes: c1 `macroF1 >= 0.80`; c2 `oovRate <= 0.10` | provisional; calibrate (P-17) |

**`platformStyle` per task** (V1 content; archetype wording only, `[A-14]` the team re-reads each sentence before the demo): `task.tree.churn`: Kaggle, "tabular binary classification with class imbalance, scored on a held-out split"; `task.nn.sensor-budget`: Kaggle, "small-data classification under a model-size limit"; `task.cnn.scratch-detect`: Kaggle, "image classification at two noise levels"; `task.nlp.ticket-router`: Hugging Face, "choose a tokenizer, evaluate on a held-out split" (value `huggingface` is the only thing O-1 can change); `task.dist.checkout-drill` and `task.rnn.escalation` carry none, because neither maps to a public prediction-challenge or model-hub workflow.

**Churn data generator** (`generatorId: churn-synth`, train seed 101, validation seed 102, n=3000 each, `mulberry32`; `u` is one uniform draw, `N` one `gauss` draw; draw order per customer: tenure, charge, calls, contract, usage, label noise, label): tenure `floor(73*u)` months; monthly charge `clip(70 + 22*N, 20, 120)`; support calls `min(8, floor(-1.4*ln(1-u)))`; contract: month-to-month if `u<0.55`, one-year if `u<0.80`, else two-year; usage `clip(50 + 20*N, 0, 100)` (not used in the label: a distractor); `z = -2.6 + 1.8*[month-to-month] - 0.05*tenure + 0.035*(charge-70) + 0.55*calls + 0.35*N`; churn if `u < 1/(1+e^-z)`. Reference positive rate: 0.114 (training), 0.122 (validation). The tree uses the five features in that order; the split criterion is the class-weighted Gini; a leaf's probability is its class-weighted share of positives; `min leaf` means both children keep at least that many samples.

**Scenarios and metric names** come from the kernel's metric registry (2.4); a task cannot name a metric the kernel does not produce (validator V-3, 4.3).

#### 2.5.4 Grading, justification and the skill ledger

- **Grading** (`gradeTask`): for each scenario build params = lab defaults + task `lockedParams` + scenario `overrides` + validated student params; call `kernel.evaluate`; compare each criterion; `passedRequired` is true only if every `required` criterion passes. Pure function, no I/O.
- **Deliverable fields.** `choice` (answer key stored in the task), `number-from-run` (the student types a number from a named scenario metric; accepted within `tolerance` of the recomputed value, which forces them to read the experiment), `text` (minimum length plus groups of required terms, any one per group). This is a format and consistency check, **not semantic grading**; the UI says so. V2 may add rubric-based LLM feedback labelled advisory `[D-7]`.
- **Skill ledger rule** (a rubric, not a psychometric model): per `skillId`, points = 1 per distinct correct probe + 2 per distinct passed criterion mapped to the skill; `level = min(4, floor(points / 2))`; a skill with no evidence is `unassessed`, never level 0. `[D-8]`
- **The ledger's skill catalog (`SKILLS`, six conceptual skills; every probe `skillId`, task `skillEvidence.skillId` and `ConceptNode.skillIds` entry must be one of these, validator V-8):**

| `skillId` | `labelEn` | Evidence comes from |
|---|---|---|
| `dist.failover-design` | Distributed Systems Design | `dist-failover` probes, `task.dist.checkout-drill` |
| `ml.model-evaluation` | Model Evaluation | `tree-boundary` probes (all modes), `task.tree.churn` |
| `dl.training-dynamics` | Training Dynamics | `nn-playground` probes, `task.nn.sensor-budget` |
| `cv.convolution` | Convolution and Feature Maps | `cnn-convolution` probes, `task.cnn.scratch-detect` |
| `seq.long-range-memory` | Sequence Memory | `rnn-hidden-state` probes, `task.rnn.escalation` |
| `nlp.text-representation` | Text Representation | `nlp-text` probes, `task.nlp.ticket-router` |

- **Career path data (`core/careerPaths.ts`, type `CareerPathDef`, 4.3).** It restates the four paths of `main.tsx` L87-91 as data. `skillIds` links a displayed skill to the ledger; an empty list means a tool skill that no V1 lab exercises, which therefore stays `unassessed`. `target` is 3 for core and 2 for supporting skills (team-assigned `[A-13]`). Rows marked *pivot* are added by this design; all other rows are the repository's own skills.

| Path (`id`) | Skill `labelEn` | `skillIds` | `target` | Origin |
|---|---|---|---|---|
| Data Engineer | SQL | none | 3 | repo |
| Data Engineer | ETL / ELT | none | 3 | repo |
| Data Engineer | Data Modeling | none | 2 | repo |
| Data Engineer | Cloud Basics | none | 2 | repo |
| Data Engineer | Distributed Systems Design | `dist.failover-design` | 3 | pivot |
| Data Scientist | Python | none | 3 | repo |
| Data Scientist | Statistics | none | 3 | repo |
| Data Scientist | ML | `ml.model-evaluation`, `dl.training-dynamics` | 3 | repo |
| Data Scientist | Storytelling | none | 2 | repo |
| MLOps | Docker, CI/CD, Monitoring, Kubernetes | none | 3, 3, 2, 2 | repo |
| Computer Vision | OpenCV | none | 2 | repo |
| Computer Vision | CNNs | `cv.convolution` | 3 | repo |
| Computer Vision | PyTorch | none | 2 | repo |
| Computer Vision | Image Data | none | 3 | repo |

- **Reading the ledger on a path.** A path skill's level is the maximum level among its `skillIds`; it is `unassessed` if `skillIds` is empty or none of them has evidence. Gap for an assessed skill = `max(0, target - level)`. Path readiness = `sum(min(level, target)) / sum(target)` with both sums over the **assessed** path skills only, and it is always displayed together with «تم قياس n من m مهارات» (n assessed of m path skills), so a path with one assessed skill cannot look "ready". The literal `match` values (82, 68, 54, 47) and the literal percentages on `CareerPage` (R9) are removed. Examples: Data Engineer after the checkout task shows «Distributed Systems Design: المستوى 3 من الهدف 3»; the other four skills «لم يُقَس»; coverage «تم قياس 1 من 5 مهارات»; readiness 3/3 on the assessed part. MLOps shows «تم قياس 0 من 4 مهارات» because no V1 lab exercises Docker, CI/CD, Monitoring or Kubernetes; that is a stated limitation, not a defect.
- **Skills with no repo path.** The repository has no NLP path, so `seq.long-range-memory` and `nlp.text-representation` appear on the Adaptive page under «مهارات أخرى تم قياسها» and not on any path. Adding an NLP path is open `[A-13]`.
- **Tool skills stay unassessed.** Labs measure conceptual skills; `SQL`, `Docker`, `Kubernetes`, `PyTorch`, `OpenCV` and the other tool skills in the table remain "unassessed" in V1.
- **Trend evidence.** The brief asks for tasks tailored to the student's *chosen* trend; V1 therefore treats a trend tag as a label the student selects (3.1) and keeps the evidence for it in one place, `TREND_EVIDENCE: Record<tagId, TrendEvidence>` in `core/profile.ts`. A tag is `verified` only when a team member has opened and recorded at least three dated public sources for it (title, URL, retrieval date, who read it). While unverified, the UI shows «اتجاه غير موثّق بعد» beside the tag and the task still works; once verified, the badge shows the source count and a «المصادر» list. V1 ships all ten tags unverified, and the **trend evidence pass S16** (section 6) is the planned step that attempts to verify them before the demo; a tag with fewer than three sources stays unverified. This document asserts no market statistic. Verification affects the badge only, never grading or ranking, so the unverified state cannot distort a student's result.

#### 2.5.5 Task ranking (deterministic)

Candidate set = tasks whose `conceptIds` intersect the current unit's concepts; if empty, the nearest domain's tasks with the note «أقرب مهمة لموضوعك». Score = `3*[primary interest in task.interests] + 1.5*[secondary interest in task.interests] + 2*(largest remaining gap among task skills, 0-3, divided by 3) + 1*|selected trendTagIds ∩ {task.trend.tagId}|`; ties by task id. The UI shows the reason string built from the terms that scored.

---

## 3. Personalization by Interest and Trends (V1) and Multi-Major Extensibility (V2)

### 3.1 V1: choosing an interest

Onboarding card on first launch (and in the profile menu): pick one **primary** interest and optionally one **secondary** from five chips, then up to three trend tags. The five chips and their tag lists are the team's proposal `[A-2]`.

| Interest id | Chip label | Labs foregrounded | Task archetypes | Trend tag ids (unverified `[A-7]`) |
|---|---|---|---|---|
| `ai-ml` | AI / ML | tree-boundary, nn-playground | churn, sensor-budget | `cost-sensitive-evaluation`, `overfitting-control` |
| `data-engineering` | Data Engineering | dist-failover | checkout-drill | `resilient-pipelines`, `streaming-ingestion` |
| `computer-vision` | Computer Vision | cnn-convolution | scratch-detect | `visual-inspection`, `edge-deployment-constraints` |
| `nlp` | NLP | nlp-text, rnn-hidden-state | ticket-router, escalation | `multilingual-text-routing`, `arabic-nlp-normalization` |
| `cloud-systems` | Cloud / Systems | dist-failover | checkout-drill | `high-availability-design`, `cost-vs-latency` |

What personalization changes, exactly, and nothing else: (1) the order and default preset of labs offered after Stage 1; (2) the scenario text in `interestFraming[interest]` inside each `SimulationConfig` (same model, different story); (3) task ranking (2.5.5); (4) which unassessed skills the Adaptive page suggests first. It never changes kernels, thresholds or grading, so two students are always graded by the same rules.

Storage: `localStorage['murshidi.profile.v1']` holding `StudentProfile` (4.3), with a random local id, no name and no email.

### 3.2 V1 boundary (IT only)

- The major selector offers only IT majors. `[A-4]` the exact list of AAU IT majors beyond AI and Data Science is not in the repository; V1 lists AI, Data Science and Computer Science as assumed entries.
- `StudentProfile.majorFamily` is the literal `'it'` in V1; `core/` code does not branch on it.
- Non-IT majors see a one-screen notice «المنصة تدعم تخصصات تقنية المعلومات في هذه النسخة» and nothing else; no partial experience is built.

### 3.3 V2: scaling to other majors without rewriting core logic

What is generic from day one (so V2 is data plus kernels, not a rewrite):

| V1 object | Why it already generalises |
|---|---|
| `ConceptNode` (not "AlgorithmNode"), `DomainId = string`, `nodeType` | a business concept or an accounting procedure is a node like any other |
| `InterestDef` records instead of an `if (interest === ...)` ladder; `InterestId = string` | adding an interest is adding data |
| `LabKind = string` and a kernel registry; labs auto-register through `import.meta.glob('./*/spec.ts', { eager: true })` | a new kernel is a new folder, no edit in `core/` |
| `MarketGapTask` points at a lab config and criteria over metric names, never at a specific kernel type | the grader is kernel-agnostic |
| `SkillState` keyed by free `skillId`, path targets as data | any major's skill map fits |
| Advising reads `Course[]` per `majorId` | a second plan is a second data file |

What V2 still has to build, honestly: kernels for non-IT domains (for example a cash-flow what-if model, an inventory reorder model: illustrations, not designs), taxonomy/unit/task authoring per major, Arabic and English terminology review per field, a study plan per major, and a consent and ethics review for a wider student population. Check P-18 (Appendix A) is the regression guard: a dummy `finance` major (one taxonomy JSON, one dummy kernel folder, one task JSON) must load and grade with **zero edits** to files under `core/`, `ui/LabShell.tsx` and `tasks/grade.ts`.

Adaptive rule (both versions, deterministic): recommend the assessed skill with the lowest level whose prerequisite concepts are at level >= 2; if none are assessed, recommend the first unassessed skill required by the selected career path, in path order.

---

## 4. Technical Architecture and Data Contracts

### 4.1 Decisions

| Id | Decision | Chosen over | One-line rationale |
|---|---|---|---|
| D-1 | Parameterized kernels, deterministic and client-side | LLM-generated JavaScript or specs executed at runtime | prevents demo crashes and XSS; results are testable |
| D-2 | Chat-style shell with closed intents and templated narration | free-form LLM chat in V1 | R14: local small models drift; no GPU or network dependency in the demo |
| D-3 | Zero new packages; hand-written inline SVG | chart library, router, state library, `vitest` | adding packages is ask-first; no supply-chain or bundle risk before the defense |
| D-4 | Client-only V1 with `localStorage` | FastAPI persistence for the demo | the committee demo needs one laptop and no server |
| D-5 | Keyword-weighted classifier plus catalog | embedding or LLM classifier in V1 | deterministic, confusion-matrix-evaluable, offline |
| D-6 | Seeded synthetic datasets "modelled on" public challenge types | downloading Kaggle/Hugging Face data | licence, size and offline risk; avoids fabricated benchmark claims |
| D-7 | Criteria grading plus format-validated justification | LLM grading | reproducible, explainable to the committee |
| D-8 | Evidence-gated skill levels with coverage | self-reported or literal percentages | no invented numbers on the Career page |
| D-9 | Vertical slice first (distributed-systems lab end to end) | build all labs, then integrate | a demo-ready milestone exists early; risk is retired first |
| D-10 | Delete the lecture module after tagging git history | feature flag keeping dead code | flags keep the contradiction with the new scope alive |
| D-11 | Stages as routes (`/topics`, `/labs`, `/tasks`) plus shared session state | one wizard page | deep-linkable demo steps; existing manual routing already works this way |
| D-12 | `advising/` pure module with grep-enforced boundary | shared utilities layer | the separation claim becomes testable |
| D-13 | Interest and domain as data | hard-coded IT enum branches | V2 needs no core rewrite |
| D-14 | Predict-observe-explain probes graded by running the kernel | static quiz answer keys | answers remain correct when parameters change |
| D-15 | Labs auto-registered via `import.meta.glob` | manual registry file | one fewer edit per lab; stays inside the 5-file step cap |
| D-16 | Sparse TF-IDF labelled as a stand-in for embeddings | transformer in the browser | bundle size, offline, honesty about what is shown |

### 4.2 Mapping onto the existing stack

```
prototype/src/
  main.tsx                  App shell, nav, pages that already exist (shrinks: Lectures/Tutor removed)
  styles.css                existing; append one delimited block "/* ===== labs ===== */"
  core/   types.ts prng.ts registry.ts taxonomy.ts catalog.ts classify.ts profile.ts
          skills.ts careerPaths.ts telemetry.ts narrate.ts selfTest.ts demoFixture.ts
  advising/ plan.ts          pure functions (planStats, blockedBy, simulateDeferral)
  labs/   dist/ nn/ cnn/ rnn/ nlp/ tree/ shared/
            each kernel folder: model.ts  <Kind>Lab.tsx  spec.ts (exports `labModule`)  golden.ts  task.ts
            selfTest globs labs/*/golden.ts, so a lab step never edits selfTest.ts
            shared/: datasets.ts (moons, circles, xor, spiral, blobs), churn.ts
  tasks/  grade.ts tasks.ts (aggregates labs/*/task.ts)
  ui/     LabShell.tsx chat.ts charts.tsx TopicsPage.tsx TasksPage.tsx
```

| Existing piece `[REPO]` | Reuse |
|---|---|
| React `useState` in `App`, manual `pushState` routing | extend `Page` union; add one `session` state object (`unitId`, `configId`, `labState`, `thread`) via `useReducer`; no router or state library |
| `.panel`, `.badge-*`, `.chat-*`, `.suggestion-chips`, `.toggle-control`, `.disclaimer-banner`, `.skill-pills`, `.demo-step` CSS | the shell, probes and task pages are built from them; new CSS covers only sliders, SVG chart text, grids |
| RTL Arabic UI, Latin technical terms | Arabic labels in `labelAr`; Latin terms (p95, RF, QUORUM, ReLU, TF-IDF) stay Latin inside `<bdi>`; charts get `direction: ltr` |
| `lucide-react` icons | `Server`, `Network`, `Layers`, `ScanLine`, `Repeat`, `Type` from the already-installed package (names to confirm against the installed version `[VERIFY]`) |
| `demoSteps`, `advanceDemo`, `selectStep` | rewritten in step S7; same function shapes |
| `prototype/Dockerfile` (`npm ci`, `vite preview`, port 3000) | unchanged; add CSP headers via `preview.headers` in `vite.config.ts` (S14, after the fonts are self-hosted in S13) |
| FastAPI + PostgreSQL/pgvector, Ollama gateway | not used in V1; V2 mapping in 4.6 |

### 4.3 TypeScript contracts

The blocks below are the contract. They are written to compile under the repository's `tsconfig.app.json` settings (`strict`, ES2022). `core/types.ts`:

```ts
// ---------- primitives ----------
export type ParamValue = number | string | boolean | number[]
export type Params = Record<string, ParamValue>
export type Metrics = Record<string, number>

export type DomainId = string      // V1: 'dist' | 'ml' | 'dl' | 'cv' | 'seq' | 'nlp'
export type InterestId = string    // V1 values in V1_INTERESTS
export type LabKind = string       // V1 values in V1_LAB_KINDS

export const V1_INTERESTS = ['ai-ml', 'data-engineering', 'computer-vision', 'nlp', 'cloud-systems'] as const
export const V1_LAB_KINDS = ['dist-failover', 'nn-playground', 'cnn-convolution', 'rnn-hidden-state', 'nlp-text', 'tree-boundary'] as const
export type V1Interest = (typeof V1_INTERESTS)[number]
export type V1LabKind = (typeof V1_LAB_KINDS)[number]

// ---------- Stage 1 ----------
export interface ConceptNode {
  id: string                          // 'dist.failover'
  domain: DomainId
  nodeType: 'algorithm' | 'concept' | 'procedure'
  titleEn: string
  titleAr: string
  aliasesEn: string[]
  aliasesAr: string[]
  prerequisites: string[]             // ConceptNode ids
  lab: { kind: LabKind; presetId: string } | null   // null = concept-only in V1
  skillIds: string[]
}

export interface SlideRange { from: number; to: number }

export interface SlideTopicUnit {
  schemaVersion: 1
  id: string                          // 'ML-320#s01-15'
  courseCode: string
  planLink: 'in-plan' | 'demo-only'
  slideRange: SlideRange
  titleEn: string
  titleAr: string
  conceptIds: string[]                // at least one
  primaryConceptId: string            // must be one of conceptIds
  labPlan: { configId: string; presetId: string; order: number }[]
  taskIds: string[]
  authoring: { author: string; reviewedBy: string | null; copiesLectureContent: false }
}

export type StudiedInput =
  | { mode: 'catalog'; unitId: string }
  | { mode: 'text'; courseCode?: string; slideRange?: SlideRange; text: string }

export interface ConceptCandidate { conceptId: string; score: number; evidence: string[] }

export interface CourseAlias { courseCode: string; aliasesEn: string[]; aliasesAr: string[] }
export interface DomainDef { id: DomainId; titleEn: string; titleAr: string; phrasesEn: string[]; phrasesAr: string[] }

export interface ClassificationResult {
  method: 'catalog-lookup' | 'keyword-weighted-v1'
  resolved: {                         // what was understood before scoring (2.3)
    courseCode: string | null
    courseSource: 'typed' | 'code-in-text' | 'alias' | 'none'
    slideRange: SlideRange | null
    rangeSource: 'typed' | 'parsed' | 'none'
  }
  candidates: ConceptCandidate[]      // sorted by score, descending
  confidence: number                  // share of total score mass in the top domain, in [0,1]
  margin: number                      // top score minus best score of any node in another domain
  decision: 'accepted' | 'needs-confirmation' | 'unrecognized'
  unitIds: string[]
}

// ---------- Stage 2 ----------
export interface ParamSpec {
  key: string
  labelAr: string
  labelEn: string
  control: 'slider' | 'select' | 'toggle' | 'node-set' | 'matrix' | 'text' | 'weight-edit'
  min?: number
  max?: number
  step?: number
  maxItems?: number                   // list-valued controls ('node-set', 'matrix', 'weight-edit')
  options?: { value: string | number; labelAr: string }[]
  default: ParamValue
  unit?: string
}

export interface OutputSpec {
  key: string
  labelAr: string
  kind: 'scalar' | 'series' | 'matrix' | 'table' | 'diagram'
  format?: 'int' | 'float3' | 'percent' | 'ms'
  unit?: string
}

export type Comparator = '>=' | '<=' | '>' | '<' | '=='
export interface Condition {
  metric: string
  op: Comparator
  value: number | { metric: string; scale?: number }
}
export interface NarrationRule {
  id: string
  all: Condition[]                    // AND; evaluated by a data interpreter, never eval
  severity: 'info' | 'warn' | 'good'
  templateAr: string                  // '{p95PeakMs|ms}' style placeholders
}

export interface PredictionProbe {
  id: string
  promptAr: string
  base?: Params                       // overrides applied to both runs
  change: { param: string; from: ParamValue; to: ParamValue }
  metric: string
  tolerance: number
  skillId: string
}

export interface SimulationConfig {
  schemaVersion: 1
  id: string                          // 'dist-failover/basic'
  kind: LabKind
  seed: number                        // uint32; every random draw derives from it
  titleAr: string
  titleEn: string
  params: Params
  paramSpecs: ParamSpec[]             // single source of truth for controls and validation
  locked: string[]
  restrict?: Record<string, { min?: number; max?: number; options?: ParamValue[] }>
  outputs: OutputSpec[]
  probes: PredictionProbe[]
  narration: NarrationRule[]
  interestFraming: Partial<Record<InterestId, { titleAr: string; scenarioAr: string }>>
}

export interface LabKernel<S = unknown> {
  kind: LabKind
  init(params: Params, seed: number): S
  step(state: S, budgetMs: number): S             // training/time advance; static kernels return state
  metrics(state: S): Metrics
  evaluate(params: Params, seed: number): Metrics // pure and headless: probes, tasks, goldens
}

/** What each labs/<kind>/spec.ts exports as `labModule`; the only thing the registry globs.
 *  S3b creates it with `config` only; the kernel step (S4, S8-S12) adds `kernel`, `Component`, `goldens` in the same file. */
export interface LabModule {
  config: SimulationConfig
  kernel?: LabKernel                  // absent while the lab is not built (the shell shows a placeholder)
  Component?: import('react').ComponentType<{ config: SimulationConfig; kernel: LabKernel }>
  goldens?: { id: string; params: Params; seed: number; expect: Metrics; tol: number }[]
}

export interface ValidationResult { ok: boolean; params: Params; errors: string[] }
export type ValidateParams = (
  specs: ParamSpec[],
  restrict: SimulationConfig['restrict'],
  input: unknown
) => ValidationResult                   // clamps ranges, rejects unknown keys

// ---------- Stage 3 ----------
export interface TrendEvidence {
  retrievedOn: string | null          // ISO date, null while unverified
  sources: { title: string; url: string; accessedBy: string }[]
  verified: boolean                   // true only with >= 3 dated sources
}

export interface Criterion {
  id: string
  descriptionAr: string
  scenarioId: string
  metric: string
  op: Comparator
  threshold: number
  required: boolean
}

export interface DeliverableField {
  id: string
  promptAr: string
  kind: 'choice' | 'number-from-run' | 'text'
  options?: { value: string; labelAr: string; correct?: boolean }[]
  scenarioId?: string                 // number-from-run
  metric?: string                     // number-from-run
  tolerance?: number                  // number-from-run, absolute
  minChars?: number                   // text
  requiredTerms?: string[][]          // text: any one term from every group
}

export interface MarketGapTask {
  schemaVersion: 1
  id: string
  titleEn: string
  titleAr: string
  difficulty: 1 | 2 | 3
  timeBudgetMin: number
  fictionalCompany: { name: string; sector: string }
  scenarioEn: string
  scenarioAr: string
  interests: InterestId[]
  conceptIds: string[]
  trend: { tagId: string; noteAr: string }   // evidence lives in TREND_EVIDENCE[tagId] (core/profile.ts)
  platformStyle?: { platform: 'kaggle' | 'huggingface'; archetypeEn: string; workflowTransferAr: string }   // generic archetype label, no title, no URL, no data (2.5.2)
  inspiredBy?: { platform: 'kaggle' | 'huggingface'; title: string; url?: string; verifiedByTeam: boolean }  // a specific public page, only after a team member opened it (2.5.2)
  dataset?: { generatorId: string; seed: number; n: number }
  lab: {
    configId: string
    lockedParams: Params
    studentParams: string[]
    restrict?: Record<string, { min?: number; max?: number; options?: ParamValue[] }>
  }
  scenarios: { id: string; labelAr: string; overrides: Params }[]
  criteria: Criterion[]
  deliverable: DeliverableField[]
  skillEvidence: { skillId: string; criterionIds: string[] }[]
}

export interface CriterionResult { id: string; passed: boolean; value: number | null; threshold: number }
export interface DeliverableResult { id: string; valid: boolean; reason: string }
export interface TaskResult {
  taskId: string
  runId: string
  studentParams: Params
  criteria: CriterionResult[]
  deliverable: DeliverableResult[]
  passedRequired: boolean
}
export type GradeTask = (
  task: MarketGapTask,
  config: SimulationConfig,
  kernel: LabKernel,
  studentParams: Params,
  answers: Record<string, string | number>
) => TaskResult

// ---------- skills, career paths and profile ----------
export interface SkillDef { skillId: string; labelEn: string; labelAr: string }
export interface PathSkillRef {
  labelEn: string                     // the repository's skill name, or the pivot-added one
  skillIds: string[]                  // ledger skills that evidence it; [] = tool skill, never assessed in V1
  target: 2 | 3                       // 3 core, 2 supporting
  origin: 'repo' | 'pivot'
}
export interface CareerPathDef {
  id: string                          // 'Data Engineer' (same ids as main.tsx L87-91)
  titleAr: string
  descAr: string
  accent: 'teal' | 'violet' | 'amber' | 'coral'
  skills: PathSkillRef[]
}
export interface SkillEvidence {
  id: string
  at: string                          // ISO timestamp
  kind: 'probe' | 'task-criterion'
  ref: string                         // probe id or task id + criterion id
  points: 1 | 2
}
export interface SkillState {
  skillId: string
  status: 'unassessed' | 'assessed'
  level: 0 | 1 | 2 | 3 | 4
  evidence: SkillEvidence[]
}
export interface StudentProfile {
  schemaVersion: 1
  studentId: string                   // random local id, no personal data
  majorFamily: 'it'                   // V1 literal; widened in V2
  majorId: string
  primaryInterest: InterestId
  secondaryInterest?: InterestId
  trendTagIds: string[]
  createdAt: string
}

// ---------- Lab Chat Shell ----------
export type ChatMessage =
  | { id: string; role: 'student'; kind: 'action'; textAr: string; change: { param: string; from: ParamValue; to: ParamValue } }
  | { id: string; role: 'student'; kind: 'text'; text: string }
  | { id: string; role: 'murshidi'; kind: 'lab-card'; configId: string }
  | { id: string; role: 'murshidi'; kind: 'narration'; ruleIds: string[]; textAr: string; runId: string; slideRef: string }
  | { id: string; role: 'murshidi'; kind: 'probe'; probeId: string; answered?: 'increase' | 'decrease' | 'unchanged'; correct?: boolean }
  | { id: string; role: 'murshidi'; kind: 'suggestions'; chips: { labelAr: string; intent: IntentId }[] }
  | { id: string; role: 'murshidi'; kind: 'system'; textAr: string }

export type IntentId = 'set-param' | 'inject-failure' | 'reset' | 'explain-metric' | 'next-stage'

// ---------- telemetry (local export for the GP2 evaluation) ----------
export interface LabEvent {
  t: number                           // ms since session start
  studentId: string
  unitId: string
  configId: string
  type: 'param' | 'probe' | 'run' | 'task-submit' | 'stage' | 'selftest'
  payload: Record<string, ParamValue>
}
```

`core/prng.ts` (exact, because goldens depend on it):

```ts
export function mulberry32(seed: number): () => number {
  let a = seed | 0
  return () => {
    a = (a + 0x6d2b79f5) | 0
    let t = Math.imul(a ^ (a >>> 15), 1 | a)
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}

/** Box-Muller using two fresh uniforms per normal; the second variate is discarded. */
export function gauss(r: () => number): number {
  let u = 0
  while (u === 0) u = r()
  const v = r()
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v)
}

/** FNV-1a over Unicode code points; seeds per-token embeddings. */
export function fnv1a(s: string): number {
  let h = 2166136261
  for (const ch of s) {
    h ^= ch.codePointAt(0) as number
    h = Math.imul(h, 16777619)
  }
  return h >>> 0
}
```

Validators run by `selfTest()` over all registered configs and tasks: V-1 `paramSpecs` keys equal `params` keys and every default lies in range; V-2 every `NarrationRule`, `PredictionProbe` and `Criterion` metric name exists in the kernel's metric registry; V-3 every `MarketGapTask.criteria[].scenarioId` exists in `scenarios`; V-4 `primaryConceptId` is in `conceptIds`; V-5 **staged by derived readiness**: `unitStatus(unit)` (in `core/catalog.ts`) is `ready` iff every `labPlan.configId` is registered with a `kernel` and every `taskIds` entry is a registered task, otherwise `planned`; no status field is stored, so landing a lab never edits the catalog. V-5 fails if a unit listed in `REQUIRED_READY` (a constant in `core/catalog.ts`, fixed to `['DE-310#s09-14']`, the unit the M1 demo uses) is `planned`, so V-5 is deliberately red for that one unit from S5a until S6a lands and green after; every other unit may be `planned` and each lab step's done-when states which unit it makes ready; `planned` units are shown on the Topics page as «قيد البناء» with their concept cards, and are otherwise legal; V-6 every `deliverable` `number-from-run` points at an existing scenario and metric; V-7 `TREND_EVIDENCE[tagId].verified` implies at least three dated sources and every task `trend.tagId` has an entry; V-8 every `skillId` used by a probe, a `skillEvidence` entry, a `ConceptNode.skillIds` list or a `PathSkillRef.skillIds` list exists in `SKILLS`; V-9 every `CourseAlias.courseCode` and `SlideTopicUnit.courseCode` is "known", defined as: a code in `courses` when `planLink` is `in-plan`, or a code in the constant `DEMO_ONLY_COURSES` (`['DL-350','NLP-410']`, in `core/catalog.ts`) when `planLink` is `demo-only`; `courses` itself is not edited to add them (R5); V-10 for every probe, `change.from` equals the value in `{...config.params, ...probe.base}` (so a probe can never ask about a change that is already in force).

### 4.4 Concrete instances (the 2.1 trace)

`StudiedInput` and its `ClassificationResult`:

```json type=StudiedInput
{ "mode": "text", "courseCode": "DE-310", "slideRange": { "from": 9, "to": 14 }, "text": "replication failover shards" }
```

```json type=ClassificationResult
{
  "method": "keyword-weighted-v1",
  "resolved": { "courseCode": "DE-310", "courseSource": "typed", "slideRange": { "from": 9, "to": 14 }, "rangeSource": "typed" },
  "candidates": [
    { "conceptId": "dist.failover", "score": 5.5, "evidence": ["failover", "unit prior DE-310#s09-14"] },
    { "conceptId": "dist.replication", "score": 5.5, "evidence": ["replication", "unit prior DE-310#s09-14"] },
    { "conceptId": "dist.sharding", "score": 5.0, "evidence": ["shards", "unit prior DE-310#s09-14"] },
    { "conceptId": "dist.consistency", "score": 4.0, "evidence": ["unit prior DE-310#s09-14"] }
  ],
  "confidence": 1,
  "margin": 5.5,
  "decision": "accepted",
  "unitIds": ["DE-310#s09-14"]
}
```

The scores follow the 2.3 rule: an alias match is 1.0, plus 0.5 when the alias equals the node title (`failover`, `replication`), plus the +4 unit prior at full overlap (typed range 9-14 equals the unit's range). `shards` matches the alias but not the title `sharding`, so it scores 5.0; `dist.consistency` has only the prior (4.0). No node of another domain scores, so `margin` equals the top score. Check P-12 reproduces these numbers.

The catalog unit:

```json type=SlideTopicUnit
{
  "schemaVersion": 1,
  "id": "DE-310#s09-14",
  "courseCode": "DE-310",
  "planLink": "in-plan",
  "slideRange": { "from": 9, "to": 14 },
  "titleEn": "Distributed storage: replication, sharding, failover, consistency levels",
  "titleAr": "التخزين الموزّع: النسخ المتماثل والتجزئة وتحمل الأعطال ومستويات الاتساق",
  "conceptIds": ["dist.replication", "dist.sharding", "dist.failover", "dist.consistency"],
  "primaryConceptId": "dist.failover",
  "labPlan": [{ "configId": "dist-failover/basic", "presetId": "three-node-quorum", "order": 1 }],
  "taskIds": ["task.dist.checkout-drill"],
  "authoring": { "author": "team", "reviewedBy": null, "copiesLectureContent": false }
}
```

The simulation configuration (distributed-systems lab, complete):

```json type=SimulationConfig
{
  "schemaVersion": 1,
  "id": "dist-failover/basic",
  "kind": "dist-failover",
  "seed": 42,
  "titleAr": "مختبر تحمل الأعطال في العنقود",
  "titleEn": "Cluster Failover Lab",
  "params": { "N": 3, "S": 6, "RF": 3, "CL": "QUORUM", "readFrac": 0.8, "lambda": 600, "failed": [], "tf": 10, "trSec": 0, "auto": false, "delay": 3, "shardGB": 2 },
  "paramSpecs": [
    { "key": "N", "labelAr": "عدد العقد", "labelEn": "Nodes", "control": "slider", "min": 3, "max": 5, "step": 1, "default": 3 },
    { "key": "S", "labelAr": "عدد الـ shards", "labelEn": "Shards", "control": "slider", "min": 3, "max": 12, "step": 1, "default": 6 },
    { "key": "RF", "labelAr": "عامل النسخ", "labelEn": "Replication factor", "control": "slider", "min": 1, "max": 3, "step": 1, "default": 3 },
    { "key": "CL", "labelAr": "مستوى الاتساق", "labelEn": "Consistency level", "control": "select", "options": [{ "value": "ONE", "labelAr": "ONE" }, { "value": "QUORUM", "labelAr": "QUORUM" }, { "value": "ALL", "labelAr": "ALL" }], "default": "QUORUM" },
    { "key": "readFrac", "labelAr": "نسبة القراءة", "labelEn": "Read share", "control": "slider", "min": 0.5, "max": 1, "step": 0.05, "default": 0.8 },
    { "key": "lambda", "labelAr": "الحمل الكلي", "labelEn": "Load", "control": "slider", "min": 100, "max": 1500, "step": 50, "default": 600, "unit": "req/s" },
    { "key": "failed", "labelAr": "العقد المتوقفة", "labelEn": "Failed nodes", "control": "node-set", "default": [] },
    { "key": "tf", "labelAr": "وقت العطل", "labelEn": "Failure time", "control": "slider", "min": 0, "max": 30, "step": 1, "default": 10, "unit": "s" },
    { "key": "trSec", "labelAr": "وقت العودة (0 = لا عودة)", "labelEn": "Recovery time", "control": "slider", "min": 0, "max": 60, "step": 1, "default": 0, "unit": "s" },
    { "key": "auto", "labelAr": "إعادة النسخ تلقائيًا", "labelEn": "Auto re-replicate", "control": "toggle", "default": false },
    { "key": "delay", "labelAr": "تأخير بدء إعادة النسخ", "labelEn": "Rebuild delay", "control": "slider", "min": 0, "max": 10, "step": 1, "default": 3, "unit": "s" },
    { "key": "shardGB", "labelAr": "حجم الـ shard", "labelEn": "Shard size", "control": "slider", "min": 1, "max": 8, "step": 1, "default": 2, "unit": "GB" }
  ],
  "locked": [],
  "outputs": [
    { "key": "availabilityMin", "labelAr": "أدنى توفر", "kind": "scalar", "format": "percent" },
    { "key": "p95PeakMs", "labelAr": "ذروة p95", "kind": "scalar", "format": "ms", "unit": "ms" },
    { "key": "underReplicatedMax", "labelAr": "shards ناقصة النسخ", "kind": "scalar", "format": "int" },
    { "key": "timeline", "labelAr": "الخط الزمني", "kind": "series" },
    { "key": "nodes", "labelAr": "بطاقات العقد", "kind": "diagram" }
  ],
  "probes": [
    { "id": "dist-p1", "promptAr": "ماذا سيحدث لـ p95 إذا أوقفنا العقدة 1؟", "change": { "param": "failed", "from": [], "to": [0] }, "metric": "p95PeakMs", "tolerance": 0.05, "skillId": "dist.failover-design" },
    { "id": "dist-p2", "promptAr": "ماذا سيحدث للتوفر إذا رفعنا الاتساق إلى ALL والعقدة 1 متوقفة؟", "base": { "failed": [0] }, "change": { "param": "CL", "from": "QUORUM", "to": "ALL" }, "metric": "availabilityMin", "tolerance": 0.001, "skillId": "dist.failover-design" },
    { "id": "dist-p3", "promptAr": "مع RF=2 والعقدة 1 متوقفة: ماذا يفعل QUORUM بالتوفر مقارنة بـ ONE؟", "base": { "failed": [0], "RF": 2, "CL": "ONE" }, "change": { "param": "CL", "from": "ONE", "to": "QUORUM" }, "metric": "availabilityMin", "tolerance": 0.001, "skillId": "dist.failover-design" }
  ],
  "narration": [
    { "id": "dist-latency-up", "all": [{ "metric": "p95PeakMs", "op": ">", "value": { "metric": "p95BaselineMs", "scale": 1.2 } }], "severity": "info", "templateAr": "ارتفع p95 من {p95BaselineMs|ms} إلى {p95PeakMs|ms} لأن العقد المتبقية تحمل الحمل نفسه." },
    { "id": "dist-quorum-lost", "all": [{ "metric": "availabilityMin", "op": "<", "value": 1 }], "severity": "warn", "templateAr": "فقدنا الأغلبية لدى {errorRateMax|percent} من الـ shards: يلزم {acks} نسخ حيّة والمتاح أقل. اخفض مستوى الاتساق أو ارفع RF." },
    { "id": "dist-no-spare", "all": [{ "metric": "underReplicatedMax", "op": ">", "value": 0 }, { "metric": "rebuildPlanned", "op": "==", "value": 0 }], "severity": "warn", "templateAr": "لا توجد عقدة بديلة لإعادة النسخ لأن عدد العقد يساوي RF؛ يبقى العنقود ناقص النسخ حتى تعود العقدة." },
    { "id": "dist-saturated", "all": [{ "metric": "utilPeakMax", "op": ">=", "value": 0.95 }], "severity": "warn", "templateAr": "وصلت عقدة إلى التشبع؛ الكمون يُحسب عند السقف 100ms." }
  ],
  "interestFraming": {
    "data-engineering": { "titleAr": "مسار بيانات الطلبات", "scenarioAr": "طلبات الدفع تمر عبر 3 عقد؛ ماذا يحدث لخط الإدخال عند تعطل عقدة؟" },
    "cloud-systems": { "titleAr": "تصميم التوفر العالي", "scenarioAr": "خدمة بثلاث عقد: كم كلفة الاتساق من حيث الكمون والتوفر؟" }
  }
}
```

The parts of the `nn-playground` `SimulationConfig` that no other lab exercises (the weight edit control and its probe; the other params follow the 2.4.3 table the same way):

```json type=SimulationConfig(fragment)
{
  "id": "nn-playground/basic",
  "kind": "nn-playground",
  "seed": 42,
  "params": { "dataset": "circles", "noise": 0.1, "hidden": [4, 4], "activation": "tanh", "lr": 0.1, "l2": 0, "epochsPerFrame": 5, "weightEdits": [] },
  "paramSpecs": [
    { "key": "hidden", "labelAr": "الطبقات المخفية", "labelEn": "Hidden layers", "control": "matrix", "min": 1, "max": 8, "maxItems": 4, "default": [4, 4] },
    { "key": "weightEdits", "labelAr": "تعديل الأوزان", "labelEn": "Weight edits", "control": "weight-edit", "min": -3, "max": 3, "maxItems": 40, "default": [] }
  ],
  "probes": [
    { "id": "nn-p4", "promptAr": "ماذا يحدث للدقة على بيانات التحقق إذا صفّرنا أول وزن في الطبقة الأولى؟", "change": { "param": "weightEdits", "from": [], "to": [0, 0, 0, 0, 0] }, "metric": "valAcc", "tolerance": 0.02, "skillId": "dl.training-dynamics" }
  ]
}
```

A student who drags the weight slider for connection (layer 0, unit 0 -> unit 0) to 1.5 at epoch 120 posts the `action` message `change: { param: 'weightEdits', from: [], to: [120, 0, 0, 0, 1.5] }`; the same array in `params` reproduces the run headlessly. `hidden` is a one-dimensional list whose length is the number of hidden layers, so the "+ طبقة" button changes `hidden` from `[4, 4]` to `[4, 4, 4]` and is recorded the same way.

The company task:

```json type=MarketGapTask
{
  "schemaVersion": 1,
  "id": "task.dist.checkout-drill",
  "titleEn": "Flash-Sale Checkout Outage Drill",
  "titleAr": "تدريب انقطاع عقدة أثناء تخفيضات الذروة",
  "difficulty": 2,
  "timeBudgetMin": 15,
  "fictionalCompany": { "name": "Nakheel Retail (fictional)", "sector": "e-commerce" },
  "scenarioEn": "During a flash sale the order store takes 1200 req/s with 80% reads. One node may fail. Orders must be acknowledged by a majority of replicas, no shard may become unavailable, p95 must stay at or below 30 ms, and normal-day utilization must stay at or below 70% so the company is not over-provisioned.",
  "scenarioAr": "أثناء تخفيضات الذروة يستقبل مخزن الطلبات 1200 طلبًا في الثانية بنسبة قراءة 80%. قد تتعطل عقدة واحدة. يجب أن تُؤكَّد الكتابة من أغلبية النسخ، ولا يجوز أن يصبح أي shard غير متاح، وأن يبقى p95 عند 30ms أو أقل، وأن يبقى الاستخدام في اليوم العادي عند 70% أو أقل.",
  "interests": ["data-engineering", "cloud-systems"],
  "conceptIds": ["dist.replication", "dist.failover", "dist.consistency"],
  "trend": { "tagId": "high-availability-design", "noteAr": "تصميم التوفر العالي مقابل الكلفة" },
  "lab": {
    "configId": "dist-failover/basic",
    "lockedParams": { "lambda": 1200, "readFrac": 0.8, "tf": 10, "trSec": 0, "delay": 3, "shardGB": 2 },
    "studentParams": ["N", "S", "RF", "CL", "auto"],
    "restrict": { "N": { "min": 3, "max": 5 } }
  },
  "scenarios": [
    { "id": "baseline", "labelAr": "يوم عادي", "overrides": { "failed": [] } },
    { "id": "single-failure", "labelAr": "تعطل عقدة", "overrides": { "failed": [0] } },
    { "id": "double-failure", "labelAr": "تعطل عقدتين", "overrides": { "failed": [0, 1] } }
  ],
  "criteria": [
    { "id": "c1", "descriptionAr": "الاستخدام الأقصى في اليوم العادي <= 70%", "scenarioId": "baseline", "metric": "utilBaselineMax", "op": "<=", "threshold": 0.7, "required": true },
    { "id": "c2", "descriptionAr": "لا shard غير متاح عند تعطل عقدة", "scenarioId": "single-failure", "metric": "availabilityMin", "op": ">=", "threshold": 1, "required": true },
    { "id": "c3", "descriptionAr": "ذروة p95 <= 30ms عند تعطل عقدة", "scenarioId": "single-failure", "metric": "p95PeakMs", "op": "<=", "threshold": 30, "required": true },
    { "id": "c4", "descriptionAr": "تأكيد الكتابة من نسختين على الأقل", "scenarioId": "single-failure", "metric": "acks", "op": ">=", "threshold": 2, "required": true }
  ],
  "deliverable": [
    {
      "id": "d1", "promptAr": "لماذا لا يتحمل RF=2 مع QUORUM تعطل عقدة؟", "kind": "choice",
      "options": [
        { "value": "a", "labelAr": "لأن QUORUM مع RF=2 يتطلب نسختين حيّتين وهو ما يساوي ALL", "correct": true },
        { "value": "b", "labelAr": "لأن RF=2 يمنع إعادة النسخ دائمًا" },
        { "value": "c", "labelAr": "لأن QUORUM يتطلب 3 عقد دائمًا" }
      ]
    },
    { "id": "d2", "promptAr": "ما نسبة الطلبات الفاشلة (errorRateMax) عند تعطل عقدتين بتصميمك؟ (رقم بين 0 و1)", "kind": "number-from-run", "scenarioId": "double-failure", "metric": "errorRateMax", "tolerance": 0.01 },
    { "id": "d3", "promptAr": "اشرح اختيارك لـ RF و CL مع ذكر الكلفة والتوفر.", "kind": "text", "minChars": 80, "requiredTerms": [["RF", "replication", "النسخ"], ["QUORUM", "quorum", "الأغلبية"]] }
  ],
  "skillEvidence": [{ "skillId": "dist.failover-design", "criterionIds": ["c2", "c3", "c4"] }]
}
```

Reference solution result (N=4, S=8, RF=3, CL=QUORUM, auto off; double failure gives `errorRateMax` 0.50):

```json type=TaskResult
{
  "taskId": "task.dist.checkout-drill",
  "runId": "run-0001",
  "studentParams": { "N": 4, "S": 8, "RF": 3, "CL": "QUORUM", "auto": false },
  "criteria": [
    { "id": "c1", "passed": true, "value": 0.66, "threshold": 0.7 },
    { "id": "c2", "passed": true, "value": 1, "threshold": 1 },
    { "id": "c3", "passed": true, "value": 27.78, "threshold": 30 },
    { "id": "c4", "passed": true, "value": 2, "threshold": 2 }
  ],
  "deliverable": [
    { "id": "d1", "valid": true, "reason": "answer matches key" },
    { "id": "d2", "valid": true, "reason": "0.50 within 0.01 of recomputed 0.50" },
    { "id": "d3", "valid": true, "reason": "length and term groups satisfied" }
  ],
  "passedRequired": true
}
```

Ledger effect: criteria c2, c3, c4 are three distinct passed criteria = 6 points; one correct probe (+1) gives 7 points; `level = min(4, floor(7/2)) = 3`, which the Data Engineer path shows as «Distributed Systems Design: 3 من 3».

### 4.5 Running simulations safely and reliably in V1

Safety and reliability rules (each is a check in Appendix A):

| Rule | Mechanism |
|---|---|
| S-1 No dynamic code | no `eval`, `new Function`, dynamic `import()` of data, or `dangerouslySetInnerHTML`; all text is rendered as React text nodes |
| S-2 Closed schemas | every config, task and chat intent is validated by `validateParams` and V-1 to V-10; unknown keys are rejected, numbers are clamped |
| S-3 Specs, not code, if an LLM ever contributes | in V2 an LLM may emit a `SimulationConfig`/`MarketGapTask` JSON that must pass the validators; it cannot add kernels, templates, or HTML |
| S-4 Bounded compute | `step` honours `budgetMs` (8 ms); NN size capped at 4x8 units; timeline capped at 61 samples; loops have explicit upper bounds |
| S-5 Determinism | one seeded PRNG (`mulberry32`); no `Math.random()` anywhere under `labs/` and `core/` (grep check P-06) |
| S-6 No network at runtime | no `fetch` under `labs/`, `tasks/`, `core/`; fonts are self-hosted in step S13 (before the CSP of S14) or fall back to `system-ui` (R10, R11) |
| S-7 Content Security Policy | production responses carry `default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'` through `preview.headers` in `vite.config.ts` (step S14; not a `<meta>` tag, because Vite dev injects inline scripts) `[VERIFY: confirm `preview.headers` against the installed Vite version before relying on it]` |
| S-8 RTL correctness | chart containers `direction: ltr`; numeric axes left-to-right; Latin terms wrapped in `<bdi>`; Arabic labels never inside SVG `<text>` without `unicode-bidi: isolate` |
| S-9 Self-test | `selfTest()` runs all goldens, invariants and V-1..V-10 in under a second at demo start; the presenter sees a status dot (green when all pass); failures list the failing check id |
| S-10 Recovery | `/demo?reset=1` clears `murshidi.*` keys and restores seeds and fixtures; `demoFixture.ts` makes every demo step independently enterable |

Floating-point: goldens use tolerances (0.01 absolute for ms and ratios, 1% relative for RNN sensitivities, 1e-6 relative for NN losses) because `Math.exp`, `Math.tanh` and trigonometric functions may differ in the last bits across engines `[SIMPLIFICATION]`.

### 4.6 V2 backend mapping (FastAPI + PostgreSQL/pgvector), not required by V1

| V2 need | Endpoint | Tables / storage |
|---|---|---|
| Persist profile, ledger, runs | `POST /api/profile`, `GET /api/ledger`, `POST /api/runs` | `student_profile`, `skill_evidence`, `sim_run`, `task_submission` |
| Embedding classifier (same `ClassificationResult` contract) | `POST /api/topics/classify` | `concept_node(embedding vector(...))` with dimension fixed by whichever embedding model is chosen `[A-10]`; nearest-neighbour search with pgvector |
| Slide text from a PDF text layer (no video, no ASR, no frame OCR) | `POST /api/topics/from-pdf` | transient processing; only extracted concept ids are stored `[A-8]` |
| Optional narration paraphrase | `POST /api/narrate` | LLM receives only the metrics JSON and rule ids; output is shown with a `Generated narration` badge and can never alter numbers; Ollama or a hosted model behind the existing gateway |
| Multi-student evaluation data | `GET /api/export/events` | `lab_event` table fed by `telemetry.ts` uploads (opt-in, consented) |
| Task authoring | CLI script, not an endpoint | drafts may come from an LLM, but must pass V-1..V-10 and a human review before commit |

The V1 JSON contracts in 4.3 are the request and response bodies, so moving from `localStorage` to the API is a storage change, not a redesign.

---

## 5. Evaluation Metrics and Committee Demo Script

### 5.1 Measurable metrics (protocols only; no results exist)

Everything in this table is a **protocol**. Targets are *proposed acceptance thresholds* to be ratified with the supervisor `[A-11]`; none is a claimed result, and nothing here may be reported in a GP1 form as an outcome (1.5).

| Id | Question | Instrument and computation | Proposed target |
|---|---|---|---|
| M-1 | Do the kernels match the specification? | `selfTest()`: count of passed goldens and invariants out of total (2.4.x lists them) | all pass on the demo laptop and one other machine |
| M-2 | Is Advising really deterministic and separate? | unit cases for `simulateDeferral` (at least 8: defer a leaf course, defer a course with one dependent, chain of two, no-op defer, defer an already-passed course rejected, cycle-free data, multi-prerequisite, defer beyond horizon) plus checks P-01, P-02 | all pass; grep checks empty |
| M-3 | Does Stage 1 classify correctly? | team-authored labelled set of at least 60 snippets (titles, topic lists, mixed Arabic/English, plus 10 deliberately out-of-taxonomy); two team members label independently, report Cohen's kappa, resolve disagreements by discussion; held-out half used after thresholds are frozen; report top-1 and top-3 accuracy, abstention rate (`unrecognized` + `needs-confirmation`), confusion matrix | top-3 >= 0.90 and top-1 >= 0.75 on the held-out half (proposed) |
| M-4 | Is interaction fast enough? | `performance.mark` around control change to next paint for each lab, 100 interactions per lab on the demo laptop; report median and p95 | p95 <= 100 ms (proposed); NN frame step <= 8 ms |
| M-5 | Is the demo reliable? | 30 consecutive scripted runs of the 5-step demo (5.2) from a cold start and `?reset=1`, each recorded pass/fail with cause | 30 of 30 |
| M-6 | Does the lab improve understanding compared with static material? | within-subject crossover: each participant studies topic A with the lab and topic B with a static page (text and worked example) in counterbalanced order; 5-item pre-test and 5-item post-test per topic; report Hake normalized gain `g = (post - pre) / (max - pre)` per condition, paired differences with bootstrap 95% confidence intervals and effect size; **no significance claim at small n** | reported with intervals; direction and size are findings, not targets |
| M-7 | Do students transfer to company-style problems? | Stage 3 criteria pass rate and time to first passing submission, per condition (above) | reported descriptively |
| M-8 | Is the prediction habit working? | per-student probe accuracy first versus last third of the session | reported descriptively |
| M-9 | Is the tool usable? | System Usability Scale (10 items, 5-point; score = 2.5 x ((sum of odd-item scores - 5) + (25 - sum of even-item scores))), task completion rate, errors per task | SUS reported with CI; no target claimed |
| M-10 | Does the Career page stay honest? | share of displayed skill levels backed by at least one ledger evidence item | 100% (by construction; check P-14) |

Study conduct: participants are AAU IT students outside the team; informed consent; identifiers are random local ids; no audio or video recording; telemetry (`LabEvent`) is exported by the participant as JSON. Sample size, recruitment channel and the department's ethics requirements are open `[A-11]`. M-6 and M-7 are GP2 *Results* items.

Candidate prior art to read before claiming novelty, all `[VERIFY]` (open each source and cite from the source, not from this list): TensorFlow Playground, CNN Explainer, PhET interactive simulations, "Probing Understanding" (predict-observe-explain), Hake 1998 on interactive-engagement gains, the System Usability Scale. The honest novelty claim is the **integration**: a curriculum-bound loop (course slide range -> concept -> simulation -> company-style task -> skill ledger -> career gap) beside a rules-only academic planner, in Arabic RTL with Latin technical terms. Individual simulators are not claimed as novel.

### 5.2 Five-step committee demo (about 3 minutes; replaces steps 03 and 04)

Which demo is shown on 2027-01-09 is not decided here: on the planning guesses of section 6 the longest dependency chain to the vertical slice (M1) is 14.5 person-days, which does not fit the 9 calendar days left, so this flow is the GP2 demo; what is shown on 2027-01-09 depends on O-2 and O-15.

The existing flow keeps steps 01, 02 and 05. Steps 03 (lecture) and 04 (static quiz) are replaced because direction change 3 retires static block-based learning, and the quiz is part of it. `demoSteps` keeps its shape `{number, title, caption, page}`.

| # | Title (Arabic) | Caption | Page | Presenter action | On screen (exact) | What it proves | Time |
|---|---|---|---|---|---|---|---|
| 01 | نثبت نقطة البداية | الخطة الأكاديمية | `plan` | open the plan | credits computed by `planStats`: earned 6, in progress 6, remaining 6 of 18; badge `Rules engine` | Advising is deterministic and computed | 20 s |
| 02 | نسأل ماذا لو؟ | أثر القرار | `plan` | toggle What-If: defer **ML-320** to term 5 (true in the repository data as it is, R5: MLO-401 requires ML-320, so no data edit is needed); then toggle DE-310: the result states «لا مقررات تتأثر» because nothing in `courses` requires DE-310 | `simulateDeferral` result lists MLO-401 shifted by one term with the line «لأن MLO-401 يتطلب ML-320»; for DE-310 an empty impact list with the line «لا يوجد مقرر يتطلب DE-310» | rules, not AI, answer the what-if, including the "no impact" case. If the user's O-6 answer says the real plan has DE-310 as a prerequisite of MLO-401, the presenter may use the original DE-310 narrative instead; nothing else changes | 25 s |
| 03 | ندرس موضوع اليوم ثم نجرّب | DE-310 · Cluster Failover | `topics` then `labs` | enter «DE-310 slides 9-14 replication failover»; accept the classification; the lab opens with all three nodes up (p95 8.93 ms); answer the probe «increase»; press «أوقف العقدة 1» (change `[]` -> `[0]`); set CL to ALL; then stop nodes 1 and 2 under QUORUM versus ONE | classification card with evidence; p95 8.93 -> 12.50 ms; availability 100% under QUORUM, 0% under ALL, `dist-quorum-lost` narration; QUORUM with two nodes down 0% versus ONE 100% (G1, G4) | Stage 1 -> Stage 2, cause and effect, no network | 75 s |
| 04 | نطبّق على مشكلة شركة | Flash-Sale Drill | `tasks` | (if S10 or S12b is built, first show the task list: the churn or ticket-router card carries the «على نمط تحديات Kaggle» / «على نمط سير عمل Hugging Face» badge and its `workflowTransferAr` sentence); open the ranked task; set N=4, S=8, RF=3, QUORUM; submit; fill d2 from the run | criteria c1-c4 pass with values 0.66, 1, 27.78 ms, 2; justification validated; ledger level 3 | Stage 3 grades by criteria; not a leaderboard, synthetic data labelled | 50 s |
| 05 | نصل للمسار | Data Engineer | `career` | open the path (data from `core/careerPaths.ts`) | «Distributed Systems Design» (`dist.failover-design`) level 3 of target 3; SQL, ETL / ELT, Data Modeling, Cloud Basics «لم يُقَس» with «تم قياس 1 من 5 مهارات»; roadmap | gap map is evidence-based, honest about coverage | 20 s |

Fallbacks per step: every page reads fixtures from `demoFixture(step)` (as `selectStep` already does for `whatIf` and `quizAnswered` `[REPO main.tsx L197]`), so the presenter can jump to any step; `/demo?reset=1` clears state; the status dot from `selfTest()` is checked before the committee enters; a screen recording of the demo itself (not of any lecture) is kept as an offline backup.

Preflight: `cd prototype && npm ci && npm run build && npm run preview`; open `/demo?reset=1`; confirm the dot is green; confirm fonts render with the network disabled; run the five steps once.

---

## 6. Phased Implementation Plan for `prototype/`

Rules: at most 5 files created or edited per coding step; each step ends with `npm run build` passing under `strict` and `selfTest()` green; no new packages; no edit outside `prototype/` in any step (README, CLAUDE.md, forms and reports need separate approval, O-2). Sizes are planning guesses in person-days (pd) `[A-12]`, to be replaced with measured velocity after S2.

**Dependency graph (edges are real code dependencies).** S1 -> S2; S1 -> S3a -> S3b -> S4 -> S6a -> S6b; S1 -> S5a; S5a and S3b -> S5b; S4 -> S5b only for its done-when (the accepted unit must open a built lab); S2, S5b, S6b, S6a -> S7 (**milestone M1: demo-ready vertical slice**); after S7: S8, S9a -> S9 -> S10 (S10 imports `labs/shared/datasets.ts` and `churn.ts` from S9a), S11, S12a -> S12b (any order across these chains); then S13 -> S14 -> S15; S16 (optional, human reading) any time after S5a. The longest chain to M1 is S1 (1.5) -> S3a (1.5) -> S3b (1.5) -> S4 (4) -> S6a (2) -> S6b (1.5) -> S7 (2.5) = **14.5 person-days**, which is why parallel roles matter (below) and why M1 does not fit before 2027-01-09 (section 5.2, O-15). `[A-12]` all durations are guesses.

**Reachability rule.** From S3b on, every step that adds user-visible behaviour also adds the route that shows it, so each "done when" is observed in the browser with `npm run dev`, not only in `selfTest()`. `main.tsx` therefore changes in S2, S3b, S5b, S6b and S7 (edit list below), never more than five files per step.

| Step | Files (max 5) | Work | Done when | pd |
|---|---|---|---|---|
| S0 | none | answer the open items in section 7 that block code: O-3 (packages), O-4, O-6 (MLO-401 prerequisites; consumed by S2 and demo step 02), O-9; tag git `archive/lecture-pipeline` once approved | answers recorded | 0.5 |
| S1 Foundation | `core/types.ts`, `core/prng.ts`, `core/registry.ts`, `core/telemetry.ts`, `core/selfTest.ts` | types exactly as 4.3; `mulberry32`, `gauss`, `fnv1a`; `validateParams`; kernel registry with `import.meta.glob('../labs/*/spec.ts', { eager: true })` collecting each `labModule` (type in 4.3); `selfTest` harness that also globs `../labs/*/golden.ts`, with PRNG determinism cases | build passes; `window.__selfTest()` in dev prints 100% | 1.5 |
| S2 Advising hardening | `advising/plan.ts`, `main.tsx`, `core/selfTest.ts` | `Course.prereq` -> `prereqs: string[]` with the repository's data unchanged (MLO-401 stays `['ML-320']`; DE-310 is added to it only if the user's O-6 answer says the real plan requires it); `planStats`, `blockedBy`, `simulateDeferral`; replace literals at L259-278, L314, nav note; PlanPage uses computed result with "because" line; M-2 cases | P-01, P-02 grep checks empty; the 8 What-If cases pass; the Plan page in the browser shows the computed What-If with its "because" line | 1.5 |
| S3a Chat engine and charts | `ui/charts.tsx`, `ui/chat.ts`, `core/narrate.ts`, `styles.css`, `core/selfTest.ts` | LineChart, BarChart, Heatmap, StepChart in inline SVG with `direction: ltr`; thread reducer; closed intent grammar; `narrate` interpreter; appended CSS block; no route yet | `narrate` unit cases and the P-16 grammar cases pass in `selfTest()` | 1.5 |
| S3b Shell mounted | `ui/LabShell.tsx`, `main.tsx`, `labs/dist/spec.ts` | `Page` gains `labs` and one nav item; `labs/dist/spec.ts` exports `labModule = { config }` holding the 4.4 `SimulationConfig` and no `kernel`; `LabShell` renders the config (controls from `paramSpecs`, thread, composer) and, because `labModule.kernel` is absent, a "kernel not built" placeholder where outputs will go | `/labs` loads in the browser; moving a slider appends an `action` message; typing «أوقف العقدة 1» appends the action `[] -> [0]`; an unknown sentence gets the `system` reply | 1.5 |
| S4 Distributed lab | `labs/dist/model.ts`, `labs/dist/DistLab.tsx`, `labs/dist/golden.ts`, `labs/dist/spec.ts` | 2.4.2 model, outputs, probes, narration, goldens G1-G5 and invariants (`golden.ts` is picked up by the S1 glob); **edit `spec.ts` (created in S3b) to add `kernel`, `Component: DistLab` and `goldens` to `labModule`**, so the registry and `LabShell` need no change: `LabShell` already renders `labModule.Component` when it exists | G1-G5 pass; on `/labs` the lab opens healthy at p95 8.93 ms and pressing «أوقف العقدة 1» shows 12.50 ms with narration; interaction p95 measured on that page (M-4) | 4 |
| S5a Stage 1 logic | `core/taxonomy.ts`, `core/catalog.ts`, `core/classify.ts`, `core/profile.ts`, `core/selfTest.ts` | 29 nodes with aliases and domain phrases, 6 units (status derived by `unitStatus`, 4.3), `DEMO_ONLY_COURSES`, `REQUIRED_READY`, `CourseAlias` table, classifier with range and course resolution, profile storage, interest registry, `TREND_EVIDENCE` (all unverified); labelled set started (M-3) | V-4, V-9 pass; V-5 is expected red for `DE-310#s09-14` only (no task yet) and is not part of this step's done-when; the P-12 cases classify as written (DE-310 as in 4.4; worked example B; `ML-320 \| Slides 1-15`; single-slide input) | 2 |
| S5b Stage 1 UI | `ui/TopicsPage.tsx`, `main.tsx`, `styles.css` | `Page` gains `topics` with nav item; catalog and text modes; onboarding card; accepted unit opens `/labs` with the unit's config; `planned` units show «قيد البناء» | in the browser: both worked examples reach `accepted`; "Computer Vision" shows `needs-confirmation` with chips; accepting DE-310#s09-14 lands on the built failover lab (needs S4); a unit whose lab is not built shows «قيد البناء» and the nearest built lab | 2 |
| S6a Stage 3 logic | `tasks/grade.ts`, `tasks/tasks.ts`, `labs/dist/task.ts`, `core/skills.ts`, `core/careerPaths.ts` | `gradeTask`, ranking, deliverable validators, ledger rule, `SKILLS`, the four paths as data with the added Data Engineer skill, the checkout task | `selfTest()`: reference solution passes, default fails (P-17); ledger gives level 3 for `dist.failover-design`; V-8 passes; **V-5 turns green** (`DE-310#s09-14` is now `ready`) | 2 |
| S6b Stage 3 UI | `ui/TasksPage.tsx`, `main.tsx`, `styles.css` | `Page` gains `tasks` with nav item; ranked task card with reason string, locked and student controls, submit, criteria and deliverable results | in the browser: submitting N=4, S=8, RF=3, QUORUM shows c1-c4 pass with 0.66, 1, 27.78, 2 and updates the ledger | 1.5 |
| S7 Integrate, retire, demo (**M1**) | `main.tsx`, `styles.css`, `public/manus-routes.json`, `index.html`, `core/demoFixture.ts` | edits below; `/lectures` and `/tutor` redirect; `CareerPage` and `AdaptivePage` read the ledger and `core/careerPaths.ts`; new `demoSteps`; remove lecture and quiz code, the `paths` literals and unused icon imports | demo script 5.2 runs end to end, step 05 shows «تم قياس 1 من 5 مهارات»; M-5 dry run; P-05 grep for lecture strings empty | 2.5 |
| S8 CNN lab | `labs/cnn/model.ts`, `labs/cnn/CnnLab.tsx`, `labs/cnn/spec.ts`, `labs/cnn/task.ts`, `labs/cnn/golden.ts` | 2.4.4 + task; image generators | goldens in 2.4.4 pass; `CV-402#s05-14` becomes `ready` and opens from `/topics` | 3 |
| S9a Shared datasets | `labs/shared/datasets.ts`, `labs/shared/churn.ts` | moons, circles, xor, spiral, blobs generators (2.4.3, 2.4.7) and the churn generator (2.5.3), seeded `mulberry32` | generator unit cases: same seed same data; class balance of `churn-synth` matches the reference positive rates 0.114 and 0.122 within 0.01 | 1 |
| S9 NN lab | `labs/nn/model.ts`, `labs/nn/NnLab.tsx`, `labs/nn/spec.ts`, `labs/nn/task.ts`, `labs/nn/golden.ts` | 2.4.3 + task, including the `weightEdits` param (4.4) | I-1 to I-4 pass; the weight edit probe `nn-p4` is replayable headlessly; frame budget met or Worker added; `DL-350#s01-12` becomes `ready`; `ml.logreg` opens the lab with zero hidden layers | 4 |
| S10 Tree lab | `labs/tree/model.ts`, `labs/tree/TreeLab.tsx`, `labs/tree/spec.ts`, `labs/tree/task.ts`, `labs/tree/golden.ts` | 2.4.7 (`plane2d`, `tabular`, `regression1d`) + churn task; imports S9a | tree and `regression1d` goldens and churn thresholds reproduce; `ML-320#s01-15` becomes `ready`; `ml.linreg` opens `regression1d` | 4 |
| S11 RNN lab | `labs/rnn/model.ts`, `labs/rnn/RnnLab.tsx`, `labs/rnn/spec.ts`, `labs/rnn/task.ts`, `labs/rnn/golden.ts` | 2.4.5 + task | RNN goldens reproduce, including `ratio15` for the three ticket configurations; `DL-350#s21-30` becomes `ready` | 3 |
| S12a NLP data | `labs/nlp/corpus.ts` | the 40-sentence corpus and the 100 ticket texts (60 train, 40 held-out), team-written | corpus invariants (counts, class balance, language mix) pass | 1 |
| S12b NLP lab | `labs/nlp/model.ts`, `labs/nlp/NlpLab.tsx`, `labs/nlp/spec.ts`, `labs/nlp/task.ts`, `labs/nlp/golden.ts` | 2.4.6 + task | invariants pass; thresholds calibrated (P-17); `NLP-410#s03-12` becomes `ready` | 3 |
| S13 Offline fonts | `styles.css` and 4 files `public/fonts/*.woff2` (IBM Plex Sans Arabic 400, 500, 600, 700) | add `@font-face` rules, remove the Google `@import` (R10); numeric and Latin technical text falls back to `ui-monospace` instead of IBM Plex Mono (an optional S13b adds Mono files); confirm the used weights first with `grep -o 'font-weight: *[0-9]*' src/styles.css` | page renders with the network off (P-19) | 0.5 |
| S14 Hardening | `vite.config.ts`, `index.html`, `styles.css`, `core/selfTest.ts` | CSP headers (`font-src 'self'` is safe because S13 already removed the external stylesheet), `prefers-reduced-motion` rule, error boundary around lab cards | S-7 and S-9 hold; no CSP violation in the browser console on any page | 1.5 |
| S15 Evaluation and rehearsal | `core/telemetry.ts`, `ui/TasksPage.tsx`, `core/selfTest.ts` | event export button, M-4 timing marks, 30-run rehearsal log | M-4 and M-5 recorded | 2 |
| S16 Trend and platform evidence pass (optional, human) | `core/profile.ts` | for each of the 10 trend tags, a team member opens and reads public sources and records at least three (title, URL, retrieval date, reader) in `TREND_EVIDENCE`; a tag with fewer stays unverified. In the same sitting the member who owns the task (per the roles line) opens one specific public Kaggle competition or Hugging Face page per `platformStyle` task, checks the licence, and only then may `inspiredBy` be added to that task in its `task.ts` (a separate commit, outside the 5-file budget of this step, because it edits the task files) | V-7 passes; the badge on each verified tag lists its sources; unverified tags keep «اتجاه غير موثّق بعد»; each `inspiredBy` entry has `verifiedByTeam: true` and a recorded reader | 1.5 |

M1 (S1-S7, S3a/S3b and S5a/S5b/S6a/S6b counted separately) is about 20.5 pd (S0 adds 0.5); S8-S16 add about 25 pd. If time is short the cut line is fixed and visible: **Must** = S1-S7; **Should** = S8, S9a and S9; **Could** = S10, S11, S12a, S12b, S16. S13 and S14 are required before any demo that runs without the network. Sections 2.4.3-2.4.7 remain valid specifications either way, but the demo then states which labs are built; `ml.linreg` and `ml.overfitting` have no lab until S10, so until then the Topics page shows those two nodes as concept cards with the nearest available lab.

**Parallelisation after the contract freeze at S1 (suggested roles, `[A-12]`):** A: S2, S3a, S3b, S7; B: S4, S6a, S6b (S4 starts when S3b merges, so B writes the dist model against the S1 types while A finishes S3b); C: S5a (starts right after S1; it needs neither S3 nor S4), S5b, S9a, S9, S10; D: S8, S11, S12a, S12b. Contract changes after S1 require editing `core/types.ts` and the other three people's review. Calendar: this document does not claim M1 before 2027-01-09 (the 14.5 pd chain above is longer than the 9 days left); which subset, if any, is shown on that date is O-15.

**`main.tsx` edit list** (line numbers as of 2026-12-31; the step that makes each edit is in the first column):

| Step | Symbol | Line | Change |
|---|---|---|---|
| S3b, S5b, S6b, S7 | `Page` | 43 | S3b adds `'labs'`; S5b adds `'topics'`; S6b adds `'tasks'`; S7 removes `'lectures'` and `'tutor'`. Final: `'dashboard' \| 'plan' \| 'topics' \| 'labs' \| 'tasks' \| 'adaptive' \| 'career' \| 'demo'` |
| S2 | `Course.prereq` and `courses` | 46-62 | `prereqs: string[]`; the data is not changed (MLO-401 `['ML-320']`) unless O-6 says otherwise |
| S3b, S5b, S6b, S7 | `navItems` | 64-71 | each step adds its own item: `labs` «مختبر المحاكاة», `topics` «ماذا درست اليوم؟», `tasks` «مشاكل من الواقع»; S7 removes `lectures` and `tutor` and relabels `adaptive` «خريطة الفجوات» |
| S7 | `demoSteps` | 73-79 | table in 5.2 |
| S3b, S5b, S6b, S7 | `pageFromPath` | 81-85 | each step adds its path; S7 maps `/lectures` -> `topics`, `/tutor` -> `labs` |
| S7 | `paths` | 87-91 | moved to `core/careerPaths.ts`; `main.tsx` imports it; the `match` literals are deleted |
| S3b, S5b, S6b, S7 | state in `App` | 138-148 | `session` is added in S3b, `profile` in S5b, `ledger` in S6b; S7 removes `lecturePlaying`, `lectureProgress`, `quizAnswered`, `quizScore` |
| S7 | `renderPage`, `advanceDemo`, `selectStep` | 171-200 | rewritten; fixtures per step (`renderPage` also gains one case per new page in S3b, S5b, S6b) |
| S7 | imports | 5-40 | remove `Video`, `UploadCloud`, `Pause`, `ExternalLink`, `CircleHelp` if unused (`noUnusedLocals` is off, R3, so verify with grep) |
| S7 | `DashboardPage` | 250-308 | replace lecture action items and the literal `12 / 18` numbers |
| S7 | `LecturesPage`, `TutorPage` | 323-340 | delete |
| S7 | `AdaptivePage`, `CareerPage` | 342-357 | read the ledger and the path data; remove literal percentages |
| S7 | search placeholder | 232 | «ابحث في خطتك أو موضوعاتك» |

---

## 7. Open Items (isolated; nothing below is decided by this document)

| Id | Question for the user | Default this document used | What changes if the answer differs |
|---|---|---|---|
| **O-1** | Hugging Face or Higgsfield AI (the draft said "Higgs Field")? | Hugging Face (model and dataset hub, fits "benchmark ecosystems"); Higgsfield AI appears to be a generative-media product `[VERIFY]` | one value of `inspiredBy.platform`; no V1 behaviour changes because V1 makes no platform calls |
| **O-2** | GP1/GP2 handling: O-A, O-B or O-C (1.5)? May GP1 forms and reports be edited, and which Arabic and English titles go on them? Decide by 2027-01-02 for a 2027-01-04 freeze | none chosen | report text and forms only; this architecture is unchanged |
| **O-3** | Packages: V1 as written needs none. Accept zero new dependencies, or approve exactly one devDependency (for example a test runner) | zero | the self-test harness in `core/selfTest.ts` would be replaced by a runner; step contents unchanged |
| **O-4** | `[A-1]` Arabic tagline text; `[A-4]` the list of V1 IT majors (the repo names only AI & Data Science) | the draft tagline in 1.1; AI, Data Science, Computer Science | strings only |
| **O-5** | `[A-5]` Real course codes and slide ranges for the six units; DL-350 and NLP-410 are demo-only codes | demo-authored | catalog data only |
| **O-6** | `[A-3]` MLO-401 prerequisites in the real AAU plan (the repo has only ML-320, R5, R6) | no data change: demo step 02 defers ML-320, which is true in the repository data (R5); the old DE-310 narrative is dropped | if the real plan requires DE-310 for MLO-401, add it to `prereqs` (one data line) and the presenter may use the DE-310 deferral instead; if not, nothing changes |
| **O-7** | `[A-6]` Churn cost ratio FN:FP = 100:10 is an assumed business parameter | 100:10 | one task constant |
| **O-8** | `[A-8]` May V2 read a PDF text layer for Stage 1? (video, ASR and frame OCR remain retired) | yes, V2 only | V2 section 4.6 only |
| **O-9** | `[A-9]` What does "ChatGPT-style" require in V1: the conversational shell with closed intents (as designed) or free-text LLM answers during the demo? | closed intents plus templated narration (D-2) | adding V2 narration earlier, with the GPU and network risk named in R14 |
| **O-10** | `[A-2]`, `[A-7]`, `[A-10]` Trend verification process for the tag lists (step S16 proposes at least three dated public sources per tag); embedding model for V2 | all trends unverified and labelled so until S16 | V2 and UI badge only |
| **O-11** | `[A-11]` Evaluation with participants: sample size, recruitment, department ethics, who signs off | protocol only | GP2 plan |
| **O-12** | `[A-12]` Team velocity and roles | guesses in section 6 | schedule only |
| **O-13** | Confirm Vite (not Next.js as in `docs/architecture.md`, R11) is the target front end | Vite | update `docs/architecture.md` (ask-first) |
| **O-14** | `[A-13]` Career path data: may the Data Engineer path gain one skill, «Distributed Systems Design»; are the `target` values 3 (core) and 2 (supporting) acceptable; should an NLP path be added (the repo has none) | one added skill, targets as in 2.5.4, no NLP path (those skills listed under «مهارات أخرى») | `core/careerPaths.ts` data only |
| **O-15** | Which demo is shown on 2027-01-09: (a) the existing prototype unchanged plus this document as the GP2 design, (b) a partial slice (the 14.5 pd chain is longer than the 9 days left, so at most the early steps S1-S4 could be shown, if the team chooses to try), or (c) a recorded or click-through mock-up? Depends on O-2 | (a), no code promised before the defense | only which steps are scheduled first; the architecture is unchanged |

Assumption index: **A-1** Arabic tagline; **A-2** the five interest chips and their trend tags are the right V1 set; **A-3** whether the real AAU plan has DE-310 as a prerequisite of MLO-401 (the repository says only ML-320); **A-4** IT major list; **A-5** demo course codes and slide ranges; **A-6** cost ratio; **A-7** trend tags unverified; **A-8** PDF text layer in V2; **A-9** meaning of "ChatGPT-style"; **A-10** embedding model for V2; **A-11** evaluation logistics; **A-12** velocity and roles; **A-13** career path data (one added skill, targets, no NLP path); **A-14** the `platformStyle` archetype sentences (2.5.3) describe a workflow similarity only and must be re-read by the team before the demo.

---

## Appendix A. Acceptance checks (pass/fail)

Document-to-brief traceability: section 1 covers the keep/retire/new map (1.3) and the HANDOFF impact (1.5); section 2 covers Stage 1 (2.3), Stage 2 for the five required domains (2.4.2-2.4.6) plus the example format (2.2, 2.4.7), and Stage 3 (2.5); section 3 covers interest and V2; section 4 holds `SlideTopicUnit`, `SimulationConfig`, `MarketGapTask` and the stack mapping; section 5 holds metrics and the 5-step demo; section 6 the file plan; section 7 isolates `[A-n]` and `O-n`. Retired modules are listed in 1.3; Advising is kept in 1.3 and 1.4; the V1 IT-only versus V2 boundary is in 3.2 and 3.3.

Product checks (run in the steps named):

| Id | Check | How | Pass rule | Step |
|---|---|---|---|---|
| P-01 | Advising import boundary | `grep -rE "from '\.\./(labs\|tasks\|ui)" prototype/src/advising` | no output | S2 |
| P-02 | No generative code in Advising | `grep -rEi "llm\|ollama\|fetch\(" prototype/src/advising` | no output | S2 |
| P-03 | What-If is computed | unit cases M-2 | all pass; output names the rule | S2 |
| P-04 | Dashboard numbers derive from data | change a course status in data; numbers change | yes | S2 |
| P-05 | Retired strings gone | `grep -rEi "lecture\|ASR\|whisper\|محاضر" prototype/src prototype/index.html prototype/public` | only the retirement-related comments or none | S7 |
| P-06 | Determinism | `grep -rn "Math.random" prototype/src/labs prototype/src/core` | no output | each lab step |
| P-07 | No dynamic code | `grep -rnE "eval\(\|new Function\|dangerouslySetInnerHTML" prototype/src` | no output | S3a on |
| P-08 | No runtime network in kernels | `grep -rn "fetch(" prototype/src/labs prototype/src/tasks prototype/src/core` | no output (telemetry upload is V2) | each step |
| P-09 | Normalization idempotent | property test over the 40-sentence corpus | `norm(norm(x)) === norm(x)` | S5a |
| P-10 | Goldens | `selfTest()` | G1-G5, conv, tree, `regression1d`, RNN goldens within tolerance | S4, S8-S11 |
| P-11 | Invariants | `selfTest()` | each lab's invariant list passes | S4, S8-S12 |
| P-12 | Classifier unit tests | the 4.4 example, worked example B (`"Machine Learning, Slides 1-15"` -> ML-320, five `ml.*` nodes at 5.0, `accepted`), `ML-320 \| Slides 1-15` (five nodes at 4.0, `accepted`), single-slide input `DE-310 slide 10` (range 10-10, `rangeSource: parsed`), the half-overlap input ("Machine Learning, Slides 8-22" -> 3.13, `needs-confirmation`), the "Computer Vision" input, an out-of-taxonomy input | decisions `accepted`, `accepted`, `accepted`, `accepted`, `needs-confirmation`, `needs-confirmation`, `unrecognized`; scores within 0.01 | S5a |
| P-13 | Validators | V-1 to V-10 over all registered configs, units, tasks, tags, paths | zero errors | each step |
| P-14 | Career honesty | every displayed level has at least one ledger evidence item; every `PathSkillRef.skillIds` entry exists in `SKILLS` | true | S6a, S7 |
| P-15 | Probe truth | run each probe both ways, compare to displayed correctness | identical | each lab step |
| P-16 | Intent grammar | 20 Arabic and English phrases per lab (including 5 unmatched) | matched phrases map correctly; unmatched give the `system` reply, never a guess | S3a, S4 |
| P-17 | Task calibration | reference solution passes all required criteria; default config fails at least one | both hold, thresholds then frozen | S6, S8-S12 |
| P-18 | V2 extensibility | add a dummy `finance` major, a dummy kernel folder and one task JSON | loads and grades with zero edits under `core/`, `ui/LabShell.tsx`, `tasks/grade.ts` | S15 |
| P-19 | Offline | disable the network, run the demo | all five steps work, fonts match after S13 | S13 |
| P-20 | RTL charts | screenshot each chart in RTL page | axes left-to-right, Latin terms isolated | each lab step |
| P-21 | Reduced motion | OS setting on | no non-essential animation | S14 |
| P-22 | Retired and kept map | `git diff --stat` for S7 | lecture code deleted, advising present | S7 |

---

## Appendix B. Reviewer attack register

| # | Attack | Answer in this document |
|---|---|---|
| 1 | "ChatGPT-style without an LLM is a mislabel." | 2.4.1 defines the V1 meaning exactly, gives the reason (R14) and isolates the question as O-9; V2 narration is bounded by the metrics JSON |
| 2 | "Where is the AI in an AI project?" | the kernels *are* ML (backpropagation, CART, recurrent dynamics, TF-IDF) running live, plus a classifier and a skill-gap model; generative AI is deliberately kept out of the demo path and of Advising |
| 3 | "TensorFlow Playground and CNN Explainer already exist." | 5.1 names them as prior art to verify and limits the claim to the curriculum-bound integration |
| 4 | "The pivot lands 9 days before the defense." | 1.5 gives facts, three options, no decision, and a decision date |
| 5 | "Retiring the lecture work wastes it." | 1.5 lists what is reusable and how to present the pilot honestly |
| 6 | "Task grading is fake or rigged." | 2.5.3 gives verified reference solutions and failing defaults for three tasks, a calibration rule for the rest, and states synthetic-data limits |
| 7 | "You claim Kaggle/Hugging Face integration." | 2.5.2: none in V1; `inspiredBy` only after verification; O-1 isolates the name |
| 8 | "Skill percentages are invented." | 2.5.4: ledger rule, `unassessed` state, coverage shown; the literal percentages in R9 are removed |
| 9 | "Trends are invented." | trend evidence gate and visible «غير موثّق» badge; no market statistic asserted |
| 10 | "Six labs are too much for four students." | 6: vertical slice first, explicit Must/Should/Could cut line, per-step caps |
| 11 | "The demo will crash or need the internet." | 4.5 S-1..S-10, R10/R11 fixes, `selfTest()`, reset, fixtures, offline check P-19 |
| 12 | "LLM-generated specs are an XSS vector." | D-1, S-1..S-3: closed schemas, validators, no dynamic code |
| 13 | "Advising is not really separate or deterministic." | R6/R7 admit the current state; 1.4 and S2 fix it with grep-enforced checks |
| 14 | "The schema will break for other majors." | 3.3: generic types, registry, check P-18 |
| 15 | "Unpinned `latest` dependencies will break the build." | R2: lockfile is tracked; use `npm ci`; no new packages |
| 16 | "Floating-point makes golden tests flaky." | 4.5 tolerances and stated cross-engine caveat |
| 17 | "Arabic RTL charts with Latin terms will garble." | S-8 and P-20 |
| 18 | "Your numbers are fabricated." | every number is a constant, a labelled reference computation reproducible from the stated formulas, or a labelled proposed target; no measured result exists |
| 19 | "The headline action, stopping node 1, would be a no-op because the lab opens failed." | 2.4.2: the lab opens with `failed` = []; validator V-10 rejects any probe whose `change.from` is not the value in force |
| 20 | "The user's own example, `Machine Learning, Slides 1-15`, cannot reach a unit." | 2.3: slide-range parsing, `CourseAlias` resolution and worked example B, reproduced by check P-12 |
| 21 | "Linear regression and the career skill names have no home." | 2.4.7 `regression1d` with goldens; 2.5.4 `SKILLS` plus `core/careerPaths.ts` built from the repository's own `paths` data |
| 22 | "`ratio` in the RNN criteria is undefined." | 2.4.5: `ratio(d) = sens(d) / sens(1)`; the goldens were re-computed under that definition |
| 23 | "S4 cannot mount the lab: the file list omits what must change." | S4 now lists `labs/dist/spec.ts` (edited to add `kernel`, `Component`, `goldens` to `labModule`); registry and `LabShell` need no change (4.3 `LabModule`, section 6) |
| 24 | "Validators cannot pass before all labs exist." | V-5 is staged by derived `unitStatus` and one fixed `REQUIRED_READY` unit; V-9 defines "known" with `DEMO_ONLY_COURSES`; each lab step states which unit it makes ready |
| 25 | "The What-If demo only works if you invent a prerequisite." | demo step 02 defers ML-320, true in the repository data; DE-310 shows an honest "no impact"; O-6 says what changes if the real plan differs |
| 26 | "Nothing in V1 touches Kaggle or Hugging Face." | `platformStyle` badge and `workflowTransferAr` ship with four tasks (archetype labels, no data, no URLs); `inspiredBy` needs a recorded human check in S16 |
| 27 | "Tuning weights is not representable in the schemas." | `weightEdits` param (5-tuples), `weight-edit` control, probe `nn-p4`, JSON in 4.4 |
| 28 | "The brief's own input `ML-320 \| Slides 1-15` abstains, and the range regex contradicts the text." | prior is +4 (equals the threshold), raw-text range parsing with optional second number, 0/0 defined as no prior; P-12 covers four accepted inputs and the abstentions |
| 29 | "The critical path and calendar disagree." | section 6 dependency graph with real edges, critical path 14.5 pd, no claim of M1 before 2027-01-09, O-15 |
