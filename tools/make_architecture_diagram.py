"""Generates docs/diagrams/architecture.html (inline SVG). PNG: see README in docs/diagrams."""
import sys
from xml.sax.saxutils import escape as E
out = sys.argv[1]
S = []
def add(x): S.append(x)

def lane(y, h, label):
    add(f'<rect x="20" y="{y}" width="1360" height="{h}" rx="14" class="lane"/>')
    add(f'<text x="38" y="{y+22}" class="lanelab">{E(label)}</text>')

def icon(kind, x, y, cls):
    c = f'class="ic {cls}"'
    if kind == 'person':
        add(f'<circle cx="{x+12}" cy="{y+7}" r="6" {c}/><path d="M{x+1} {y+26} q0 -11 11 -11 q11 0 11 11z" {c}/>')
    elif kind == 'check':
        for i in range(3):
            add(f'<rect x="{x}" y="{y+i*9}" width="6" height="6" {c}/><line x1="{x+10}" y1="{y+3+i*9}" x2="{x+24}" y2="{y+3+i*9}" {c}/>')
    elif kind == 'video':
        add(f'<rect x="{x}" y="{y+3}" width="24" height="18" rx="3" {c}/><polygon points="{x+9},{y+8} {x+9},{y+16} {x+16},{y+12}" class="icf {cls}"/>')
    elif kind == 'compass':
        add(f'<circle cx="{x+12}" cy="{y+12}" r="11" {c}/><polygon points="{x+12},{y+4} {x+16},{y+12} {x+12},{y+20} {x+8},{y+12}" class="icf {cls}"/>')
    elif kind == 'chat':
        add(f'<rect x="{x}" y="{y+1}" width="24" height="16" rx="4" {c}/><polygon points="{x+5},{y+17} {x+5},{y+24} {x+12},{y+17}" class="icf {cls}"/>')
    elif kind == 'chip':
        add(f'<rect x="{x+4}" y="{y+4}" width="16" height="16" rx="2" {c}/>')
        for i in range(3):
            add(f'<line x1="{x+8+i*4}" y1="{y}" x2="{x+8+i*4}" y2="{y+4}" {c}/><line x1="{x+8+i*4}" y1="{y+20}" x2="{x+8+i*4}" y2="{y+24}" {c}/>')
    elif kind == 'db':
        add(f'<ellipse cx="{x+12}" cy="{y+5}" rx="11" ry="4" {c}/><path d="M{x+1} {y+5} v14 a11 4 0 0 0 22 0 v-14" {c}/>')
    elif kind == 'folder':
        add(f'<path d="M{x} {y+4} h9 l3 3 h12 v15 h-24z" {c}/>')
    elif kind == 'queue':
        for i in range(3):
            add(f'<rect x="{x}" y="{y+i*8}" width="24" height="6" rx="1.5" {c}/>')
    elif kind == 'mic':
        add(f'<rect x="{x+8}" y="{y}" width="8" height="14" rx="4" {c}/><path d="M{x+4} {y+11} a8 8 0 0 0 16 0 M{x+12} {y+19} v5" {c}/>')
    elif kind == 'web':
        add(f'<rect x="{x}" y="{y+2}" width="24" height="19" rx="3" {c}/><line x1="{x}" y1="{y+8}" x2="{x+24}" y2="{y+8}" {c}/>')
    elif kind == 'gear':
        add(f'<circle cx="{x+12}" cy="{y+12}" r="6" {c}/><circle cx="{x+12}" cy="{y+12}" r="10" stroke-dasharray="4 3" {c}/>')

def box(x, y, w, h, cls, title, subs, ic=None, tag=None, dashed=False, star=False):
    d = ' dashed' if dashed else ''
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" class="bx {cls}{d}{" star" if star else ""}"/>')
    if ic: icon(ic, x+12, y+12, cls)
    tx = x+46 if ic else x+14
    add(f'<text x="{tx}" y="{y+30}" class="t1">{E(title)}</text>')
    for i, s in enumerate(subs):
        add(f'<text x="{x+14}" y="{y+56+i*16}" class="t2">{E(s)}</text>')
    if tag:
        add(f'<text x="{x+14}" y="{y+h-12}" class="tag {cls}t">{E(tag)}</text>')

def arrow(pts, label=None, lx=None, ly=None, dashed=False, both=False, anchor='middle'):
    p = ' '.join(f'{a},{b}' for a, b in pts)
    ms = ' marker-start="url(#ah)"' if both else ''
    add(f'<polyline points="{p}" class="ar{" dashed" if dashed else ""}" marker-end="url(#ah)"{ms}/>')
    if label:
        add(f'<text x="{lx}" y="{ly}" class="lb" text-anchor="{anchor}">{E(label)}</text>')

# ---- lanes
lane(20, 150, 'CLIENT  (browser)')
lane(190, 260, 'BACKEND  -  FastAPI, one service')
lane(470, 180, 'DATA')
lane(670, 230, 'LECTURE WORKER  -  GPU machine, only makes outbound connections')

