# Murshidi AI — System Architecture (draft v1, Graduation Project 1)

## Principles
1. **Deterministic vs generated:** academic decisions (prerequisites, hours, what-if) come only from the rule engine. LLMs write text only, never decide eligibility.
2. **Every generated claim is sourced:** answer/summary items carry `source_id` + page or timestamp. No source, no claim ("not enough evidence").
3. **One backend, one database, one worker:** fewest moving parts for a 4-person team.
4. **Local-first demo:** the whole system runs on one machine with `docker compose`; hosted mode is optional.

![Architecture diagram](diagrams/architecture.png)

Source: `tools/make_architecture_diagram.py` generates `diagrams/architecture.html` (open in a browser; follows light/dark theme).

## Diagram (Mermaid, same content)

```mermaid
flowchart TB
  subgraph Client["Client (browser)"]
    UI["Next.js / React - Arabic RTL + English"]
    VOICE["Voice assistant (Web Speech API, optional)"]
  end

  subgraph API["Backend - FastAPI (single service)"]
    PLAN["Planner module<br/>Rule engine + what-if (deterministic)"]
    LEC["Lecture module<br/>upload, job status, summaries"]
    TUTOR["Tutor module<br/>RAG + quizzes + weak-topic stats"]
    CAREER["Career module<br/>skill-gap = student skills - path skills"]
    LLMGW["LLM gateway<br/>local (Ollama) or free-tier API"]
  end

  subgraph DATA["Data - PostgreSQL + pgvector"]
    PG[("Users, study plan,<br/>courses, quiz results")]
    VEC[("Chunks + embeddings<br/>with source + timestamp")]
    JOBS[("jobs table (queue)")]
    SKILLS[("ESCO / O*NET skills<br/>(static import)")]
  end

  FILES[("File storage<br/>videos, slides, PDFs")]

  subgraph WORKER["Lecture worker (GPU machine, polls jobs)"]
    P1["FFmpeg: audio + frames"] --> P2["PySceneDetect: slide changes"]
    P2 --> P3["OCR: slide text"]
    P1 --> P4["faster-whisper: speech to text"]
    P3 --> P5["Slide-anchored correction<br/>(slide terms fix transcript)"]
    P4 --> P5
    P5 --> P6["Time alignment + chunking"]
    P6 --> P7["Summary (LLM) + embeddings"]
  end

  UI --> API
  VOICE --> UI
  PLAN --> PG
  LEC --> FILES
  LEC --> JOBS
  TUTOR --> VEC
  TUTOR --> LLMGW
  CAREER --> SKILLS
  CAREER --> PG
  JOBS -.polled by.-> WORKER
  WORKER --> FILES
  P7 --> VEC
  P7 --> LLMGW
```

## Components

| Component | Tech | Role |
|---|---|---|
| Web UI | Next.js (React), RTL, i18n | Dashboard, planner, lecture viewer, tutor, careers |
| Voice assistant | Web Speech API | Navigation commands only; optional, off by default |
| Planner | Python (pure functions) + tests | Prerequisite graph, remaining courses, what-if; fully unit-tested |
| Lecture module | FastAPI | Upload, create job, serve summaries with timestamps |
| Lecture worker | faster-whisper, FFmpeg, PySceneDetect, OCR | Runs on the GPU machine; pulls jobs, no inbound ports |
| Tutor | RAG on pgvector, LLM | Cited answers, quizzes, per-topic results |
| Career | SQL set difference + LLM explanation | Skill gaps for 2 paths (Data Engineer, MLOps) |
| LLM gateway | Ollama or free-tier API | One interface so the model can be swapped |
| Database | PostgreSQL + pgvector (Supabase or local) | Relational data, vectors, job queue |

## Deployment modes
- **Demo (default for the committee):** `docker compose up` on one laptop/lab machine: UI, API, Postgres, worker. No internet dependency for the demo.
- **Hosted (optional):** UI on Vercel, API + DB on Supabase/Render, worker on the lab GPU polling the jobs table over outbound connections.

## Data flows
1. **Plan:** student plan -> rule engine -> eligible/blocked courses with the rule that caused it.
2. **Lecture:** upload -> job -> worker pipeline -> transcript + slide text aligned by time -> summary + embeddings -> viewer shows each point with its timestamp.
3. **Ask/quiz:** question -> vector search over course chunks -> LLM answers only from retrieved chunks, cites them -> quiz result stored per topic.
4. **Career:** quiz weak topics + chosen path -> skill gap -> roadmap text (LLM) from ESCO/O*NET entries.

## Out of scope for Project 1
Full implementation, evaluation results, and deployment hardening belong to Graduation Project 2.
