import copy, re, sys
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
src, dst = sys.argv[1], sys.argv[2]
d = docx.Document(src); P = d.paragraphs
def sub(run, pairs):
    t = run.text
    for pat, val in pairs: t = re.sub(pat, val, t, count=1)
    run.text = t
def setp(p, text):
    runs = p.runs; runs[0].text = text
    for r in runs[1:]: r.text = ''
sub(P[2].runs[0], [(r'القسم: \.{3,}', 'القسم: الذكاء الاصطناعي وعلم البيانات'), (r'العام الجامعي: \.{3,}', 'العام الجامعي: الأول 2026/2027')])
sub(P[3].runs[0], [(r'\.{3,}', 'Murshidi AI: منصة ذكية للتخطيط الأكاديمي وفهم المحاضرات وتوجيه المسارات المهنية')])
sub(P[4].runs[0], [(r'المشرف: \.{3,}', 'المشرف: د. حسام المحاسنة'), (r'رقم المساق: \.{3,}', 'رقم المساق: 40684101')])
sub(P[5].runs[0], [(r'الأسبوع: \.{2,}', 'الأسبوع: العاشر (19–25 كانون الأول 2026)'), (r'تاريخ اللقاء: \.{2,}', 'تاريخ اللقاء: 24/12/2026')])
sub(P[6].runs[0], [(r'اسم المقيم / المشرف: \.{3,}', 'اسم المقيم / المشرف: د. حسام المحاسنة')])

t = d.tables[0]
trs = t._tbl.findall(qn('w:tr'))
trs[3].addnext(copy.deepcopy(trs[3]))   # 4 students
base_rpr = None
for r_ in d.element.body.iter(qn('w:r')):
    base_rpr = r_.find(qn('w:rPr'))
    if base_rpr is not None: break
def put(tc, lines, sz=18):
    ps = tc.findall(qn('w:p')); p0 = ps[0]
    for e in ps[1:]: tc.remove(e)
    for r in p0.findall(qn('w:r')): p0.remove(r)
    for i, line in enumerate(lines):
        p = p0
        if i:
            p = copy.deepcopy(p0)
            for r in p.findall(qn('w:r')): p.remove(r)
            tc.append(p)
        r = OxmlElement('w:r'); rp = copy.deepcopy(base_rpr) if base_rpr is not None else OxmlElement('w:rPr')
        for tag in ('w:b','w:bCs','w:sz','w:szCs'):
            for e in rp.findall(qn(tag)): rp.remove(e)
        for tag in ('w:sz','w:szCs'):
            s = OxmlElement(tag); s.set(qn('w:val'), str(sz)); rp.append(s)
        r.append(rp); tt = OxmlElement('w:t'); tt.text = line; tt.set(qn('xml:space'),'preserve'); r.append(tt); p.append(r)
S = [
 ("Hesham Mohammad Isaid Yehya","202320712",
  ["الإنجاز: إعداد سيناريوهات تقييم للمساعد التعليمي باستخدام RAG، وتصنيف الأسئلة حسب مستوى الصعوبة ومدى ارتباط الإجابات بمصادر المحاضرات.",
   "الدليل: جدول حالات الاختبار ومعايير التحقق من الإجابات."]),
 ("Ibraheem Basheer Adnan Shraiteh","202310794",
  ["الإنجاز: دراسة آلية تقسيم محتوى المحاضرات إلى مقاطع مترابطة وربط النصوص المستخرجة بالتوقيت الزمني المناسب لتسهيل الرجوع إلى أجزاء المحاضرة.",
   "الدليل: مخطط آلية تقسيم المحتوى وعينة من المقاطع المهيكلة."]),
 ("Zaid Mohammad Ahmad Alshobaki","202420491",
  ["الإنجاز: تطوير تدفق التنقل بين صفحات النموذج الأولي وتحسين عرض البيانات التجريبية ودعم الواجهات باللغتين العربية والإنجليزية.",
   "الدليل: صفحات النموذج الأولي وتحديثاتها على GitHub."]),
 ("Ahmed Nibras Ahmed Abu Mallooh","202311088",
  ["الإنجاز: إعداد سيناريوهات اختبار للتخطيط الأكاديمي تشمل تعارض المتطلبات السابقة وتجاوز الساعات الدراسية، ودراسة آلية تحديد الفجوة المهارية للطالب.",
   "الدليل: جدول السيناريوهات وحالات التحقق من القواعد الأكاديمية."]),
]
rows = t.rows
for i,(n,id_,lines) in enumerate(S):
    cs = rows[1+i]._tr.findall(qn('w:tc'))
    put(cs[0], [n, id_]); put(cs[-1], lines)
