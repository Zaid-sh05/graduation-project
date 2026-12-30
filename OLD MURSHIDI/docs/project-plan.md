# Murshidi AI - Plan for Graduation Project 1 (to 15 Jan 2027)

**Required deliverable for Project 1: exactly 3 chapters - 1. Introduction, 2. Related Works, 3. Methodology.**
Everything else (results, conclusion, remaining sections, full implementation) is delivered in Project 2.
The prototype and the proof of concept are *supporting material* for the Methodology chapter: do them only as far as they strengthen the chapter, never at the cost of writing it. Dates match Form_02.

## Start here (first 72 hours, before 22 Dec)

| # | Task | Owner | Why first |
|---|---|---|---|
| 1 | **30-minute proof of concept:** run faster-whisper on a 4-6 min Jordanian lecture, count the errors on technical terms | Ibraheem | Decides whether slide-anchored correction (our algorithm) is worth building. Everything in Methodology depends on it |
| 2 | **Get written permission** to use 2-3 recorded lectures | Zaid (ask Dr. Hossam) | Biggest non-technical risk: no lecture data = no demo |
| 3 | **Paper list:** 10-15 papers (lecture summarization, RAG for education, Arabic-English ASR, slide-aware ASR such as SlideSpeech) in one table: title, year, what it does, gap | Hesham | Feeds Related Work and Introduction |
| 4 | **Introduction draft:** problem, objectives, scope, contributions (1 page) | Ahmed | Unblocks everyone; fixes the "research question" the advisory report said was missing |
| 5 | **Report skeleton + shared template** (chapters, citation style, figure numbering) in the repo | Zaid | Four people writing = one format from day 1 |

## Timeline

| Deadline | Deliverable | Done when |
|---|---|---|
| **22 Dec** (Analysis) | Introduction v1, paper table, PoC result, lecture permission | Research question and contribution stated in 2 sentences; PoC number exists (even if bad) |
| **29 Dec** (Design) | Related Work v1; architecture (docs/architecture.md) frozen; rule-engine data model; DB schema | Every Methodology section has a diagram or table; no open design question |
| **7 Jan** (Methodology) | Methodology chapter full draft (optional if time: small prototype, PoC on 2 lectures) | Supervisor can read the chapter without asking what a box means |
| **12 Jan** (Verification) | Supervisor feedback fixed in all 3 chapters; consistency pass (terms, figures, citations) | The three chapters read as one document |
| **15 Jan** (Delivery) | **Report: Introduction, Related Works, Methodology** + slides | Rehearsed 2 times |

## Who owns which chapter section
- **Hesham:** Related Work; evaluation metrics (WER, faithfulness, recall@k).
- **Ahmed:** Introduction; Methodology - rule engine and Career Pathfinder.
- **Ibraheem:** Methodology - lecture pipeline (STT, OCR, slide-anchored correction).
- **Zaid:** Methodology - system architecture, data layer; prototype; repo and report template.

## What to cut if time runs out (in this order)
0. Prototype and extra PoC runs (supporting material only).
1. Voice assistant (move to Project 2).
2. Career Pathfinder depth: keep 1 path (Data Engineer).
3. Adaptive learning beyond simple per-topic scores.
Never cut: rule engine, lecture pipeline PoC, Related Work.

## Risks
| Risk | Mitigation |
|---|---|
| No permission for lecture recordings | Ask this week; fallback: record our own short lecture |
| Whisper too weak on Arabic-English mix | That is the finding: report it, motivates slide-anchored correction |
| Only 4 weeks, holidays and exams | Freeze design on 29 Dec; no new ideas after that |
| 4 writers, 4 styles | Template on day 1; one person (Zaid) merges |
| Laptop limits (6 GB VRAM, 15.6 GB RAM) | Whisper small/medium locally; heavy runs on the lab RTX 4080 |

## Not for Project 1
Full backend, deployment, user study, final results, conclusion.
