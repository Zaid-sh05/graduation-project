import copy, sys
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
src, dst = sys.argv[1], sys.argv[2]
d = docx.Document(src)
t = d.tables[2]

# --- 4 students x 3 tasks (template has 3 blocks; add a 4th by cloning the last block)
rows = t._tbl.findall(qn('w:tr'))
for r in rows[-3:]:
    t._tbl.append(copy.deepcopy(r))

TASKS = [
 ("Hesham", ["Read 10-15 papers (lecture summarization, RAG, Arabic-English ASR)",
             "Write Related Work chapter vs. NotebookLM and Stellic",
             "Define evaluation metrics (WER, faithfulness, recall@k)"]),
 ("Zaid", ["Set up GitHub repo; organize reports and prototype",
           "Write Methodology: system architecture and interfaces",
           "Develop the demo prototype (Demo Mode)"]),
 ("Ibraheem", ["Run faster-whisper on a sample lecture; measure WER",
               "Write Methodology: lecture-processing pipeline (STT, OCR)",
               "Prototype slide-anchored transcript correction"]),
 ("Ahmed", ["Write Introduction: problem, objectives, scope",
            "Design rule engine and study-plan data; write its Methodology",
            "Map ESCO/O*NET skills; write Career Pathfinder Methodology"]),
]
trs = t._tbl.findall(qn('w:tr'))[2:]
assert len(trs) == 12
def set_text(tc, text):
    p = tc.findall(qn('w:p'))[0]
    for r in p.findall(qn('w:r')): p.remove(r)
    r = OxmlElement('w:r'); rp = OxmlElement('w:rPr')
    f = OxmlElement('w:rFonts')
    for a in ('ascii','hAnsi','eastAsia','cs'): f.set(qn('w:'+a), 'Times New Roman')
    rp.append(f); sz=OxmlElement('w:sz'); sz.set(qn('w:val'),'18'); rp.append(sz); r.append(rp)
    tt = OxmlElement('w:t'); tt.text = text; tt.set(qn('xml:space'),'preserve'); r.append(tt); p.append(r)
    # tasks are English: left-to-right paragraph
    ppr = p.find(qn('w:pPr'))
    if ppr is not None:
        for b in ppr.findall(qn('w:bidi')): ppr.remove(b)
        for j in ppr.findall(qn('w:jc')): j.set(qn('w:val'),'left')
i = 0
for name, tasks in TASKS:
    for k, task in enumerate(tasks, 1):
        tcs = trs[i].findall(qn('w:tc')); i += 1
        set_text(tcs[-2], f"{name} - {k}")
        vm = tcs[-1].find(qn('w:tcPr')).find(qn('w:vMerge'))
        if vm is not None and vm.get(qn('w:val')) == 'restart':
            set_text(tcs[-1], f"1) {tasks[0]}")
            for n, tk in enumerate(tasks[1:], 2):
                p2 = copy.deepcopy(tcs[-1].findall(qn('w:p'))[0])
                p2.find(qn('w:r')).find(qn('w:t')).text = f"{n}) {tk}"
                tcs[-1].append(p2)
        elif vm is None:
            set_text(tcs[-1], f"{k}) {task}")
# --- dark-mode safety: explicit black text + explicit white fill everywhere
def fix_para_runs(p):
    for rp in p.iter(qn('w:rPr')):
        if rp.getparent().tag == qn('w:pPr') and False: pass
    for r in p.iter(qn('w:r')):
        rp = r.find(qn('w:rPr'))
        if rp is None:
            rp = OxmlElement('w:rPr'); r.insert(0, rp)
        for c in rp.findall(qn('w:color')):
            if c.get(qn('w:val')) in (None, 'auto', 'FFFFFF'): rp.remove(c)
        if rp.find(qn('w:color')) is None:
            c = OxmlElement('w:color'); c.set(qn('w:val'), '000000')
            # schema order: put after rFonts/b/i etc.; Word tolerates before sz/lang
            anchor = None
            for tag in ('w:sz','w:szCs','w:highlight','w:u','w:lang'):
                anchor = rp.find(qn(tag))
                if anchor is not None: break
            (anchor.addprevious(c) if anchor is not None else rp.append(c))
body = d.element.body
fix_para_runs(body)
# cells with no fill get white; paragraphs outside tables get white shading
for tc in body.iter(qn('w:tc')):
    pr = tc.find(qn('w:tcPr'))
    if pr.find(qn('w:shd')) is None:
        s = OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),'FFFFFF')
        va = pr.find(qn('w:vAlign'))
        (va.addprevious(s) if va is not None else pr.append(s))
for p in body.findall(qn('w:p')):
    if not ''.join(x.text or '' for x in p.iter(qn('w:t'))).strip(): continue
    ppr = p.find(qn('w:pPr'))
    if ppr is None:
        ppr = OxmlElement('w:pPr'); p.insert(0, ppr)
    if ppr.find(qn('w:shd')) is None:
        s = OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),'FFFFFF')
        # shd must precede spacing/ind/jc/rPr
        for tag in ('w:tabs','w:suppressAutoHyphens','w:spacing','w:ind','w:contextualSpacing','w:jc','w:rPr'):
            a = ppr.find(qn(tag))
            if a is not None: a.addprevious(s); break
        else: ppr.append(s)
for tr in t._tbl.findall(qn('w:tr')):
    pr = tr.find(qn('w:trPr'))
    if pr is None:
        pr = OxmlElement('w:trPr'); tr.insert(1 if tr.find(qn('w:tblPrEx')) is not None else 0, pr)
    pr.append(OxmlElement('w:cantSplit'))
prev = t._tbl.getprevious()
if prev is not None and prev.tag == qn('w:p'):
    ppr = prev.find(qn('w:pPr'))
    if ppr is None:
        ppr = OxmlElement('w:pPr'); prev.insert(0, ppr)
    ppr.insert(0, OxmlElement('w:pageBreakBefore'))
    for sp in ppr.findall(qn('w:spacing')): ppr.remove(sp)
    sp = OxmlElement('w:spacing'); sp.set(qn('w:before'),'0'); sp.set(qn('w:after'),'0'); sp.set(qn('w:line'),'2300'); sp.set(qn('w:lineRule'),'exact')
    jc = ppr.find(qn('w:jc')); rp_ = ppr.find(qn('w:rPr'))
    a_ = jc if jc is not None else rp_
    (a_.addprevious(sp) if a_ is not None else ppr.append(sp))
# white page background too
bg = d.element.find(qn('w:background'))
if bg is None:
    bg = OxmlElement('w:background'); bg.set(qn('w:color'),'FFFFFF'); d.element.insert(0, bg)
for p in d.paragraphs:
    if p.text.startswith('Title:') or 'Murshidi' in p.text and len(p.text) < 40:
        pass
for p in d.paragraphs:
    if p.text.startswith('Title:'):
        rs=p.runs
        rs[2].text='Murshidi AI: An Intelligent Platform for Academic Planning, Lecture Understanding, and Career Guidance'
        rs[3].text=''; rs[4].text=''
d.save(dst)