D = {
 5: ["• تحديد آلية موحدة لربط الإجابات المولدة بالمصادر الأصلية.", "• التعامل مع الحالات الاستثنائية في التخطيط الأكاديمي وتوافقها مع الخطة الدراسية."],
 6: [],   # supervisor feedback: to be completed after the meeting
 7: ["• اعتماد مجموعة موحدة من حالات الاختبار للتحقق من مخرجات النظام.", "• مراجعة اتساق البيانات التجريبية بين وحدات المنصة المختلفة."],
 8: ["• استكمال توثيق المنهجية وتصميم مكونات النظام.", "• مراجعة فصل الأعمال المشابهة وتجهيز النسخة المحدثة من التقرير.", "• موعد التسليم: 29 كانون الأول 2026."],
}
for idx, lines in D.items():
    if lines: put(rows[idx+1]._tr.findall(qn('w:tc'))[-1], lines)

# dark-mode safety (same approach as earlier forms)
body = d.element.body
for r in body.iter(qn('w:r')):
    rp = r.find(qn('w:rPr'))
    if rp is None: rp = OxmlElement('w:rPr'); r.insert(0, rp)
    for c in rp.findall(qn('w:color')):
        if c.get(qn('w:val')) in (None,'auto','FFFFFF'): rp.remove(c)
    if rp.find(qn('w:color')) is None:
        c = OxmlElement('w:color'); c.set(qn('w:val'),'000000'); a = None
        for tag in ('w:sz','w:szCs','w:highlight','w:u','w:lang'):
            a = rp.find(qn(tag))
            if a is not None: break
        (a.addprevious(c) if a is not None else rp.append(c))
for tc in body.iter(qn('w:tc')):
    pr = tc.find(qn('w:tcPr'))
    if pr.find(qn('w:shd')) is None:
        s = OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),'FFFFFF')
        va = pr.find(qn('w:vAlign')); (va.addprevious(s) if va is not None else pr.append(s))
for p in body.findall(qn('w:p')):
    if not ''.join(x.text or '' for x in p.iter(qn('w:t'))).strip(): continue
    ppr = p.find(qn('w:pPr'))
    if ppr is None: ppr = OxmlElement('w:pPr'); p.insert(0, ppr)
    if ppr.find(qn('w:shd')) is None:
        s = OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),'FFFFFF')
        for tag in ('w:tabs','w:suppressAutoHyphens','w:spacing','w:ind','w:contextualSpacing','w:jc','w:rPr'):
            a = ppr.find(qn(tag))
            if a is not None: a.addprevious(s); break
        else: ppr.append(s)
for tr in t._tbl.findall(qn('w:tr')):
    pr = tr.find(qn('w:trPr'))
    if pr is None: pr = OxmlElement('w:trPr'); tr.insert(0, pr)
    pr.append(OxmlElement('w:cantSplit'))
W=[2300,450,450,5816]
for gc,w in zip(t._tbl.find(qn('w:tblGrid')).findall(qn('w:gridCol')),W): gc.set(qn('w:w'),str(w))
for tr in t._tbl.findall(qn('w:tr')):
    col=0
    for tc in tr.findall(qn('w:tc')):
        pr=tc.find(qn('w:tcPr')); gs=pr.find(qn('w:gridSpan')); n=int(gs.get(qn('w:val'))) if gs is not None else 1
        pr.find(qn('w:tcW')).set(qn('w:w'),str(sum(W[col:col+n]))); pr.find(qn('w:tcW')).set(qn('w:type'),'dxa'); col+=n
d.save(dst)
