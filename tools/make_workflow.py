"""Workflow.png: product loop (top) + 31 Dec 2026 - 9 Jan 2027 work plan (bottom). White opaque panel, black text."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import datetime as dt

W, H = 16, 9.0
fig, ax = plt.subplots(figsize=(W, H), dpi=170); fig.patch.set_facecolor('white')
ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off'); ax.add_patch(Rectangle((0, 0), W, H, fc='white', ec='none'))
K, G = 'black', '#444444'

def box(x, y, w, h, t, fc, ec, fs=8, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.08', fc=fc, ec=ec, lw=1.2, zorder=2))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=fs, color=K, fontweight='bold' if bold else 'normal', linespacing=1.25, zorder=3)

def arrow(x0, y0, x1, y1):
    ax.annotate('', (x1, y1), (x0, y0), arrowprops=dict(arrowstyle='-|>', color=K, lw=1.3))

ax.text(W / 2, 0.32, 'Murshidi-AI: Bridging The Gap Between Academia And Real World', ha='center', va='center', fontsize=14, fontweight='bold', color=K)
ax.text(W / 2, 0.68, 'Workflow: the product loop (V1) and the plan to the 9 January 2027 defense', ha='center', va='center', fontsize=9.5, style='italic', color=G)

# ---- panel A: product loop
ax.text(0.3, 1.1, 'A. Product loop', fontsize=11, fontweight='bold', color=K, va='center')
y, h = 1.4, 1.35
xs = [0.3, 3.5, 6.7, 9.9]; w = 2.8
box(xs[0], y, w, h, 'Stage 1: Topic intake\ncourse + slide range typed\nor picked from a catalog;\nrule-based classifier', '#e8f0fe', '#1c3d8f')
box(xs[1], y, w, h, 'Stage 2: Simulation lab\nchat-style shell, 6 labs:\nfailover, NN, CNN, RNN,\nNLP, tree. Predict, change, observe', '#e6f4ea', '#1e6b34')
box(xs[2], y, w, h, 'Stage 3: Company task\nsame lab, hidden scenarios,\ncriteria-based grader\nresult updates the skill ledger', '#fff4e0', '#9a4a10')
box(xs[3], y, w, h, 'Career Pathfinder\nlevels only where the ledger\nhas evidence, else "unassessed";\nreadiness shown with coverage', '#f3e8fd', '#5b2a8f')
for i in range(3): arrow(xs[i] + w, y + h / 2, xs[i + 1], y + h / 2)
box(13.1, y, 2.6, h, 'Academic Advising\nplan + What-If simulation\nKEPT, deterministic,\nno AI writes here', '#f2f2f2', '#555555', bold=False)
ax.text(13.1 + 1.3, y + h + 0.18, 'Retired: video slicing, lecture ASR, static quiz', ha='center', fontsize=8.2, color='#8a1c1c', style='italic')
ax.text(0.3, y + h + 0.18, 'No LLM needed in V1: labs and grading are deterministic; narration is templated.', fontsize=8.2, color=G, style='italic')

# ---- panel B: swimlane plan
ax.text(0.3, 3.55, 'B. Work plan, 31 Dec 2026 to 9 Jan 2027 (decision O-B: rewrite Chapters 1 to 3 around the new scope)', fontsize=11, fontweight='bold', color=K, va='center')
d0 = dt.date(2026, 12, 31); nd = 10
LX, RX = 3.1, 15.7; cw = (RX - LX) / nd
top = 3.9
def px(d): return LX + (d - d0).days * cw
for i in range(nd):
    d = d0 + dt.timedelta(days=i)
    ax.add_patch(Rectangle((LX + i * cw, top), cw, 0.42, fc='#eeeeee', ec='#999999', lw=0.6))
    ax.text(LX + i * cw + cw / 2, top + 0.21, d.strftime('%d %b'), ha='center', va='center', fontsize=8, color=K)
lanes = [
 ('Zaid\nChapter 3 Methodology', '#e8f0fe', '#1c3d8f', [
   (dt.date(2026,12,31), dt.date(2027,1,2), 'Outline v2: 3 stages,\nlabs, tasks, protocol'),
   (dt.date(2027,1,2), dt.date(2027,1,4), 'Write Ch3 + figures'),
   (dt.date(2027,1,5), dt.date(2027,1,9), 'Prototype slice S1-S4 only if scope\nallows; demo rehearsal')]),
 ('Ahmed\nChapter 1 + Abstract', '#e6f4ea', '#1e6b34', [
   (dt.date(2027,1,1), dt.date(2027,1,3), 'Rewrite problem, objectives,\nRQs for the new scope'),
   (dt.date(2027,1,3), dt.date(2027,1,4), 'Align with Ch3'),
   (dt.date(2027,1,5), dt.date(2027,1,9), 'Defense slides, Q&A prep')]),
 ('Ibraheem\nChapter 2 Related Works', '#fff4e0', '#9a4a10', [
   (dt.date(2027,1,1), dt.date(2027,1,4), 'New literature: simulation-based learning,\npredict-observe-explain, skill-gap, degree planning'),
   (dt.date(2027,1,5), dt.date(2027,1,9), 'Defense slides, Q&A prep')]),
 ('Hesham\nForms and reports', '#f3e8fd', '#5b2a8f', [
   (dt.date(2027,1,1), dt.date(2027,1,3), 'Supervisor meeting; Form 01/02\nobjectives (if approved)'),
   (dt.date(2027,1,3), dt.date(2027,1,5), 'Consistency check Ch1-3,\nreferences, numbering'),
   (dt.date(2027,1,5), dt.date(2027,1,9), 'Reports 3 and 4; rehearsal log')]),
]
RH = 0.95; y0 = top + 0.5
for i, (name, fc, ec, items) in enumerate(lanes):
    yy = y0 + i * RH
    ax.add_patch(Rectangle((0.3, yy), RX - 0.3, RH - 0.08, fc='#fafafa', ec='#dddddd', lw=0.6, zorder=0.2))
    ax.text(0.4, yy + (RH - 0.08) / 2, name, fontsize=8.6, fontweight='bold', va='center', color=K)
    for a, b, t in items:
        ax.add_patch(FancyBboxPatch((px(a) + 0.04, yy + 0.07), px(b) - px(a) - 0.08, RH - 0.22, boxstyle='round,pad=0.01,rounding_size=0.06', fc=fc, ec=ec, lw=1.1, zorder=2))
        ax.text((px(a) + px(b)) / 2, yy + (RH - 0.08) / 2, t, ha='center', va='center', fontsize=7.4, color=K, linespacing=1.2, zorder=3)
# milestones
bot = y0 + len(lanes) * RH
ms = [(dt.date(2026,12,31), 'Decision O-B', '#1c3d8f'), (dt.date(2027,1,2), 'Supervisor\nsign-off needed', '#9a4a10'),
      (dt.date(2027,1,4), 'Report freeze', '#8a1c1c'), (dt.date(2027,1,9), 'Defense', '#8a1c1c')]
for d, t, c in ms:
    x = px(d) + (0 if d != dt.date(2027,1,9) else cw / 2) + (cw / 2 if d != dt.date(2027,1,9) else 0)
    ax.plot([x, x], [top + 0.42, bot], color=c, lw=1.4, ls='--', zorder=1)
    ax.text(x, bot + 0.3, t, ha='center', va='center', fontsize=8, fontweight='bold', color=c, linespacing=1.15)
ax.text(0.3, bot + 0.95, 'Planned dates are the team\'s proposal, not supervisor-imposed. Edits to filed forms and the change of scope need supervisor approval before they are made.\n'
        'Full prototype vertical slice (S1-S7) is estimated at about 20 person-days, which does not fit the 9 days left: see docs/pivot-architecture-v2.md, sections 5.2 and 6.',
        fontsize=7.8, color=G, va='top', style='italic', linespacing=1.4)
fig.savefig('docs/Workflow.png', facecolor='white', bbox_inches='tight', pad_inches=0.25); print('ok')
