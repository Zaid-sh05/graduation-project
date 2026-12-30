import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

d = docx.Document()
sec = d.sections[0]; sec.page_height, sec.page_width = Cm(29.7), Cm(21)
for m in ('left_margin', 'right_margin'): setattr(sec, m, Cm(1.8))
sec.top_margin = sec.bottom_margin = Cm(1.5)
st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(9.5); st.font.color.rgb = RGBColor(0, 0, 0)
st.element.rPr.rFonts.set(qn('w:cs'), 'Arial')

def rtl(p):
    pPr = p._p.get_or_add_pPr(); b = OxmlElement('w:bidi'); pPr.append(b); p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_after = Pt(3); p.paragraph_format.space_before = Pt(0)
def run(p, t, bold=False, size=None):
    r = p.add_run(t); r.bold = bold; r.font.color.rgb = RGBColor(0, 0, 0)
    rPr = r._r.get_or_add_rPr(); rPr.append(OxmlElement('w:rtl'))
    if bold: rPr.append(OxmlElement('w:bCs'))
    if size: r.font.size = Pt(size)
    return r
def H(t):
    p = d.add_paragraph(); rtl(p); p.paragraph_format.space_before = Pt(6); run(p, t, True, 11.5)
def P(t, bold_lead=None):
    p = d.add_paragraph(); rtl(p)
    if bold_lead: run(p, bold_lead, True)
    run(p, t)
def B(t, lead=None):
    p = d.add_paragraph(); rtl(p); p.paragraph_format.right_indent = Cm(0.5)
    run(p, '• '); 
    if lead: run(p, lead, True)
    run(p, t)
def shade(c, fill):
    tcPr = c._tc.get_or_add_tcPr(); s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:fill'), fill); tcPr.append(s)
def table(rows, widths, head=True):
    t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'
    tblPr = t._tbl.tblPr; bd = OxmlElement('w:bidiVisual'); tblPr.append(bd)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = t.cell(i, j); c.width = Cm(widths[j]); shade(c, 'E8EEF9' if (head and i == 0) else 'FFFFFF')
            p = c.paragraphs[0]; rtl(p); p.paragraph_format.space_after = Pt(1); run(p, v, bold=(head and i == 0), size=8.5)
    d.add_paragraph().paragraph_format.space_after = Pt(0)


p = d.add_paragraph(); rtl(p); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; run(p, 'Murshidi-AI: Bridging The Gap Between Academia And Real World', True, 14)
p = d.add_paragraph(); rtl(p); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run(p, 'ورقة عرض على المشرف د. حسام المحاسنة | مشروع تخرج 1 | 31 كانون الأول 2026', size=8.5)

H('1. ما الذي تغيّر ولماذا')
P('كان المشروع يركّز على تحليل المحاضرات (تقطيع الفيديو والتفريغ الصوتي والتلخيص). غيّرنا الاتجاه إلى فجوة أوضح يعيشها الخريج: ما يدرسه الطالب نظرياً في الشرائح لا يصله بمشاكل الشركات الفعلية. المنصة الآن تحوّل كل موضوع يدرسه الطالب إلى ثلاث خطوات متتابعة:')
B('الطالب يكتب المقرر ونطاق الشرائح، فيُحدَّد الموضوع والمفاهيم المرتبطة به.', 'تحديد الموضوع: ')
B('مختبر تفاعلي بواجهة محادثة، يغيّر فيه الطالب المعاملات ويرى النتيجة فوراً (فشل عقدة في نظام موزّع، طبقات شبكة عصبية، مرشح التفاف، حالة RNN، تمثيل نص، شجرة قرار).', 'تجربة: ')
B('مسألة بنمط شركة على نفس المختبر، تُقيَّم بمعايير ثابتة، ونتيجتها تُسجَّل كدليل على مهارة وتظهر في المرشد المهني.', 'تطبيق: ')
P('الخطة الأكاديمية ومحاكاة What-If تبقى كما هي: وحدة منفصلة تعتمد على قواعد، ولا يكتب فيها أي ذكاء اصطناعي توليدي.')

H('2. الفجوة التي نسدّها')
P('الأدوات الحالية تغطي أجزاءً منفصلة: مختبرات تفاعلية لموضوع واحد (مثل TensorFlow Playground وCNN Explainer)، ومنصات مسائل ومسابقات (مثل Kaggle)، ومنصات مهارات ووظائف. ما نقترحه هو الربط بينها في حلقة واحدة مرتبطة بمقررات الطالب وخطته الأكاديمية، بواجهة عربية، مع سجل مهارات لا يُظهر مستوى إلا عند وجود دليل. هذا الادعاء سيُتحقق منه في الفصل الثاني من مصادر فعلية قبل اعتماده بصيغته النهائية.')

H('3. كيف سنعمل (المنهجية بإيجاز)')
B('نحدد المواضيع والمفاهيم التي سيغطيها الإصدار الأول من مقررات الطالب، ونكتبها كبيانات.', 'الخطوة 1، المتطلبات: ')
B('نصمم لكل مختبر معاملاته ومخرجاته وملاحظات التفسير، ونكتب المسائل ومعايير تقييمها.', 'الخطوة 2، التصميم: ')
B('نبني في دورات قصيرة، وكل دورة تنتج جزءاً يعمل ويُجرَّب قبل الانتقال لما بعده.', 'الخطوة 3، البناء: ')
B('نختبر المختبرات والمصحّح داخلياً بحالات مرجعية، ونراجع الواجهة والمحتوى داخل الفريق.', 'الخطوة 4، التحقق الداخلي: ')
B('تجربة مع طلاب فعليين، وقياس الفائدة وسهولة الاستخدام، وتُعرض النتائج في مشروع التخرج 2.', 'الخطوة 5، التقييم: ')
P('قرارات تصميم تقلل المخاطر: المختبرات قوالب جاهزة بمعاملات داخل المتصفح بدل توليد برمجيات بالذكاء الاصطناعي، والمهام على بيانات اصطناعية وشركات خيالية، ولا نعتمد على أي واجهة خارجية في العرض.')

H('4. ما يُسلَّم الآن وما يُؤجَّل')
table([
 ['مشروع تخرج 1 (هذا الفصل)', 'مشروع تخرج 2 (الفصل الثاني)'],
 ['المقدمة، الأعمال المشابهة، المنهجية، وتصميم النظام. نموذج أولي جزئي إن سمح الوقت.', 'بناء المنصة، والتقييم مع الطلاب، والنتائج، والخاتمة.'],
], [8.6, 8.6])

H('5. ما نطلبه منك')
B('تأكيد النطاق الجديد وتسمية المشروع بالاسم أعلاه في النماذج والتقرير.')
B('ملاحظاتك على صياغة الفجوة وعلى ترتيب فصول التقرير.')
B('توجيهك بشأن إجراءات الموافقة على تجربة الطلاب في الفصل الثاني.')
P('الملفات: docs/pivot-architecture-v2.md (التصميم الكامل) ، docs/Workflow.png (خطة العمل).', 'المراجع: ')
d.save('docs/Supervisor_Brief_AR.docx')
