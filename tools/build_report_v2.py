"""Builds the rewritten GP1 report from the old final report's front matter and styles. Usage: python tools/build_report_v2.py OUT.docx"""
import docx, copy, re, sys
from docx.shared import Pt, Cm, RGBColor
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn, nsdecls
from xml.sax.saxutils import escape
sys.path.insert(0, 'tools')
import report_content as RC

SRC = 'OLD MURSHIDI/filled-reports/Murshidi_AI_GP1_Report_Final.docx'
OUT = sys.argv[1]
D = docx.Document(SRC)
body = D.element.body
kids = list(body)

# ---------- front matter edits ----------
def set_text(p_el, text):
    runs = p_el.findall(qn('w:r'))
    first = True
    for r in runs:
        ts = r.findall(qn('w:t'))
        if not ts: continue
        if first: ts[0].text = text; ts[0].set('{http://www.w3.org/XML/1998/namespace}space', 'preserve'); [r.remove(t) for t in ts[1:]]; first = False
        else: r.getparent().remove(r)
set_text(kids[5], RC.TITLE)
set_text(kids[18], RC.ABSTRACT)
set_text(kids[19], RC.KEYWORDS)
# abbreviations table
tbl = D.tables[1]
rows = tbl._tbl.findall(qn('w:tr'))
proto = rows[1]
for r in rows[1:]: tbl._tbl.remove(r)
for a, m in RC.ABBR:
    nr = copy.deepcopy(proto)
    cells = nr.findall(qn('w:tc'))
    for c, t in zip(cells, (a, m)):
        pe = c.find(qn('w:p')); set_text(pe, t)
    tbl._tbl.append(nr)
# remove old body (everything after front matter), keep final sectPr
for k in kids[29:-1]: body.remove(k)
final_sect = body.find(qn('w:sectPr'))
for e in final_sect.findall(qn('w:pgNumType')): final_sect.remove(e)
pg = OxmlElement('w:pgNumType'); pg.set(qn('w:start'), '1'); final_sect.append(pg)

# ---------- helpers ----------
ORDER = []
def cite(m):
    nums = []
    for k in [x.strip() for x in m.group(1).split(',')]:
        if k not in RC.REFS: raise KeyError(k)
        if k not in ORDER: ORDER.append(k)
        nums.append(ORDER.index(k) + 1)
    return '[' + ', '.join(str(n) for n in sorted(nums)) + ']'
TAB = {}; FIG = {}
for kind, pl in RC.B:
    if kind == 'table': TAB[pl[0]] = len(TAB) + 1
    if kind == 'fig': FIG[pl[0]] = len(FIG) + 1
def fmt(t):
    t = re.sub(r'\{c:([^}]+)\}', cite, t)
    t = re.sub(r'\{T:(\w+)\}', lambda m: 'Table %d' % TAB[m.group(1)], t)
    t = re.sub(r'\{F:(\w+)\}', lambda m: 'Figure %d' % FIG[m.group(1)], t)
    return t
