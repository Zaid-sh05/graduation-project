import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.patches as mp
from datetime import date
FS = 7.2
D0, D1 = date(2026, 11, 1), date(2027, 7, 1)
def X(d): return (d - D0).days
BLUE, ORG, GRN, GRY = ('#dbe7fb', '#2a52be'), ('#fde6d3', '#c4631a'), ('#d8f0de', '#1f8a43'), '#555555'
d = lambda m, dd, y=None: date(y or (2026 if m >= 11 else 2027), m, dd)
rows = [
 ('sec', 'Graduation Project 1: problem, literature, design and first prototype'),
 ('Proposal submitted', 'Team', d(11, 4), None, 'm'),
 ('Repository, architecture, tooling', 'Zaid', d(11, 5), d(12, 22), 'b'),
 ('Literature review', 'Ibraheem', d(11, 10), d(1, 3), 'b'),
 ('Introduction and abstract', 'Ahmed', d(12, 1), d(12, 28), 'b'),
 ('Learning-loop design', 'Zaid, team', d(12, 22), d(12, 31), 'o'),
 ('Data and methodology chapter', 'Zaid', d(12, 28), d(1, 3), 'b'),
 ('Report freeze (Chapters 1 to 3)', 'Team', d(1, 4), None, 'm'),
 ('Prototype pages and rehearsal', 'Team', d(1, 4), d(1, 8), 'o'),
 ('GP1 defense', 'Team', d(1, 9), None, 'mw'),
 ('sec', 'Graduation Project 2: build, verify, evaluate, report'),
 ('Catalogue, taxonomy and data dictionary', 'Zaid, Ahmed', d(2, 1), d(2, 21), 'o'),
 ('Advising engine and data model', 'Zaid', d(2, 1), d(2, 28), 'b'),
 ('Topic classifier and verification set', 'Ibraheem', d(3, 1), d(3, 14), 'b'),
 ('Labs 1 to 3 (cluster, network, convolution)', 'Zaid, Ibraheem', d(3, 1), d(3, 28), 'b'),
 ('Labs 4 to 6 (sequence, text, boundary)', 'Ahmed, Hesham', d(3, 29), d(4, 18), 'b'),
 ('Task engine and grader', 'Hesham, Zaid', d(4, 5), d(4, 25), 'b'),
 ('Skill ledger and Career Pathfinder', 'Ahmed, Hesham', d(4, 19), d(5, 2), 'b'),
 ('Internal verification and accessibility checks', 'Team', d(5, 3), d(5, 16), 'o'),
 ('Study with students and analysis', 'Team', d(5, 10), d(5, 30), 'o'),
 ('Final report and demo rehearsal', 'Team', d(5, 31), d(6, 12), 'b'),
 ('GP2 final defense', 'Team', d(6, 15), None, 'm'),
]
n = len(rows); RH = 0.27; W, H = 6.5, 0.95 + n * RH + 0.55
LBL, OWN = 3.0, 0.0
fig = plt.figure(figsize=(W, H), dpi=300); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
tx0, tx1 = LBL + 0.02, W - 0.05; sc = (tx1 - tx0) / X(D1)
px = lambda dd: tx0 + X(dd) * sc
top = 0.62
ax.text(W / 2, 0.14, 'Murshidi-AI project schedule, November 2026 to June 2027', ha='center', va='center', fontsize=9.2, fontweight='bold', color='black')
ax.text(W / 2, 0.34, 'Planned schedule, organised in short build cycles', ha='center', va='center', fontsize=FS, style='italic', color=GRY)
# header bands
ax.add_patch(mp.Rectangle((tx0, top), px(d(2, 1)) - tx0, 0.2, fc='#e6eefc', ec='#9aa7bf', lw=0.5))
ax.add_patch(mp.Rectangle((px(d(2, 1)), top), tx1 - px(d(2, 1)), 0.2, fc='#fbe7d6', ec='#bfa48c', lw=0.5))
ax.text((tx0 + px(d(2, 1))) / 2, top + 0.1, 'GP1 (Nov–Jan)', ha='center', va='center', fontsize=FS, fontweight='bold', color='#1c3d8f')
ax.text((px(d(2, 1)) + tx1) / 2, top + 0.1, 'GP2 (Feb–Jun)', ha='center', va='center', fontsize=FS, fontweight='bold', color='#9a4a10')
months = [(2026, 11), (2026, 12), (2027, 1), (2027, 2), (2027, 3), (2027, 4), (2027, 5), (2027, 6)]
nm = ['Nov', 'Dec', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
y0 = top + 0.2; gy = y0 + 0.2
for (yy, mm), name in zip(months, nm):
    a = px(date(yy, mm, 1)); b = px(date(yy + (mm == 12), mm % 12 + 1, 1))
    ax.add_patch(mp.Rectangle((a, y0), b - a, 0.2, fc='white', ec='#c8c8c8', lw=0.4))
    ax.text((a + b) / 2, y0 + 0.1, name, ha='center', va='center', fontsize=FS, color='black')
ax.text(0.05, y0 + 0.1, 'Task', fontsize=FS, fontweight='bold', va='center'); ax.text(LBL - 0.05, y0 + 0.1, 'Owner', fontsize=FS, fontweight='bold', va='center', ha='right')
y = gy
for i, r in enumerate(rows):
    if r[0] == 'sec':
        ax.add_patch(mp.Rectangle((0.02, y), W - 0.07, RH, fc='#eef3fc' if 'Project 1' in r[1] else '#fdf0e6', ec='none', zorder=2))
        ax.text(0.06, y + RH / 2, r[1], fontsize=FS, fontweight='bold', va='center', color='black', zorder=5); y += RH; continue
    lab, own, s, e, k = r
    bg = '#f6f6f6' if i % 2 else 'white'
    if i % 2: ax.add_patch(mp.Rectangle((0.02, y), W - 0.07, RH, fc='#f6f6f6', ec='none', zorder=0))
    bold = k in ('m', 'mw')
    ax.text(0.06, y + RH / 2, lab, fontsize=FS, va='center', fontweight='bold' if bold else 'normal', color='black', zorder=5)
    ax.text(LBL - 0.05, y + RH / 2, own, fontsize=FS - 0.8, va='center', ha='right', color=GRY, zorder=5)
    if k == 'm':
        xm = px(s); ax.add_patch(mp.Polygon([(xm, y + 0.05), (xm + 0.1, y + RH / 2), (xm, y + RH - 0.05), (xm - 0.1, y + RH / 2)], fc=GRN[0], ec=GRN[1], lw=0.9, zorder=3))
        if xm + 0.5 < tx1: ax.text(xm + 0.14, y + RH / 2, f'{s.day} {s.strftime("%b")}', fontsize=FS - 0.8, va='center', color=GRN[1], zorder=5, bbox=dict(fc=bg, ec='none', pad=0.6))
        else: ax.text(xm - 0.14, y + RH / 2, f'{s.day} {s.strftime("%b")}', fontsize=FS - 0.8, va='center', ha='right', color=GRN[1], zorder=5, bbox=dict(fc=bg, ec='none', pad=0.6))
    elif k == 'mw':
        xm = px(s); ax.add_patch(mp.Polygon([(xm, y + 0.05), (xm + 0.1, y + RH / 2), (xm, y + RH - 0.05), (xm - 0.1, y + RH / 2)], fc=GRN[1], ec=GRN[1], lw=0.9, zorder=3))
        ax.text(xm + 0.14, y + RH / 2, '9 Jan', fontsize=FS - 0.8, va='center', color=GRN[1], zorder=5, bbox=dict(fc=bg, ec='none', pad=0.6))
    else:
        c = BLUE if k == 'b' else ORG if k in ('o', 'opt') else BLUE
        ax.add_patch(mp.FancyBboxPatch((px(s), y + 0.07), max(px(e) - px(s), 0.05), RH - 0.14, boxstyle='round,pad=0,rounding_size=0.03', fc=c[0], ec=c[1], lw=0.8, ls='--' if k == 'opt' else '-', hatch='////' if k == 'opt' else None, zorder=3))
        txt = f'{s.day} {s.strftime("%b")}–{e.day} {e.strftime("%b")}'
        right = px(e) + 0.05
        if right + 0.9 < tx1: ax.text(right, y + RH / 2, txt, fontsize=FS - 0.8, va='center', color=GRY, zorder=5, bbox=dict(fc=bg, ec='none', pad=0.6))
        else: ax.text(px(s) - 0.05, y + RH / 2, txt, fontsize=FS - 0.8, va='center', ha='right', color=GRY, zorder=5, bbox=dict(fc=bg, ec='none', pad=0.6))
    y += RH
bx = px(date(2027, 2, 1)); ax.plot([bx, bx], [gy, y], color='#333333', lw=0.8, ls=(0, (4, 3)), zorder=1)
ax.add_patch(mp.Rectangle((0.02, gy), W - 0.07, y - gy, fc='none', ec='#9a9a9a', lw=0.6))
ly = y + 0.22
for xk, (c, lab, hat) in zip((0.2, 2.1, 4.2), ((BLUE, 'Engineering and report tasks', None), (ORG, 'Research, data and evaluation', None), (GRN, 'Milestones', None))):
    ax.add_patch(mp.FancyBboxPatch((xk, ly - 0.07), 0.28, 0.14, boxstyle='round,pad=0,rounding_size=0.03', fc=c[0], ec=c[1], lw=0.8)); ax.text(xk + 0.36, ly, lab, fontsize=FS, va='center', color='black')
fig.savefig('report/figures/fig0_gantt.png', dpi=300, facecolor='white'); print('size', W, H)
