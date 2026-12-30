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
run(p, 'ملخص المشروع | مشروع تخرج 1 | جامعة عمّان العربية | المشرف: د. حسام المحاسنة | تاريخ الملخص: 31 كانون الأول 2026', size=8.5)

H('1. المشكلة والفكرة')
P('خريجو تخصصات تقنية المعلومات يواجهون فجوة بين شرائح المحاضرات النظرية ومشاكل الشركات الفعلية. الفكرة: كل موضوع يدرسه الطالب اليوم يتحول فوراً إلى تجربة عملية تفاعلية، ثم إلى مشكلة بنمط شركة حقيقية، وتنعكس نتيجتها على خريطة مهاراته المهنية.')

H('2. حلقة المنتج (V1)')
table([
 ['المرحلة', 'ماذا يحدث', 'كيف تعمل'],
 ['1. إدخال الموضوع', 'الطالب يكتب المقرر ونطاق الشرائح (مثلاً DE-310 شرائح 9-14) أو يختار من كتالوج', 'مصنّف قائم على قواعد يربط النص بمفاهيم محددة'],
 ['2. مختبر المحاكاة', 'واجهة محادثة تعرض مختبراً بمعاملات قابلة للتغيير: يتوقع الطالب، يغيّر، يلاحظ', '6 قوالب جاهزة بمعاملات، تعمل داخل المتصفح بلا LLM'],
 ['3. مهام الشركات', 'مشكلة بنمط شركة على نفس المختبر بسيناريوهات مخفية', 'مصحّح حتمي بمعايير، والنتيجة تُسجَّل في سجل المهارات'],
 ['المرشد المهني', 'مستوى كل مهارة يظهر فقط حيث يوجد دليل، وإلا "لم يُقَس"', 'يقرأ سجل المهارات ويعرض الجاهزية مع نسبة التغطية'],
], [3.0, 7.3, 6.9])
P('الخطة الأكاديمية ومحاكاة What-If تبقى وحدة منفصلة حتمية (deterministic) لا يكتب فيها أي ذكاء اصطناعي. أُلغي تقطيع الفيديو وتفريغ المحاضرات (ASR) والاختبار الثابت.', 'ملاحظة: ')

H('3. مختبرات المحاكاة الستة')
table([
 ['المختبر', 'ما يتحكم به الطالب', 'ما يراه'],
 ['فشل العقد (Big Data)', 'إيقاف عقدة، مستوى الاتساق، عدد النسخ', 'التحويل للعقد الباقية، إعادة توزيع الـ shards، زمن الاستجابة'],
 ['شبكة عصبية (DL)', 'عدد الطبقات والخلايا، معدل التعلم، تعديل وزن', 'حدود القرار، التنشيط، الخسارة، علامة الـ overfitting'],
 ['الالتفاف (CNN)', 'نواة 3x3، stride، padding، pooling', 'خريطة الميزات وعمليات الضرب لكل بكسل'],
 ['الحالة المخفية (RNN)', 'جملة، مقياس الوزن المتكرر، نوع الخلية', 'خريطة الحالة المخفية وحساسية كل كلمة'],
 ['فهم النص (NLP)', 'نوع التقطيع، وزن TF-IDF، التطبيع', 'الرموز، تشابه جيب التمام وترتيب النتائج'],
 ['حد القرار (ML)', 'عمق الشجرة، الضجيج، الحد الأدنى للورقة', 'دقة التدريب مقابل التحقق وحدود التقسيم'],
], [3.6, 6.2, 7.4])

H('4. التقنيات وحدود الإصدار الأول')
B('الواجهة: React وTypeScript وVite بواجهة عربية RTL ومصطلحات تقنية لاتينية، والنموذج الأولي موجود في prototype/.', 'V1: ')
B('لا مكتبات جديدة ولا LLM. القوالب مكتوبة بيدنا لمنع انهيار العرض وثغرات XSS، والسرد نصوص جاهزة.', 'الاعتمادية: ')
B('FastAPI وPostgreSQL/pgvector، وتصنيف بالتضمينات، وسرد اختياري عبر LLM. المستخدمون في V1 طلاب IT فقط، وبقية التخصصات في V2 عبر بيانات لا كود.', 'V2: ')
B('مهام بنمط Kaggle وHugging Face تستند إلى بيانات اصطناعية وشركات خيالية، بلا استدعاء أي واجهة خارجية.', 'المهام: ')

H('5. التقييم')
P('بروتوكولات القياس مكتوبة في الوثيقة (مثل دقة المصنّف، وقت إكمال المهمة، قابلية الاستخدام)، ولا توجد أي نتائج مقاسة بعد. النتائج وأي أرقام تخص مشروع التخرج 2 (فصل Results).')
P('تجربة المحاضرات السابقة (3 فيديوهات يوتيوب، تصحيح يدوي من هشام وإبراهيم) كانت أولية وصغيرة العينة، وتُحفظ كدليل مؤرشف ولا تُقدَّم كمساهمة للمنتج.', 'دراسة الجدوى السابقة: ')

H('6. الحالة والخطة حتى المناقشة (9 كانون الثاني 2027)')
B('القرار المتخذ: إعادة كتابة الفصول 1 إلى 3 حول النطاق الجديد قبل تجميد التقرير في 4 كانون الثاني (الخيار O-B في الوثيقة).')
B('أحمد: الفصل 1 والملخص. إبراهيم: الفصل 2 (أدبيات المحاكاة التعليمية، فجوة المهارات، التخطيط الأكاديمي). زيد: الفصل 3 والنموذج الأولي. هشام: التقارير والنماذج الأسبوعية والتحقق من الاتساق.')
B('يلزم موافقة المشرف على تغيير النطاق قبل تعديل النماذج المقدَّمة، والمطلوب بحلول 2 كانون الثاني.')
B('تقدير بناء النموذج الأولي المتكامل (S1-S7) نحو 20 يوم عمل للفرد، وهو لا يتسع في 9 أيام، فالمستهدف شريحة جزئية (S1-S4) إن سمح الوقت، والباقي لمشروع التخرج 2.')
B('بنود مفتوحة: Hugging Face أم Higgsfield AI (افتراضنا Hugging Face)، ورموز المقررات التجريبية، وموافقة المكتبات.')
P('التفاصيل الكاملة: docs/pivot-architecture-v2.md ، والرسم: docs/Workflow.png', 'المراجع: ')
d.save('docs/Project_Summary_AR.docx')