def runs_xml(t, extra=''):
    out = []
    for i, seg in enumerate(re.split(r'__', t)):
        if not seg: continue
        it = '<w:i/>' if i % 2 else ''
        out.append('<w:r><w:rPr>%s<w:color w:val="000000"/>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % (it, extra, escape(seg)))
    return ''.join(out)
def emit(xml):
    el = parse_xml(xml.replace('<w:p>', '<w:p %s>' % nsdecls('w'), 1) if xml.startswith('<w:p>') else xml)
    body.insert(len(body) - 1, el); return el
def P(t): emit('<w:p>%s</w:p>' % runs_xml(fmt(t)))
def BL(t): emit('<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:spacing w:after="80"/><w:ind w:left="432" w:hanging="288"/></w:pPr>%s</w:p>' % runs_xml('•  ' + fmt(t)))
def HD(style, t):
    br = '<w:r><w:br/></w:r>' if style == 'Heading1' else ''
    emit('<w:p><w:pPr><w:pStyle w:val="%s"/></w:pPr>%s<w:r><w:t>%s</w:t></w:r></w:p>' % (style, br, escape(t)))
def CAP(label, key_n, text, keepnext=False):
    kn = '<w:keepNext/>' if keepnext else ''
    emit('<w:p><w:pPr><w:pStyle w:val="Caption"/>%s<w:jc w:val="%s"/></w:pPr><w:r><w:rPr><w:color w:val="000000"/></w:rPr><w:t xml:space="preserve">%s </w:t></w:r>'
         '<w:fldSimple w:instr=" SEQ %s \\* ARABIC "><w:r><w:rPr><w:noProof/></w:rPr><w:t>%d</w:t></w:r></w:fldSimple>'
         '<w:r><w:rPr><w:color w:val="000000"/></w:rPr><w:t xml:space="preserve">: %s</w:t></w:r></w:p>' % (kn, 'left' if label == 'Table' else 'center', label, label, key_n, escape(text)))
def cell(w, text, head, last_row, keep=False, sz=19):
    fill = 'D9D9D9' if head else 'FFFFFF'
    b = '<w:b/>' if head else ''
    kn = '<w:keepNext/>' if keep else ''
    paras = runs_xml(fmt(text), '<w:sz w:val="%d"/>' % sz) 
    paras = paras.replace('<w:color w:val="000000"/>', b + '<w:color w:val="000000"/>')
    bd = ''.join('<w:%s w:val="single" w:sz="4" w:space="0" w:color="000000"/>' % s for s in ('top', 'left', 'bottom', 'right'))
    return ('<w:tc><w:tcPr><w:tcW w:w="%d" w:type="dxa"/><w:tcBorders>%s</w:tcBorders><w:shd w:val="clear" w:color="auto" w:fill="%s"/>'
            '<w:tcMar><w:top w:w="60" w:type="dxa"/><w:left w:w="90" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tcMar><w:vAlign w:val="%s"/></w:tcPr>'
            '<w:p><w:pPr><w:pStyle w:val="TableText"/>%s<w:spacing w:line="259" w:lineRule="auto"/><w:jc w:val="left"/></w:pPr>%s</w:p></w:tc>') % (w, bd, fill, 'center' if head else 'top', kn, paras)
def TABLE(key, caption, widths, rows):
    CAP('Table', TAB[key], caption, keepnext=True)
    bd = ''.join('<w:%s w:val="single" w:sz="4" w:space="0" w:color="000000"/>' % s for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    x = '<w:tbl %s><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>%s</w:tblBorders><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>%s</w:tblGrid>' % (
        nsdecls('w'), sum(widths), bd, ''.join('<w:gridCol w:w="%d"/>' % w for w in widths))
    for i, r in enumerate(rows):
        x += '<w:tr><w:trPr><w:cantSplit/>%s<w:jc w:val="center"/></w:trPr>%s</w:tr>' % ('<w:tblHeader/>' if i == 0 else '', ''.join(cell(w, t, i == 0, i == len(rows) - 1, i < 2, 16 if len(widths) > 5 else 19) for w, t in zip(widths, r)))
    x += '</w:tbl>'
    emit(x); emit('<w:p><w:pPr><w:spacing w:after="0"/></w:pPr></w:p>')
def FIGURE(key, caption, path, width_cm):
    D.add_picture(path, width=Cm(width_cm))
    pel = body[len(body) - 2]; pel.getparent().remove(pel); 
    pPr = parse_xml('<w:pPr %s><w:pStyle w:val="FigurePlaceholder"/><w:keepNext/><w:spacing w:before="120" w:after="80"/></w:pPr>' % nsdecls('w'))
    old = pel.find(qn('w:pPr'))
    if old is not None: pel.remove(old)
    pel.insert(0, pPr); body.insert(len(body) - 1, pel)
    CAP('Figure', FIG[key], caption)

for kind, pl in RC.B:
    if kind == 'h1': HD('Heading1', pl)
    elif kind == 'h2': HD('Heading2', pl)
    elif kind == 'h3': HD('Heading3', pl)
    elif kind == 'p': P(pl)
    elif kind == 'bl': BL(pl)
    elif kind == 'table': TABLE(*pl)
    elif kind == 'fig': FIGURE(*pl)

# references
emit('<w:p><w:pPr><w:pStyle w:val="BackHeading"/></w:pPr><w:r><w:t>REFERENCES</w:t></w:r></w:p>')
for i, k in enumerate(ORDER, 1):
    emit('<w:p><w:pPr><w:pStyle w:val="Reference"/><w:tabs><w:tab w:val="left" w:pos="576"/></w:tabs><w:ind w:left="576" w:hanging="576"/></w:pPr>'
         '<w:r><w:rPr><w:color w:val="000000"/></w:rPr><w:t>[%d]</w:t></w:r><w:r><w:rPr><w:color w:val="000000"/></w:rPr><w:tab/></w:r>%s</w:p>' % (i, runs_xml(RC.REFS[k])))
unused = [k for k in RC.REFS if k not in ORDER]
print('cited', len(ORDER), 'unused', unused)
D.save(OUT)
