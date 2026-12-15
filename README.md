# Murshidi AI — مرشدي

**An intelligent platform for academic planning, lecture understanding, and career guidance.**
منصة ذكية للتخطيط الأكاديمي وفهم المحاضرات وتوجيه المسارات المهنية.

Graduation project — B.Sc. Data Science & Artificial Intelligence, Amman Arab University (2025/2026).
Supervisor: Dr. Hossam Almahasneh.

## What it does

A bilingual (Arabic/English) web platform that connects what a student studied, what they understood, and what the job market needs:

| Module | Purpose |
|---|---|
| Academic planner | Rule-based prerequisite checks and "what if" simulations |
| Lecture intelligence | Speech-to-text + slide OCR into time-stamped, sourced summaries |
| Learning assistant | RAG over course material, with topic-level quizzes |
| Career Pathfinder | Skill-gap analysis against ESCO / O*NET |
| Voice assistant (optional) | Hands-free page navigation for accessibility |

Design principle: deterministic academic rules are kept separate from AI-generated text, and every generated output points to its source.

## Team

| Name | ID |
|---|---|
| Hesham Mohammad Isaid Yehya | 202320712 |
| Ibraheem Basheer Adnan Shraiteh | 202310794 |
| Zaid Mohammad Ahmad Alshobaki | 202420491 |
| Ahmed Nibras Ahmed Abu Mallooh | 202311088 |

## Repository layout

```
docs/                                 Committee proposal and independent advisory-board report
filled-reports/                       Completed, submitted reports
raw-reports-and-weekly-followup/      Drafts and weekly follow-up forms
prototype/                            React + TypeScript + Vite demo (static demo data)
```

## Run the prototype

```bash
cd prototype
npm install
npm run dev      # http://localhost:3000
npm run build
```

The prototype is a demo with sample data only. It does not perform official registration or graduation-eligibility checks.

## Status

Prototype stage. See `docs/` for the proposal and the advisory recommendations.
