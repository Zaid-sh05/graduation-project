import docx, re
from docx.shared import Emu
d = docx.Document('C:/GP-Lab/intro/draft_v2.docx')
def settext(p, text):
    rs = p.runs; rs[0].text = text
    for r in rs[1:]: r._r.getparent().remove(r._r)
P = d.paragraphs
assert P[56].text.startswith('Project execution spans'), P[56].text[:40]
settext(P[56], "Project execution spans two academic semesters, from November 2026 to June 2027. In GP1 (November 2026 to January 2027), the committee proposal (Form 01) was submitted on 4 November 2026, followed by the analysis milestone (22 December 2026), the design and methodology drafts (29 December 2026), pilot gold annotation and smoke tests (29 December 2026 to 3 January 2027), and the integrated draft report freeze, which includes the completed literature review (4 January 2027). To meet the scheduled defense on 9 January 2027, the Form 02 review, preliminary verification, and prototype update take place from 4 to 7 January 2027, followed by the final GP1 report lock and rehearsal (8 January 2027); the final submission window runs from 10 to 15 January 2027. GP2 (February to June 2027) covers consented corpus collection, gold annotation, six two-week sprints for the planner, tutor, career, and correction modules (systems A-turbo, G, B, C, E, and D), an evaluation phase with the B* translation experiment and a small user trial, and the final defense (15 June 2027). Figure 1 displays the full timeline, and the sprint dates are listed in Chapter 3.")
# Gantt image: replace bytes and fix the display extent
rid = P[57]._p.xpath('.//a:blip/@r:embed')[0]
part = d.part.related_parts[rid]; part._blob = open('C:/GP-Lab/intro/gantt_new.png', 'rb').read()
from PIL import Image
w, h = Image.open('C:/GP-Lab/intro/gantt_new.png').size
cx = int(6.3 * 914400); cy = int(cx * h / w)
for ext in P[57]._p.xpath('.//wp:extent') + P[57]._p.xpath('.//a:ext'): ext.set('cx', str(cx)); ext.set('cy', str(cy))
# Chapter 2 sample table: no citation-like entries
t = d.tables[4]; t.rows[1].cells[0].paragraphs[0].runs[0].text = 'Study A, year'; t.rows[2].cells[0].paragraphs[0].runs[0].text = 'Study B, year'
for r in t.rows[1:3]:
    for r_ in r.cells[0].paragraphs[0].runs[1:]: r_._r.getparent().remove(r_._r)
# spelling and typography on every paragraph (runs first)
subs = [('Acknowledgement', 'Acknowledgment'), ('Arabic-English', 'Arabic–English'), ('programme', 'program'), ('licences', 'licenses'), ('licence', 'license'), ('Defence', 'Defense'), ('defence', 'defense')]
def allp():
    for p in d.paragraphs: yield p
    for tb in d.tables:
        for row in tb.rows:
            for c in row.cells:
                for p in c.paragraphs: yield p
n = 0
for p in allp():
    for r in p.runs:
        for a, b in subs:
            if a in r.text: r.text = r.text.replace(a, b); n += 1
left = [p.text[:60] for p in allp() if any(a in p.text for a, _ in subs)]
print('run-level fixes', n, 'remaining', left)
d.save('C:/GP-Lab/intro/draft_v3.docx'); print('saved')
