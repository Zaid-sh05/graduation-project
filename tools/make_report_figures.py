"""Figures for the rewritten GP1 report. Opaque white panel, black text (readable in light and dark viewers)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
OUT = 'report/figures/'
K = 'black'
C = {'b': ('#e8f0fe', '#1c3d8f'), 'g': ('#e6f4ea', '#1e6b34'), 'o': ('#fff4e0', '#9a4a10'), 'p': ('#f3e8fd', '#5b2a8f'), 'n': ('#f2f2f2', '#555555'), 'r': ('#fdecea', '#8a1c1c')}

def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h), dpi=200); fig.patch.set_facecolor('white')
    ax.set_xlim(0, w); ax.set_ylim(h, 0); ax.axis('off'); ax.add_patch(Rectangle((0, 0), w, h, fc='white', ec='none')); return fig, ax
def box(ax, x, y, w, h, t, c='b', fs=8.6, bold=False):
    fc, ec = C[c]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.08', fc=fc, ec=ec, lw=1.3, zorder=2))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=fs, color=K, fontweight='bold' if bold else 'normal', linespacing=1.3, zorder=3)
def arr(ax, x0, y0, x1, y1, ls='-'):
    ax.annotate('', (x1, y1), (x0, y0), arrowprops=dict(arrowstyle='-|>', color=K, lw=1.3, linestyle=ls), zorder=4)
def save(fig, name): fig.savefig(OUT + name, facecolor='white', bbox_inches='tight', pad_inches=0.12); plt.close(fig)

# Fig 1: learning loop
fig, ax = canvas(11, 4.1)
box(ax, 0.1, 0.35, 2.3, 1.7, 'Stage 1\nTopic intake\n\nCourse and slide range\nare mapped to concepts', 'b', bold=False)
box(ax, 2.9, 0.35, 2.3, 1.7, 'Stage 2\nSimulation lab\n\nChange parameters,\nobserve the effect', 'g')
box(ax, 5.7, 0.35, 2.3, 1.7, 'Stage 3\nCompany task\n\nSame lab, hidden\nscenarios, fixed criteria', 'o')
box(ax, 8.5, 0.35, 2.4, 1.7, 'Skill ledger and\nCareer Pathfinder\n\nLevels only where\nevidence exists', 'p')
for a, b in ((2.4, 2.9), (5.2, 5.7), (8.0, 8.5)): arr(ax, a, 1.2, b, 1.2)
box(ax, 0.1, 2.9, 5.1, 0.95, 'Academic Advising: prerequisite checks and What-If simulation\nrule-based and deterministic; no generative model writes here', 'n', fs=8.2)
box(ax, 5.7, 2.9, 5.2, 0.95, 'Student profile: the chosen IT interest decides which\nlabs and tasks are shown first; other majors come later as data', 'n', fs=8.2)
arr(ax, 6.85, 2.9, 6.85, 2.05, '--')
ax.text(5.5, 0.12, 'Learning loop for one studied topic', ha='center', fontsize=9.5, fontweight='bold', color=K)
save(fig, 'fig1_loop.png')

# Fig 2: architecture
fig, ax = canvas(11, 6.3)
ax.text(5.5, 0.15, 'Layered architecture of Murshidi-AI (Version 1 runs entirely in the browser)', ha='center', fontsize=9.5, fontweight='bold', color=K)
box(ax, 0.2, 0.45, 10.6, 0.85, 'Presentation layer: React and TypeScript single-page application, right-to-left Arabic interface\nwith Latin technical terms, chat-style lab shell, charts drawn as SVG', 'b', fs=8.4)
box(ax, 0.2, 1.65, 2.5, 1.55, 'Advising engine\nplan statistics,\nprerequisite checks,\nWhat-If deferral\n(pure functions)', 'n', fs=8.2)
box(ax, 2.95, 1.65, 2.5, 1.55, 'Topic classifier\ncatalog of units,\nconcept taxonomy,\nrule-based matching\nwith confirmation', 'b', fs=8.2)
box(ax, 5.7, 1.65, 2.5, 1.55, 'Lab engine\nsix parameterized\nsimulators behind\none common interface,\nseeded and repeatable', 'g', fs=8.2)
box(ax, 8.45, 1.65, 2.35, 1.55, 'Task grader\ntasks as data,\ncriteria over lab\nmetrics, justification\nform', 'o', fs=8.2)
box(ax, 5.7, 3.55, 5.1, 0.95, 'Skill ledger: evidence records per skill,\nwritten only by graded tasks and probes', 'p', fs=8.2)
box(ax, 2.95, 3.55, 2.5, 0.95, 'Career path data\n(ESCO and O*NET inspired)', 'p', fs=8.0)
box(ax, 0.2, 3.55, 2.5, 0.95, 'Local data\ncourses, profile,\ninteraction log', 'n', fs=8.0)
box(ax, 0.2, 4.85, 10.6, 1.0, 'Version 2 (planned): FastAPI service with PostgreSQL and pgvector for persistence and embedding-based classification, and optional language-model narration\nthat may only propose structured specifications which must pass the same validators', 'r', fs=8.0)
for x in (1.45, 4.2, 6.95, 9.6): arr(ax, x, 1.3, x, 1.65)
arr(ax, 6.95, 3.2, 6.95, 3.55); arr(ax, 9.6, 3.2, 9.6, 3.55); arr(ax, 5.7, 4.02, 5.45, 4.02)
save(fig, 'fig2_architecture.png')

# Fig 3: methodology process
fig, ax = canvas(11, 3.9)
ax.text(5.5, 0.13, 'Methodology process: adapted CRISP-DM inside short build cycles', ha='center', fontsize=9.5, fontweight='bold', color=K)
names = [('Understand\nlearning needs', 'b'), ('Understand\ncontent and data', 'b'), ('Prepare\ncontent', 'g'), ('Design and build\nsimulators, grader', 'g'), ('Verify\ninternally', 'o'), ('Evaluate with\nstudents', 'p')]
x = 0.1
for i, (t, c) in enumerate(names):
    box(ax, x, 0.55, 1.5, 1.2, t, c, fs=8.0)
    if i < len(names) - 1: arr(ax, x + 1.5, 1.15, x + 1.8, 1.15)
    x += 1.8
arr(ax, 8.1, 1.9, 4.5, 1.9)
ax.text(5.65, 2.1, 'each build cycle returns to content preparation when verification finds a gap', ha='center', fontsize=8, color=K, style='italic')
ax.add_patch(Rectangle((0.1, 2.5), 7.2, 1.0, fc='#eef3fc', ec='#1c3d8f', lw=1.1)); ax.text(3.7, 3.0, 'Graduation Project 1: requirements, content plan, design, architecture', ha='center', va='center', fontsize=8.4, color=K)
ax.add_patch(Rectangle((7.4, 2.5), 3.5, 1.0, fc='#fff4e0', ec='#9a4a10', lw=1.1)); ax.text(9.15, 3.0, 'Graduation Project 2:\nbuild, verify, evaluate', ha='center', va='center', fontsize=8.4, color=K)
save(fig, 'fig3_process.png')

# Fig 4: lab interaction
fig, ax = canvas(11, 3.9)
ax.text(5.5, 0.13, 'Interaction cycle inside a simulation lab', ha='center', fontsize=9.5, fontweight='bold', color=K)
steps = [('Predict\nthe student states what\nwill happen before acting', 'b'), ('Change\none parameter is edited\nor a node is stopped', 'g'), ('Observe\ncharts and metrics update\nfrom the same seeded run', 'g'), ('Explain\ntemplated narration names\nthe rule that applies', 'o'), ('Apply\ncompany task on the same\nlab with locked settings', 'p')]
x = 0.1
for i, (t, c) in enumerate(steps):
    box(ax, x, 0.55, 1.8, 1.45, t, c, fs=7.8)
    if i < len(steps) - 1: arr(ax, x + 1.8, 1.27, x + 2.15, 1.27)
    x += 2.15
box(ax, 0.1, 2.5, 10.7, 1.0, 'Every probe, change and task submission is stored as an interaction record; the skill ledger reads only graded records.\nThe prediction is compared with the run, so the student sees where intuition and behaviour differ.', 'n', fs=8.2)
save(fig, 'fig4_lab_cycle.png'); print('ok')
