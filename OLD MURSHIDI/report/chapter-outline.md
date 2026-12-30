# Graduation Project 1 - report outline (from the official template)

Template: `Graduation_Project_1_TEMPLATE.docx` (Part One: Chapters 1-3, Proposal; IEEE references; Times New Roman).
Front matter to fill: title (26 pt bold caps), students, supervisor, abstract (150-250 words + 3-5 keywords),
acknowledgment, abbreviations, auto-generated TOC / list of tables / list of figures (update fields with F9).
Do not claim results that have not been measured.

## Chapter 1 - Introduction  (owner: Ahmed)
| Template section | What we put | Status |
|---|---|---|
| Overview and Background | EdTech + academic advising + AI over lectures; why a data-driven solution | to write |
| Problem Statement | Disconnected tools; no link between plan, understanding and job market; LLMs mixing text with rules; code-switched Arabic-English lectures | content ready (proposal) |
| Objectives and Research Questions | 6 objectives from Form_01, each with a measurable criterion (WER, recall@k, rule-test pass rate). Needs a real research question | **needs RQ** |
| Research Strategy (Framework) | ML lifecycle / CRISP-DM for the AI parts + iterative software development for the platform (hybrid project) | to decide |
| Scope and Boundaries | 1 study plan, 2-3 courses, short lecture sample, 2 career paths; planned vs done; Project 2 contents | content ready |
| Gantt Chart | Dec 2026 - Jan 2027 for Project 1, then Project 2 | to draw |
| Project Outline | one paragraph per chapter | to write |

## Chapter 2 - Literature Review  (owner: Hesham)
| Template section | What we put | Status |
|---|---|---|
| Overview | lecture summarization, RAG in education, speech recognition, degree planning, skills taxonomies | to write |
| Related Work | per study: objective, data, method, evaluation, results, limitations | paper table in progress |
| Comparison table (study, dataset, method, validation, metrics, results, relevance) | seeds from the advisory report: SlideSpeech, SAGE, ArzEn, Mixat, NotebookLM, Stellic, study modes | seeds only, verify each source |
| Challenges and Limitations | code-switching, unsourced LLM output, privacy of recordings, compute cost | to write |
| Critical Evaluation and Gap | gap: no Arabic-English lecture tool that is plan-aware and cites sources | to write |
| Summary | justifies the methodology | to write |

## Chapter 3 - Data and Methodology  (owners: Zaid, Ibraheem, Ahmed)
This template is data-centric. For an application project, each data section still needs real content.
| Template section | What we put | Owner |
|---|---|---|
| Overview, Methodology Process (+ diagram) | ML lifecycle + software lifecycle; reuse `docs/diagrams/architecture` | Zaid |
| Data Availability | lectures (permission!), AAU study plan, ESCO / O*NET (licenses), course PDFs | Zaid |
| Data Collection and Dataset Description | source, volume, licence/consent, data dictionary for each of the 4 data sources | Ahmed + Ibraheem |
| Exploratory Data Analysis | lecture sample: duration, speech vs silence, term frequency, Arabic/English ratio; study-plan graph stats | Ibraheem + Ahmed |
| Data Preprocessing and Feature Engineering | audio extraction, scene detection, OCR cleaning, chunking, embeddings | Ibraheem |
| Validation Design | WER on a hand-corrected transcript, recall@k for retrieval, rule-engine test cases, no leakage between sample and test | Hesham (metrics) |
| Modeling or Analytical Approach | faster-whisper, slide-anchored correction, RAG, skill-gap set difference | Ibraheem + Ahmed |
| Tools, Reproducibility, Deployment | Python, FastAPI, Postgres/pgvector, Docker, seeds, versions; functional and non-functional requirements for the software part | Zaid |

## What this changes in the plan
- Chapter 3 needs **real data work**, not only design: a small lecture sample, a dataset description, and a basic EDA. The 30-minute Whisper experiment becomes the first EDA/validation material.
- A research question is required in Chapter 1 (the advisory report flagged its absence).
- Gantt chart and abbreviations list are part of the deliverable.