# ---- client
icon('person', 98, 62, 'cli')
add('<text x="110" y="112" class="t2" text-anchor="middle">Student</text>')
arrow([(150, 85), (200, 85)], 'uses', 175, 76)
box(200, 45, 540, 100, 'cli', 'Web UI  -  Next.js / React', ['Arabic (RTL) + English', 'Dashboard · Planner · Lecture viewer · Tutor · Careers'], ic='web')
box(820, 45, 250, 100, 'cli', 'Voice assistant', ['Web Speech API, navigation only', 'Optional, off by default'], ic='mic', dashed=True)
arrow([(820, 95), (740, 95)], 'commands', 780, 86)
box(1110, 45, 250, 100, 'note', 'Demo mode', ['docker compose up', 'everything on one machine'], dashed=True)
arrow([(480, 145), (480, 190)], 'REST / JSON', 490, 172, anchor='start')

# ---- backend modules
M = 235; H = 160
box(60, M, 220, H, 'det', 'Planner', ['Rule engine: prerequisites,', 'hours, what-if scenarios', 'Pure functions + unit tests'], ic='check', tag='DETERMINISTIC - no AI')
box(300, M, 290, H, 'det', 'Lecture', ['Upload video / slides', 'Create job, show job status', 'Serve summaries with timestamps'], ic='video', tag='ORCHESTRATION')
box(610, M, 220, H, 'det', 'Career', ['Skill gap =', 'path skills - student skills', 'AI only explains the gap'], ic='compass', tag='DETERMINISTIC gap')
box(850, M, 220, H, 'ai', 'Tutor', ['RAG over course chunks', 'Cited answers, quizzes', 'Per-topic weak spots'], ic='chat', tag='AI-GENERATED, cited')
box(1120, M, 240, H, 'ai', 'LLM gateway', ['One interface, swappable:', 'Ollama (local) or free-tier API', 'Used by Tutor, Career, summaries'], ic='chip', tag='SWAPPABLE MODEL')
arrow([(1070, 315), (1120, 315)], 'prompt', 1095, 305, both=True)

# ---- data
D = 510; DH = 90
box(60, D, 220, DH, 'data', 'Relational tables', ['Users · study plan · courses', 'Quiz results'], ic='db')
box(300, D, 135, DH, 'data', 'Files', ['videos, slides, PDFs'], ic='folder')
box(455, D, 135, DH, 'data', 'Jobs queue', ['table: status, result'], ic='queue')
box(610, D, 220, DH, 'data', 'Skills (ESCO / O*NET)', ['Imported once, read-only'], ic='db')
box(850, D, 220, DH, 'data', 'Vectors (pgvector)', ['Chunks + embeddings', 'with source + timestamp'], ic='db')
add('<text x="1120" y="545" class="t2">One database holds relational</text><text x="1120" y="561" class="t2">data, vectors and the job queue.</text><text x="1120" y="577" class="t2">No Redis, no Celery.</text>')
arrow([(170, 395), (170, 510)], 'plan, rules', 180, 455, anchor='start', both=True)
arrow([(367, 395), (367, 510)], 'upload', 377, 455, anchor='start')
arrow([(522, 395), (522, 510)], 'enqueue', 532, 455, anchor='start')
arrow([(720, 395), (720, 510)], 'gap query', 730, 455, anchor='start')
arrow([(960, 395), (960, 510)], 'top-k search', 970, 455, anchor='start')

# ---- worker
steps = [
 ('1  Poll job', ['every 5 s, outbound', 'takes next "queued"'], 'queue'),
 ('2  FFmpeg', ['video from storage', 'audio + frames'], 'video'),
 ('3  Whisper', ['faster-whisper', 'speech to text'], 'mic'),
 ('4  Scene detect', ['PySceneDetect', 'slide changes'], 'video'),
 ('5  OCR', ['slide text +', 'technical terms'], 'web'),
 ('6  Correction', ['slide terms fix', 'the transcript'], 'gear'),
 ('7  Align + embed', ['time-stamped chunks', '+ embeddings'], 'db'),
 ('8  Summary', ['LLM writes it,', 'every point cited'], 'chip'),
]
SY = 735; SH = 110; SW = 135
for i, (t, s, ic) in enumerate(steps):
    x = 60 + i*153
    cls = 'ai' if i == 7 else 'det'
    box(x, SY, SW, SH, cls, t, s, ic=None, star=(i == 5))
    if i: arrow([(x-18, SY+SH/2), (x, SY+SH/2)])
add(f'<text x="{60+5*153+SW/2}" y="{SY+SH-12}" class="tag stt" text-anchor="middle">* OUR ALGORITHM</text>')
arrow([(522, 600), (522, 712), (127, 712), (127, 735)], 'polls for work', 330, 706)
arrow([(1030, 735), (1030, 600)], 'chunks + embeddings', 1040, 660, anchor='start')
arrow([(1266, 790), (1330, 790), (1330, 395)], 'summary prompt', 1322, 720, anchor='end')
add('<text x="60" y="880" class="t2">Steps 3 and 4-5 run in parallel; their results meet at step 6, so slide vocabulary corrects what Whisper misheard (Arabic-English code-switching).</text>')

