import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.patches as mp
from datetime import date
FS = 7.2
D0, D1 = date(2026, 11, 1), date(2027, 7, 1)
def X(d): return (d - D0).days
BLUE, ORG, GRN, GRY = ('#dbe7fb', '#2a52be'), ('#fde6d3', '#c4631a'), ('#d8f0de', '#1f8a43'), '#555555'
d = lambda m, dd, y=None: date(y or (2026 if m >= 11 else 2027), m, dd)
rows = [  # (label, owner, start, end, kind)  kind: b=blue o=orange m=milestone(start) opt=optional
 ('sec', 'Graduation Project 1: proposal and pilot (Form 02 milestones, defense on 9 Jan)'),
 ('Proposal submitted (Form 01)', 'Team', d(11, 4), None, 'm'),
 ('Repository, architecture, metrics', 'Zaid', d(11, 5), d(12, 22), 'b'),
 ('Chapter 2: related works', 'Hesham, Ibraheem', d(11, 10), d(1, 3), 'b'),
 ('Chapter 1: introduction', 'Ahmed', d(12, 1), d(12, 22), 'b'),
 ('Tool-check clips, runtime benchmark', 'Zaid, Ibraheem', d(12, 22), d(12, 29), 'o'),
 ('Chapter 3: methodology draft', 'Zaid', d(12, 22), d(1, 3), 'b'),
 ('Pilot gold, EDA, system smoke tests', 'Team', d(12, 29), d(1, 3), 'o'),
 ('Draft report freeze (Chapters 1–3)', 'Team', d(1, 4), None, 'm'),
 ('Form 02 review, verification, prototype', 'Team', d(1, 4), d(1, 7), 'o'),
 ('Report lock and rehearsal', 'Team', d(1, 8), None, 'm'),
 ('GP1 defense and submission window', 'Team', d(1, 9), d(1, 15), 'mw'),
 ('sec', 'Graduation Project 2: corpus, build, experiments, final defense'),
 ('AAU consent and corpus (8 lectures)', 'Zaid, Hesham', d(2, 1), d(2, 26), 'o'),
 ('Gold transcripts, 100–130 questions', 'Team', d(2, 22), d(3, 26), 'o'),
 ('Sprints 1–2: planner, API, ingestion', 'Zaid, Ahmed', d(2, 1), d(2, 28), 'b'),
 ('Sprint 3: systems A–E, A-turbo, G, gate', 'Ibraheem, Zaid', d(3, 1), d(3, 14), 'o'),
 ('Sprint 4: segmentation, retrieval, tutor', 'Hesham, Ahmed', d(3, 15), d(3, 28), 'b'),
 ('Sprint 5: career module, skill gap', 'Ahmed, Hesham', d(3, 29), d(4, 11), 'b'),
 ('Sprint 6: integration, frozen test runs', 'Team', d(4, 12), d(4, 25), 'b'),
 ('Evaluation: B*, user trial, errors', 'Team', d(4, 26), d(5, 16), 'o'),
 ('Optional voice assistant (O5)', 'Hesham, Ahmed', d(4, 26), d(5, 9), 'opt'),
 ('Final report, demo rehearsal', 'Team', d(5, 17), d(6, 12), 'b'),
 ('GP2 final defense', 'Team', d(6, 15), None, 'm'),
]
n = len(rows); RH = 0.27; W, H = 6.5, 0.95 + n * RH + 0.55
LBL, OWN = 3.0, 0.0
fig = plt.figure(figsize=(W, H), dpi=300); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
tx0, tx1 = LBL + 0.02, W - 0.05; sc = (tx1 - tx0) / X(D1)
px = lambda dd: tx0 + X(dd) * sc
top = 0.62
ax.text(W / 2, 0.14, 'Murshidi AI project schedule, November 2026 to June 2027', ha='center', va='center', fontsize=9.2, fontweight='bold', color='black')
ax.text(W / 2, 0.34, 'Dates follow Form 01 and 02, the 4 January 2027 freeze and the 9 January 2027 defense', ha='center', va='center', fontsize=FS, style='italic', color=GRY)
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
        ax.text(xm + 0.14, y + RH / 2, '9 Jan; submit 10–15 Jan', fontsize=FS - 0.8, va='center', color=GRN[1], zorder=5, bbox=dict(fc=bg, ec='none', pad=0.6))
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
fig.savefig('C:/GP-Lab/intro/gantt_new.png', dpi=300, facecolor='white'); print('size', W, H)
