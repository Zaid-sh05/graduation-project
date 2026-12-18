import copy, re, sys
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
src, dst = sys.argv[1], sys.argv[2]
d = docx.Document(src)
P = d.paragraphs
def sub(run, pairs):
    t = run.text
    for pat, val in pairs: t = re.sub(pat, val, t, count=1)
    run.text = t
DOTS = r'\.{3,}'
sub(P[2].runs[0], [(r'القسم: \.{3,}', 'القسم: الذكاء الاصطناعي وعلم البيانات')]); P[2].runs[1].text='الثاني 2025/2026'
sub(P[3].runs[0], [(r'\.{3,}', 'Murshidi AI: منصة ذكية للتخطيط الأكاديمي وفهم المحاضرات وتوجيه المسارات المهنية')])
sub(P[4].runs[0], [(r'المشرف: \.{3,}', 'المشرف: د. حسام المحاسنة'), (r'رقم المساق: \.{3,}', 'رقم المساق: 40684101')])

t = d.tables[0]
base_rpr = None
for r_ in d.element.body.iter(qn('w:r')):
    base_rpr = r_.find(qn('w:rPr'))
    if base_rpr is not None: break
def put(tc, lines, sz=20):
    ps = tc.findall(qn('w:p'))
    for extra in ps[1:]: tc.remove(extra)
    p0 = ps[0]
    for r in p0.findall(qn('w:r')): p0.remove(r)
    for i, line in enumerate(lines):
        p = p0 if i == 0 else copy.deepcopy(p0)
        if i: 
            for r in p.findall(qn('w:r')): p.remove(r)
            tc.append(p)
        r = OxmlElement('w:r'); rp = copy.deepcopy(base_rpr) if base_rpr is not None else OxmlElement('w:rPr')
        for tag in ('w:b','w:bCs','w:sz','w:szCs'):
            for e in rp.findall(qn(tag)): rp.remove(e)
        s = OxmlElement('w:sz'); s.set(qn('w:val'), str(sz)); rp.append(s)
        s = OxmlElement('w:szCs'); s.set(qn('w:val'), str(sz)); rp.append(s)
        r.append(rp); tt = OxmlElement('w:t'); tt.text = line; tt.set(qn('xml:space'),'preserve'); r.append(tt); p.append(r)
PH = [
 (["فصل المقدمة (Introduction): المشكلة والأهداف والنطاق", "جمع ومراجعة الأوراق البحثية والأعمال المشابهة", "تحديد مقاييس التقييم"], "22 كانون الأول 2026",
  ["أحمد: كتابة المقدمة", "هشام: جمع الأوراق وتلخيصها", "زيد: إعداد مستودع GitHub"]),
 (["فصل الأعمال المشابهة (Related Work) ومقارنتها بمرشدي", "تصميم المنهجية: المعمارية العامة وخط معالجة المحاضرات", "تصميم محرك القواعد الأكاديمي والمرشد المهني"], "29 كانون الأول 2026",
  ["هشام: كتابة Related Work", "زيد: معمارية النظام والواجهات", "إبراهيم: خط معالجة المحاضرات", "أحمد: محرك القواعد والمرشد المهني"]),
 (["فصل المنهجية (Methodology) بصيغته الكاملة", "نموذج أولي (Prototype) يوضّح المنهجية", "تجربة إثبات مفهوم لتفريغ المحاضرات"], "7 كانون الثاني 2027",
  ["الجميع: كتابة قسم المنهجية الخاص بكل عضو", "زيد: تطوير النموذج الأولي", "إبراهيم: تجربة التفريغ بالصوت والشرائح"]),
 (["مراجعة التقرير مع المشرف وإجراء التعديلات", "تحقق أولي من المنهجية (قياس WER على عينة، واختبار عينة من قواعد الخطة)"], "12 كانون الثاني 2027",
  ["الجميع: تعديل أقسام التقرير حسب ملاحظات المشرف", "إبراهيم وأحمد: نتائج التحقق الأولي"]),
 (["تقرير مشروع التخرج 1 (المقدمة، الأعمال المشابهة، المنهجية)", "عرض تقديمي ونموذج أولي توضيحي", "ملاحظة: التنفيذ الكامل والنتائج والخاتمة تُسلَّم في مشروع التخرج 2 (الفصل القادم)"], "15 كانون الثاني 2027 (أو حسب موعد المناقشة)",
  ["الجميع: تسليم التقرير والتدرب على العرض", "زيد: تجهيز العرض التقديمي"]),
]
rows = t.rows
for i,(out,date,resp) in enumerate(PH):
    cs = rows[1+i]._tr.findall(qn('w:tc'))
    put(cs[1], out, 18); put(cs[2], [date], 18); put(cs[3], resp, 18)

# dark-mode safety (same approach as Report 2)
body = d.element.body
for r in body.iter(qn('w:r')):
    rp = r.find(qn('w:rPr'))
    if rp is None: rp = OxmlElement('w:rPr'); r.insert(0, rp)
    for c in rp.findall(qn('w:color')):
        if c.get(qn('w:val')) in (None,'auto','FFFFFF'): rp.remove(c)
    if rp.find(qn('w:color')) is None:
        c = OxmlElement('w:color'); c.set(qn('w:val'),'000000')
        a = None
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
d.save(dst)
