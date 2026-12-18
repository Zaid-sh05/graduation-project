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
sub(P[2].runs[0], [(r'القسم: \.{3,}', 'القسم: الذكاء الاصطناعي وعلم البيانات'), (r'العام الجامعي: \.{3,}', 'العام الجامعي: الثاني 2025/2026')])
P[3].runs[1].text = 'Murshidi AI: منصة ذكية للتخطيط الأكاديمي وفهم المحاضرات وتوجيه المسارات المهنية'
sub(P[4].runs[0], [(r'المشرف: \.{3,}', 'المشرف: د. حسام المحاسنة'), (r'رقم المساق: \.{3,}', 'رقم المساق: 40684101')])

t = d.tables[0]
trs = t._tbl.findall(qn('w:tr'))
trs[3].addnext(copy.deepcopy(trs[3]))          # 4 students, template has 3 rows
STU = [("Hesham Mohammad Isaid Yehya","202320712"),("Ibraheem Basheer Adnan Shraiteh","202310794"),
       ("Zaid Mohammad Ahmad Alshobaki","202420491"),("Ahmed Nibras Ahmed Abu Mallooh","202311088")]
SPEC = "الذكاء الاصطناعي وعلم البيانات"
base_rpr = None
for p in d.element.body.iter(qn('w:r')):
    base_rpr = p.find(qn('w:rPr')); 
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
rows = t.rows
for i,(n,id_) in enumerate(STU):
    cs = rows[1+i]._tr.findall(qn('w:tc'))
    put(cs[0], [n], 18); put(cs[1], [id_], 18); put(cs[2], [SPEC], 18)

D = {
 5: ["لا يوجد"],
 6: ["المشكلة: يعتمد الطالب على أدوات متفرقة لفهم المتطلبات السابقة، ومراجعة المحاضرات الطويلة، وتحديد نقاط ضعفه، واختيار مسار مهني. ولا توجد أداة تربط خطته الدراسية بما فهمه فعلاً وبمتطلبات سوق العمل، كما تخلط الأدوات الحالية النص المولَّد بالقواعد الأكاديمية دون مصادر قابلة للتحقق.",
     "الأهداف:",
     "1) بناء مخطط أكاديمي قائم على القواعد يتحقق من المتطلبات السابقة ويحاكي سيناريوهات «ماذا لو».",
     "2) تحويل المحاضرات المسجلة إلى ملخصات موثّقة بالتوقيت باستخدام تحويل الكلام إلى نص (STT) وOCR للشرائح.",
     "3) تطوير مساعد تعليمي (RAG) مع اختبارات على مستوى الموضوع.",
     "4) بناء مرشد مهني يحدد فجوات المهارات باستخدام ESCO وO*NET.",
     "5) إضافة مساعد صوتي اختياري للتنقل بين صفحات المنصة.",
     "6) تقييم النموذج الأولي بحالات اختبار وتجارب مع طلبة."],
 7: ["منصة ويب ثنائية اللغة (عربي/إنجليزي) ضمن تخصص الذكاء الاصطناعي وعلم البيانات. نطاق النسخة الأولى: خطة جامعية واحدة، و2–3 مساقات، وفيديو محاضرة تجريبي قصير، ومساران مهنيان.",
     "يغطي المشروع معالجة الكلام والصور، واسترجاع المعلومات (RAG)، وأنظمة التوصية، وهندسة البرمجيات."],
 8: ["نموذج أولي (Prototype) لمنصة ويب يتضمن: لوحة الطالب والمخطط الأكاديمي، وصفحة ذكاء المحاضرات (ملخص بالتوقيتات)، ومساعداً تعليمياً مع اختبارات، ومرشداً مهنياً، ووضع عرض (Demo Mode) لمناقشة اللجنة.",
     "المخرجات: المنصة، والشيفرة على GitHub، وتقرير نهائي، وتقييم بمقاييس مثل WER وrecall@k."],
 9: ["الأدوات: Python وFastAPI، وReact/Next.js، وSupabase (PostgreSQL وpgvector)، وFFmpeg وPySceneDetect وfaster-whisper وOCR، ونماذج لغوية مفتوحة المصدر أو بخطط مجانية، وESCO وO*NET.",
     "مخرجات التعلم: تصميم أنظمة ذكاء اصطناعي متعددة الوسائط، وبناء خط معالجة بيانات، وتقييم النماذج بمقاييس كمية، والعمل الجماعي وإدارة المشاريع."],
 10: ["طلبة الجامعات، خصوصاً تخصصات تكنولوجيا المعلومات والذكاء الاصطناعي في جامعة عمّان العربية، والطلبة ذوو الاحتياجات الخاصة عبر المساعد الصوتي.",
      "الارتباط بسوق العمل: مسارات مهنية مثل Data Engineering وMLOps وData Science وComputer Vision، وخطط تعلم مبنية على فجوات المهارات."],
}
rows = t.rows
for idx, lines in D.items():
    cs = rows[idx+1]._tr.findall(qn('w:tc'))
    put(cs[-1], lines)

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