# ---- legend
LY = 925
add(f'<rect x="60" y="{LY}" width="16" height="16" rx="3" class="bx det"/><text x="84" y="{LY+13}" class="t2">Deterministic (rules, tested)</text>')
add(f'<rect x="300" y="{LY}" width="16" height="16" rx="3" class="bx ai"/><text x="324" y="{LY+13}" class="t2">AI-generated (always cited, never decides eligibility)</text>')
add(f'<rect x="670" y="{LY}" width="16" height="16" rx="3" class="bx data"/><text x="694" y="{LY+13}" class="t2">Data</text>')
add(f'<rect x="760" y="{LY}" width="16" height="16" rx="3" class="bx cli"/><text x="784" y="{LY+13}" class="t2">Client</text>')
add(f'<rect x="860" y="{LY}" width="16" height="16" rx="3" class="bx det star"/><text x="884" y="{LY+13}" class="t2">Our contribution</text>')

svg = '\n'.join(S)
html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Murshidi AI - System Architecture</title>
<meta name="claude:search" content="System architecture diagram for Murshidi AI, a bilingual academic-planning and lecture-understanding platform. Shows the browser client, a single FastAPI backend with planner, lecture, career and tutor modules, one PostgreSQL database, and a GPU lecture-processing worker. Colour-coded: deterministic rules versus AI-generated parts. Architecture diagram, block diagram.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root {{ color-scheme: light dark; --fg:#1f2937; --bg:#ffffff; }}
@media (prefers-color-scheme: dark) {{ :root {{ --fg:#e5e7eb; --bg:#111827; }} }}
body {{ margin:0; padding:16px; background:var(--bg); color:var(--fg); font-family:"Segoe UI",system-ui,sans-serif; }}
h1 {{ font-size:20px; margin:0 0 4px; }} p.sub {{ margin:0 0 12px; font-size:13px; opacity:.75; }}
svg {{ width:100%; max-width:1400px; height:auto; display:block; }}
figcaption {{ font-size:13px; opacity:.8; margin-top:8px; max-width:1100px; }}
svg text {{ fill:currentColor; }}
.lane {{ fill:rgba(128,128,128,.06); stroke:rgba(128,128,128,.35); }}
.lanelab {{ font-size:11px; font-weight:700; letter-spacing:.08em; opacity:.7; }}
.bx {{ stroke-width:1.6; }}
.bx.det {{ fill:rgba(37,99,235,.12); stroke:#3b82f6; }}
.bx.ai {{ fill:rgba(234,88,12,.12); stroke:#f97316; }}
.bx.data {{ fill:rgba(22,163,74,.12); stroke:#22c55e; }}
.bx.cli {{ fill:rgba(100,116,139,.14); stroke:#94a3b8; }}
.bx.note {{ fill:none; stroke:#94a3b8; }}
.bx.dashed {{ stroke-dasharray:6 4; }}
.bx.star {{ stroke-width:3.2; stroke:#16a34a; }}
.t1 {{ font-size:15px; font-weight:700; }} .t2 {{ font-size:11.5px; opacity:.9; }}
.tag {{ font-size:10.5px; font-weight:700; letter-spacing:.04em; }}
.dett {{ fill:#3b82f6 !important; }} .ait {{ fill:#f97316 !important; }} .stt {{ fill:#16a34a !important; }}
.lb {{ font-size:11px; font-style:italic; opacity:.85; }}
.ar {{ fill:none; stroke:currentColor; stroke-width:1.6; opacity:.7; }} .ar.dashed {{ stroke-dasharray:5 4; }}
.ic {{ fill:none; stroke-width:1.8; }} .icf {{ stroke:none; }}
.ic.det {{ stroke:#3b82f6; }} .ic.ai {{ stroke:#f97316; }} .ic.data {{ stroke:#22c55e; }} .ic.cli {{ stroke:#94a3b8; }}
.icf.det {{ fill:#3b82f6; }} .icf.ai {{ fill:#f97316; }}
</style>
</head>
<body>
<h1>Murshidi AI - System Architecture</h1>
<p class="sub">Graduation Project 1 - draft v1</p>
<figure style="margin:0">
<svg viewBox="0 0 1400 975" role="img" aria-label="Architecture: browser UI calls one FastAPI backend with four modules and an LLM gateway; modules use one PostgreSQL database and file storage; a GPU worker polls a jobs table and runs the lecture pipeline.">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="context-stroke"/></marker></defs>
{svg}
</svg>
<figcaption>The student only talks to the web UI. Academic decisions come from the rule engine; the LLM only writes text and every sentence points to a source. Heavy lecture processing runs on the GPU machine, which pulls jobs from the database, so no inbound ports are opened.</figcaption>
</figure>
</body>
</html>'''
open(out, 'w', encoding='utf-8').write(html)
