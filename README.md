# Murshidi-AI — مرشدي

**Bridging The Gap Between Academia And Real World**
نجسّر الفجوة بين ما يُدرَّس في الجامعة وما تطلبه الشركات.

Graduation project — B.Sc. Data Science & Artificial Intelligence, Amman Arab University (2026/2027).
Supervisor: Dr. Hossam Almahasneh.

## The idea

IT graduates meet a gap between lecture slides and real company problems. Murshidi-AI turns every topic a student studies into hands-on practice, then into a company-style problem, and records the evidence as skills:

```
Topic intake  ->  Simulation lab  ->  Company task  ->  Skill ledger  ->  Career Pathfinder
(course +         (chat-style shell,   (same lab, hidden   (levels only where   (readiness shown
 slide range)      parameters you       scenarios, graded   evidence exists)     with coverage)
                   change and observe)  by criteria)
```

| Module | Purpose |
|---|---|
| Academic Advising | Rule-based prerequisite checks and What-If simulation. Deterministic: no generative AI writes here. |
| Topic intake (Stage 1) | Student enters a course and slide range; a rule-based classifier maps it to concepts. |
| Simulation lab (Stage 2) | Six parameterized labs: cluster failover, neural network, convolution, RNN hidden state, text understanding, decision tree. |
| Company tasks (Stage 3) | Kaggle- and Hugging Face-style problems on synthetic data, graded by fixed criteria. |
| Career Pathfinder | Skill-gap view against career paths; a skill shows a level only when the ledger holds evidence. |

Version 1 targets IT students (AI, Data Science, CS). Other majors are a V2 extension through data, not code.
Retired from the earlier direction: lecture video slicing, lecture speech-to-text, static quizzes (kept in `OLD MURSHIDI/`).

## Team

| Name | ID |
|---|---|
| Hesham Mohammad Isaid Yehya | 202320712 |
| Ibraheem Basheer Adnan Shraiteh | 202310794 |
| Zaid Mohammad Ahmad Alshobaki | 202420491 |
| Ahmed Nibras Ahmed Abu Mallooh | 202311088 |

## Repository layout

```
docs/                                 Current design, workflow, project summary, supervisor brief
report/                               Official GP1 template (new chapters are written from it)
filled-reports/                       Updated forms and reports (the earlier versions are in OLD MURSHIDI/)
raw-reports-and-weekly-followup/      Blank forms
prototype/                            React + TypeScript + Vite demo (sample data only)
tools/                                Scripts that fill forms and build figures
OLD MURSHIDI/                         Everything from the earlier lecture-pipeline direction
```

Start with `docs/pivot-architecture-v2.md` (full design) and `docs/WORKFLOW.md` (plan to the 9 January 2027 defense).

## Run the prototype

```bash
cd prototype
npm install
npm run dev      # http://localhost:3000
npm run build
```

The prototype is a demo with sample data only. It still shows the earlier pages; moving it to the new design follows section 6 of the design document. It does not perform official registration or graduation-eligibility checks.

## Status

Graduation Project 1 (this semester): Introduction, Related Works, Methodology, rewritten around the new direction; defense 2027-01-09.
Graduation Project 2 (second semester): implementation, Results, Conclusion.
