import { useMemo, useState } from 'react'
import type { ComponentType } from 'react'
import { createRoot } from 'react-dom/client'
import type { Root } from 'react-dom/client'
import {
  AlertTriangle,
  ArrowLeft,
  ArrowUpLeft,
  BarChart3,
  Bell,
  BookOpen,
  BrainCircuit,
  BriefcaseBusiness,
  Check,
  CheckCircle2,
  ChevronLeft,
  CircleHelp,
  Clock3,
  ExternalLink,
  FileText,
  GraduationCap,
  LayoutDashboard,
  Lightbulb,
  ListChecks,
  LockKeyhole,
  Menu,
  MessageCircle,
  Pause,
  Play,
  PlayCircle,
  Route,
  Search,
  ShieldCheck,
  SlidersHorizontal,
  Sparkles,
  Target,
  UploadCloud,
  Video,
  X,
} from 'lucide-react'
import './styles.css'

type Page = 'dashboard' | 'plan' | 'lectures' | 'tutor' | 'adaptive' | 'career' | 'demo'
type IconType = ComponentType<{ size?: number; strokeWidth?: number; className?: string }>

type Course = {
  code: string
  name: string
  credits: number
  status: 'passed' | 'current' | 'next'
  grade?: string
  prereq?: string
}

const courses: Course[] = [
  { code: 'AI-201', name: 'أساسيات الذكاء الاصطناعي', credits: 3, status: 'passed', grade: 'A-' },
  { code: 'DS-210', name: 'إحصاء وتحليل البيانات', credits: 3, status: 'passed', grade: 'B+' },
  { code: 'DE-310', name: 'هندسة البيانات', credits: 3, status: 'current', prereq: 'DS-210' },
  { code: 'ML-320', name: 'تعلم الآلة التطبيقي', credits: 3, status: 'current', prereq: 'AI-201' },
  { code: 'MLO-401', name: 'تشغيل نماذج التعلم الآلي', credits: 3, status: 'next', prereq: 'ML-320' },
  { code: 'CV-402', name: 'الرؤية الحاسوبية', credits: 3, status: 'next', prereq: 'AI-201' },
]

const navItems: { id: Page; label: string; note?: string; icon: IconType }[] = [
  { id: 'dashboard', label: 'نظرة عامة', icon: LayoutDashboard },
  { id: 'plan', label: 'الخطة الأكاديمية', icon: GraduationCap, note: '٣ مواد متبقية' },
  { id: 'lectures', label: 'ذكاء المحاضرات', icon: Video, note: 'محاضرة جاهزة' },
  { id: 'tutor', label: 'المساعد التعليمي', icon: MessageCircle },
  { id: 'adaptive', label: 'التعلم التكيفي', icon: BrainCircuit, note: '٢ فجوة' },
  { id: 'career', label: 'المرشد المهني', icon: BriefcaseBusiness },
]

const demoSteps = [
  { number: '01', title: 'نثبت نقطة البداية', caption: 'الخطة الأكاديمية', page: 'plan' as Page },
  { number: '02', title: 'نسأل ماذا لو؟', caption: 'أثر القرار', page: 'plan' as Page },
  { number: '03', title: 'نفكك المحاضرة', caption: 'Data Engineering', page: 'lectures' as Page },
  { number: '04', title: 'نختبر الفهم', caption: 'ETL مقابل ELT', page: 'tutor' as Page },
  { number: '05', title: 'نصل للمسار', caption: 'Data Engineer', page: 'career' as Page },
]

function pageFromPath(pathname: string): Page {
  const path = pathname.replace(/\/$/, '')
  if (path === '/plan' || path === '/lectures' || path === '/tutor' || path === '/adaptive' || path === '/career' || path === '/demo') return path.slice(1) as Page
  return 'dashboard'
}

const paths = [
  { id: 'Data Engineer', ar: 'مهندس بيانات', desc: 'يبني خطوط البيانات والبنية التي تجعل التحليل ممكنًا.', match: 82, accent: 'teal', skills: ['SQL', 'ETL / ELT', 'Data Modeling', 'Cloud Basics'] },
  { id: 'Data Scientist', ar: 'عالم بيانات', desc: 'يحوّل الأسئلة إلى نماذج وقرارات مبنية على البيانات.', match: 68, accent: 'violet', skills: ['Python', 'Statistics', 'ML', 'Storytelling'] },
  { id: 'MLOps', ar: 'مهندس MLOps', desc: 'يصل النموذج بالمنتج عبر نشر ومراقبة قابلة للتكرار.', match: 54, accent: 'amber', skills: ['Docker', 'CI/CD', 'Monitoring', 'Kubernetes'] },
  { id: 'Computer Vision', ar: 'رؤية حاسوبية', desc: 'يفهم الصور والفيديو ويحوّلها إلى إشارات قابلة للاستخدام.', match: 47, accent: 'coral', skills: ['OpenCV', 'CNNs', 'PyTorch', 'Image Data'] },
]

function LogoMark() {
  return <div className="logo-mark" aria-label="شعار مرشدي"><span className="logo-dot dot-a" /><span className="logo-dot dot-b" /><span className="logo-dot dot-c" /><span className="logo-core">م</span></div>
}

function Badge({ children, tone = 'neutral', dot = false }: { children: React.ReactNode; tone?: 'neutral' | 'success' | 'warning' | 'info' | 'coral'; dot?: boolean }) {
  return <span className={`badge badge-${tone}`}>{dot && <span className="badge-dot" />}{children}</span>
}

function ProgressRing({ value, size = 78, label }: { value: number; size?: number; label?: string }) {
  const radius = 42
  const circumference = 2 * Math.PI * radius
  const dash = (value / 100) * circumference
  return <div className="progress-ring-wrap" style={{ width: size, height: size }}>
    <svg viewBox="0 0 100 100" className="progress-ring">
      <circle className="ring-track" cx="50" cy="50" r={radius} />
      <circle className="ring-value" cx="50" cy="50" r={radius} style={{ strokeDasharray: `${dash} ${circumference}`, transform: 'rotate(-90deg)', transformOrigin: '50% 50%' }} />
    </svg>
    <div className="ring-label"><strong>{value}%</strong>{label && <small>{label}</small>}</div>
  </div>
}

function SectionTitle({ eyebrow, title, description, action }: { eyebrow?: string; title: string; description?: string; action?: React.ReactNode }) {
  return <div className="section-title-row">
    <div>
      {eyebrow && <div className="eyebrow">{eyebrow}</div>}
      <h2>{title}</h2>
      {description && <p>{description}</p>}
    </div>
    {action}
  </div>
}

function StatCard({ icon: Icon, label, value, hint, tone }: { icon: IconType; label: string; value: string; hint: string; tone: string }) {
  return <div className={`stat-card stat-${tone}`}>
    <div className="stat-icon"><Icon size={18} /></div>
    <div className="stat-copy"><span>{label}</span><strong>{value}</strong><small>{hint}</small></div>
  </div>
}

function EmptyLine({ text }: { text: string }) {
  return <span className="inline-note"><span className="note-dot" />{text}</span>
}

function App() {
  const [activePage, setActivePage] = useState<Page>(() => pageFromPath(window.location.pathname))
  const [demoMode, setDemoMode] = useState(() => window.location.pathname === '/demo')
  const [demoStep, setDemoStep] = useState(0)
  const [whatIf, setWhatIf] = useState(false)
  const [lecturePlaying, setLecturePlaying] = useState(false)
  const [lectureProgress, setLectureProgress] = useState(42)
  const [quizAnswered, setQuizAnswered] = useState(false)
  const [quizScore, setQuizScore] = useState<number | null>(null)
  const [selectedPath, setSelectedPath] = useState('Data Engineer')
  const [toast, setToast] = useState('')
  const [mobileNav, setMobileNav] = useState(false)

  const selectedCareer = useMemo(() => paths.find((path) => path.id === selectedPath) ?? paths[0], [selectedPath])

  const navigate = (page: Page) => {
    setActivePage(page)
    setMobileNav(false)
    const target = page === 'dashboard' ? '/' : `/${page}`
    window.history.pushState({}, '', target)
  }

  const notify = (message: string) => {
    setToast(message)
    window.setTimeout(() => setToast(''), 2600)
  }

  const startDemo = () => {
    setDemoMode(true)
    setDemoStep(0)
    navigate('demo')
    notify('وضع العرض جاهز — نبدأ من الخطة الأكاديمية')
  }

  const advanceDemo = () => {
    if (demoStep === demoSteps.length - 1) {
      setDemoStep(0)
      setWhatIf(false)
      setQuizAnswered(false)
      setQuizScore(null)
      navigate('demo')
      notify('أعدنا السيناريو من البداية — الخطة هي نقطة الانطلاق')
      return
    }
    const next = Math.min(demoStep + 1, demoSteps.length - 1)
    setDemoStep(next)
    navigate(demoSteps[next].page)
    if (next === 1) setWhatIf(true)
    if (next === 3) setQuizAnswered(true)
    if (next === 4) setSelectedPath('Data Engineer')
    if (next === demoSteps.length - 1) notify('اكتمل سيناريو اللجنة — الفجوة والمسار واضحان')
  }

  const renderPage = () => {
    switch (activePage) {
      case 'plan': return <PlanPage whatIf={whatIf} setWhatIf={setWhatIf} notify={notify} />
      case 'lectures': return <LecturesPage playing={lecturePlaying} setPlaying={setLecturePlaying} progress={lectureProgress} setProgress={setLectureProgress} notify={notify} />
      case 'tutor': return <TutorPage answered={quizAnswered} setAnswered={setQuizAnswered} score={quizScore} setScore={setQuizScore} notify={notify} />
      case 'adaptive': return <AdaptivePage notify={notify} score={quizScore} />
      case 'career': return <CareerPage selectedPath={selectedPath} setSelectedPath={setSelectedPath} selectedCareer={selectedCareer} notify={notify} />
      case 'demo': return <DemoPage step={demoStep} advance={advanceDemo} navigate={navigate} selectStep={(index) => { setDemoStep(index); setWhatIf(index >= 1); setQuizAnswered(index >= 3); navigate(demoSteps[index].page) }} />
      default: return <DashboardPage startDemo={startDemo} navigate={navigate} />
    }
  }

  return <div className="app-shell" dir="rtl">
    <aside className={`sidebar ${mobileNav ? 'sidebar-open' : ''}`}>
      <div className="brand-block">
        <LogoMark />
        <div><strong>مرشدي</strong><span>MURSHIDI <b>AI</b></span></div>
      </div>
      <div className="profile-mini">
        <div className="avatar avatar-student">ر</div>
        <div><strong>رُبى أحمد</strong><span>AI & Data Science</span></div>
        <span className="online-dot" />
      </div>
      <div className="nav-label">مساحة الطالب</div>
      <nav className="main-nav">
        {navItems.map(({ id, label, note, icon: Icon }) => <button key={id} className={`nav-item ${activePage === id ? 'active' : ''}`} onClick={() => navigate(id)}>
          <Icon size={18} strokeWidth={activePage === id ? 2.4 : 1.8} />
          <span>{label}</span>
          {note && <small>{note}</small>}
        </button>)}
      </nav>
      <div className="sidebar-bottom">
        <button className={`demo-launch ${demoMode ? 'is-running' : ''}`} onClick={startDemo}><PlayCircle size={18} /><span>{demoMode ? 'العرض قيد التشغيل' : 'شغّل وضع العرض'}</span><ArrowLeft size={15} /></button>
        <div className="sidebar-footnote"><ShieldCheck size={15} /><span>كل توصية هنا قابلة للمراجعة</span></div>
      </div>
    </aside>

    <div className="main-shell">
      <header className="topbar">
        <button className="mobile-menu" onClick={() => setMobileNav((value) => !value)}><Menu size={20} /></button>
        <div className="breadcrumbs"><span>مساحة الطالب</span><ChevronLeft size={14} /><strong>{activePage === 'dashboard' ? 'نظرة عامة' : activePage === 'demo' ? 'وضع العرض' : navItems.find((item) => item.id === activePage)?.label}</strong></div>
        <div className="topbar-actions">
          <div className="search-field"><Search size={16} /><input placeholder="ابحث في خطتك أو محاضراتك" /><kbd>⌘ K</kbd></div>
          <button className="icon-button notification-button" aria-label="الإشعارات"><Bell size={18} /><span className="notification-dot" /></button>
          <button className="top-avatar" onClick={() => notify('ملف رُبى التجريبي — آخر حفظ منذ دقيقتين')}>ر</button>
        </div>
      </header>
      <main className="content-area">
        {demoMode && activePage !== 'demo' && <DemoStrip step={demoStep} navigate={() => navigate('demo')} />}
        {renderPage()}
      </main>
    </div>
    {toast && <div className="toast"><CheckCircle2 size={17} />{toast}</div>}
  </div>
}

function DemoStrip({ step, navigate }: { step: number; navigate: () => void }) {
  return <div className="demo-strip"><div><span className="demo-pulse" /><strong>وضع العرض</strong><span>الخطوة {step + 1} من 5</span></div><button onClick={navigate}>افتح لوحة السيناريو <ArrowLeft size={15} /></button></div>
}

function DashboardPage({ startDemo, navigate }: { startDemo: () => void; navigate: (page: Page) => void }) {
  return <>
    <div className="welcome-row">
      <div><div className="eyebrow">الخميس، ١٢ تشرين الثاني ٢٠٢٦ <span className="eyebrow-line" /></div><h1>خلّينا نشوف خطتك <em>بوضوح.</em></h1><p>صباح الخير يا رُبى. أمامك خطوة واحدة اليوم لتقريب الفجوة بين ما تفهمينه وما تريدين بناؤه.</p></div>
      <div className="welcome-actions"><button className="button button-primary" onClick={startDemo}><Play size={16} fill="currentColor" />شغّل سيناريو اللجنة</button><button className="button button-ghost" onClick={() => navigate('plan')}>استعرض الخطة <ArrowLeft size={16} /></button></div>
    </div>

    <div className="hero-insight">
      <div className="hero-insight-copy"><div className="pill-label"><span className="spark-dot" />إشارة من مرشدي</div><h2>نقطة قوتك واضحة، والفجوة التالية أضيق مما تبدو.</h2><p>نتائجك في <strong>SQL fundamentals</strong> مستقرة. التركيز الآن على ETL وData Modeling سيقرّبك من مسار هندسة البيانات.</p><button className="text-button" onClick={() => navigate('adaptive')}>افتح خريطة الفجوات <ArrowLeft size={15} /></button></div>
      <div className="hero-insight-meter"><ProgressRing value={68} label="من الخطة" /><span>١٢ من ١٨ ساعة</span><small>تقدم أكاديمي إرشادي</small></div>
      <div className="hero-grid-decoration"><i /><i /><i /><i /><i /><i /></div>
    </div>

    <div className="stats-grid">
      <StatCard icon={GraduationCap} label="الساعات المكتسبة" value="١٢ / ١٨" hint="+٣ هذا الفصل" tone="teal" />
      <StatCard icon={BookOpen} label="المواد الحالية" value="٠٢" hint="تقدم جيد في واحدة" tone="violet" />
      <StatCard icon={Target} label="نسبة الفهم" value="٧٤٪" hint="بعد آخر اختبار" tone="amber" />
      <StatCard icon={Route} label="جاهزية المسار" value="٦٨٪" hint="Data Engineer" tone="coral" />
    </div>

    <div className="dashboard-grid">
      <section className="panel progress-panel">
        <SectionTitle eyebrow="صورة مختصرة" title="أين تقف خطتك؟" description="من الخطة المعتمدة إلى المهارة التي تحتاجها الآن." action={<button className="icon-button"><SlidersHorizontal size={17} /></button>} />
        <div className="course-progress-list">
          <div className="course-progress-row"><div className="course-icon passed"><Check size={16} /></div><div className="course-progress-copy"><strong>مواد مكتملة</strong><span>أساسيات الذكاء الاصطناعي، إحصاء وتحليل البيانات</span></div><b>٢</b></div>
          <div className="course-progress-row"><div className="course-icon current"><Clock3 size={16} /></div><div className="course-progress-copy"><strong>مواد هذا الفصل</strong><span>هندسة البيانات، تعلم الآلة التطبيقي</span></div><b>٢</b></div>
          <div className="course-progress-row"><div className="course-icon next"><ArrowUpLeft size={16} /></div><div className="course-progress-copy"><strong>الخطوة التالية</strong><span>تشغيل النماذج + الرؤية الحاسوبية</span></div><b>٢</b></div>
        </div>
        <div className="progress-footer"><span>تقدّم الخطة</span><strong>٦٧٪</strong><div className="mini-progress"><i style={{ width: '67%' }} /></div><button className="text-button" onClick={() => navigate('plan')}>عرض التفاصيل <ArrowLeft size={14} /></button></div>
      </section>

      <section className="panel weakness-panel">
        <SectionTitle eyebrow="التعلم التكيفي" title="الموضوعات التي تستحق وقتك" description="استنتاج أولي مبني على إجاباتك الأخيرة." action={<Badge tone="warning" dot>تحتاج مراجعة</Badge>} />
        <div className="weakness-chart">
          <div className="chart-y"><span>قوي</span><span>جيد</span><span>يحتاج دعم</span></div>
          <div className="bars"><div className="bar-col"><i style={{ height: '76%' }} /><span>SQL</span></div><div className="bar-col"><i className="bar-warn" style={{ height: '44%' }} /><span>ETL</span></div><div className="bar-col"><i className="bar-warn" style={{ height: '36%' }} /><span>Modeling</span></div><div className="bar-col"><i style={{ height: '61%' }} /><span>Python</span></div><div className="bar-col"><i style={{ height: '55%' }} /><span>Stats</span></div></div>
        </div>
        <div className="recommendation-line"><Lightbulb size={16} /><span>ابدئي بمراجعة <strong>ETL مقابل ELT</strong> عبر ملخص المحاضرة، ثم أعيدي الاختبار القصير.</span><button className="round-arrow" onClick={() => navigate('tutor')}><ArrowLeft size={15} /></button></div>
      </section>

      <section className="panel action-panel">
        <SectionTitle eyebrow="الآن" title="خطوات مقترحة لك" />
        <div className="action-list">
          <button className="action-item" onClick={() => navigate('lectures')}><div className="action-icon teal-bg"><Video size={17} /></div><div><strong>راجعي محاضرة هندسة البيانات</strong><span>ملخص جاهز · ٠٨:٣٤ دقيقة</span></div><ArrowLeft size={15} /></button>
          <button className="action-item" onClick={() => navigate('tutor')}><div className="action-icon violet-bg"><MessageCircle size={17} /></div><div><strong>اسألي عن ETL و ELT</strong><span>مساعد المادة بانتظارك</span></div><ArrowLeft size={15} /></button>
          <button className="action-item" onClick={() => navigate('career')}><div className="action-icon amber-bg"><BriefcaseBusiness size={17} /></div><div><strong>راجعي فجوة Data Engineer</strong><span>٤ مهارات تحتاج بناء</span></div><ArrowLeft size={15} /></button>
        </div>
      </section>

      <section className="panel guardrail-panel">
        <div className="guardrail-head"><div className="guardrail-symbol"><ShieldCheck size={19} /></div><div><div className="eyebrow">شفافية مرشدي</div><h3>ماذا نعرف، وماذا لا ندّعي؟</h3></div></div>
        <div className="guardrail-row"><CheckCircle2 size={16} /><span>قواعد الخطة تحسب المتطلبات والساعات بشكل حتمي.</span></div>
        <div className="guardrail-row"><CheckCircle2 size={16} /><span>كل ملخص يظل إرشاديًا ويشير إلى مصدره.</span></div>
        <div className="guardrail-row muted"><LockKeyhole size={15} /><span>لا تسجيل رسمي ولا تأكيد لأهلية التخرج.</span></div>
        <div className="guardrail-row muted"><LockKeyhole size={15} /><span>لا ضمان لوظيفة أو دقة مطلقة للمخرجات.</span></div>
      </section>
    </div>
  </>
}

function PlanPage({ whatIf, setWhatIf, notify }: { whatIf: boolean; setWhatIf: (value: boolean) => void; notify: (message: string) => void }) {
  return <>
    <div className="page-heading"><div><div className="eyebrow">الإرشاد الأكاديمي <span className="eyebrow-line" /></div><h1>الخطة التي تعرفين أين تأخذك.</h1><p>نسخة تجريبية من خطة AI & Data Science — محدثة آخر مرة من بياناتك.</p></div><div className="heading-actions"><Badge tone="success" dot>الخطة نشطة</Badge><button className="button button-ghost" onClick={() => notify('تم حفظ نسخة العرض — لا يؤثر ذلك على السجل الرسمي')}>حفظ نسخة العرض</button></div></div>
    <div className="plan-overview-grid">
      <div className="plan-summary panel"><div className="plan-summary-top"><div><span className="label-overline">الخطة الحالية</span><h2>AI & Data Science</h2><span>بكالوريوس الذكاء الاصطناعي وعلم البيانات</span></div><ProgressRing value={67} label="مكتمل" /></div><div className="plan-facts"><div><span>الساعات المكتسبة</span><strong>١٢</strong></div><div><span>المتبقية</span><strong>٦</strong></div><div><span>الفصل الحالي</span><strong>الرابع</strong></div></div><div className="plan-bar"><span style={{ width: '67%' }} /></div></div>
      <div className="what-if-card panel"><div className="what-if-top"><div className="what-if-icon"><Sparkles size={19} /></div><div><span className="label-overline">مختبر القرار</span><h3>ماذا لو؟</h3></div><span className="beta-tag">تجريبي</span></div><p>غيّري قرارًا واحدًا وشاهدي أثره على المتطلبات التالية — دون أن نلمس تسجيلك الرسمي.</p><button className={`toggle-control ${whatIf ? 'on' : ''}`} onClick={() => { setWhatIf(!whatIf); notify(!whatIf ? 'تم تفعيل سيناريو ماذا لو' : 'تم إخفاء سيناريو ماذا لو') }}><span /><b>{whatIf ? 'السيناريو مفعّل' : 'فعّل المحاكاة'}</b></button></div>
    </div>
    {whatIf && <div className="what-if-result"><div className="result-icon"><Sparkles size={18} /></div><div><strong>سيناريو: تأجيل هندسة البيانات إلى الفصل الخامس</strong><p>سيبقى مسارك صالحًا، لكن مادة <b>MLOps</b> ستنتقل فصلًا واحدًا إلى الأمام بسبب المتطلب السابق. هذا تحليل إرشادي وليس قرار تسجيل.</p></div><Badge tone="warning">أثر متوسط</Badge></div>}
    <section className="panel table-panel"><SectionTitle eyebrow="خريطة المتطلبات" title="موادك في لقطة واحدة" description="حالة كل مادة كما يفهمها مرشدي من الخطة التجريبية." action={<div className="table-legend"><span><i className="legend-dot passed-dot" />مكتملة</span><span><i className="legend-dot current-dot" />حالية</span><span><i className="legend-dot next-dot" />قادمة</span></div>} /><div className="course-table"><div className="table-head"><span>المادة</span><span>الساعات</span><span>المتطلب السابق</span><span>الحالة</span><span /></div>{courses.map((course) => <div className="table-row" key={course.code}><div className="table-course"><span className={`course-status-dot ${course.status}`} /><div><strong>{course.name}</strong><small>{course.code}</small></div></div><span className="mono-value">{course.credits}</span><span className="prereq-value">{course.prereq ?? '—'}</span><span>{course.status === 'passed' ? <Badge tone="success" dot>مكتملة · {course.grade}</Badge> : course.status === 'current' ? <Badge tone="info" dot>هذا الفصل</Badge> : <Badge tone="neutral" dot>قادمة</Badge>}</span><button className="table-arrow" onClick={() => notify(`تفاصيل ${course.name} ستظهر في النسخة المتصلة بالخطة الرسمية`)}><ArrowLeft size={15} /></button></div>)}</div></section>
    <div className="disclaimer-banner"><AlertTriangle size={17} /><span><strong>حدود الإرشاد:</strong> هذه الخطة تساعدك على التفكير في الخيارات. لا تنفذ التسجيل ولا تؤكد أهلية التخرج دون اعتماد الجامعة.</span></div>
  </>
}

function LecturesPage({ playing, setPlaying, progress, setProgress, notify }: { playing: boolean; setPlaying: (value: boolean) => void; progress: number; setProgress: (value: number) => void; notify: (message: string) => void }) {
  return <>
    <div className="page-heading"><div><div className="eyebrow">ذكاء المحاضرات <span className="eyebrow-line" /></div><h1>لا تكتفي بملخص. ارجعي إلى اللحظة.</h1><p>المحاضرة التجريبية مربوطة بصوتها وشرائحها وتوقيتها، حتى تعرفي من أين جاءت الفكرة.</p></div><Badge tone="info" dot>مصدر المساق مفعّل</Badge></div>
    <div className="lecture-top-grid"><div className="lecture-upload panel"><div className="upload-icon"><UploadCloud size={22} /></div><h3>أضيفي محاضرة جديدة</h3><p>اسحبي فيديو قصيرًا أو ملف شرائح هنا. في العرض نستخدم ملفات مصرحًا بها فقط.</p><button className="button button-ghost" onClick={() => notify('تم فتح مساحة الرفع التجريبية — اخترنا ملف العرض تلقائيًا')}>اختاري ملفًا <ArrowLeft size={15} /></button><span className="upload-hint">MP4, PDF · أقل من ٥٠MB في النسخة المجانية</span></div><div className="lecture-selected panel"><div className="lecture-selected-head"><div className="file-type"><Video size={18} /></div><div><span className="label-overline">المحاضرة المحددة</span><h3>Data Engineering · ETL & ELT</h3><span>DE-310 · ٠٨:٣٤ دقيقة · معالجة تجريبية محفوظة</span></div><button className="icon-button"><ExternalLink size={16} /></button></div><div className="selected-meta"><Badge tone="success" dot>ملخص جاهز</Badge><span><Clock3 size={14} /> آخر معالجة منذ يومين</span><span><FileText size={14} /> ٧ نقاط رئيسية</span></div></div></div>
    <section className="lecture-workspace"><div className="video-card panel"><div className="video-stage"><div className="video-grid"><i /><i /><i /><i /></div><div className="video-overlay"><span className="video-kicker">DATA ENGINEERING / 04</span><strong>ETL مقابل ELT</strong><span>كيف تتغير لحظة التحويل؟</span></div><button className="video-play" onClick={() => { setPlaying(!playing); notify(playing ? 'تم إيقاف المعاينة' : 'تشغيل معاينة المحاضرة') }}>{playing ? <Pause size={22} fill="currentColor" /> : <Play size={22} fill="currentColor" />}</button><div className="video-duration">{playing ? '٠٣:٣٦' : '٠١:٥٢'} / ٠٨:٣٤</div></div><div className="video-controls"><button onClick={() => setPlaying(!playing)}>{playing ? <Pause size={16} /> : <Play size={16} />}</button><div className="scrubber" onClick={() => setProgress(progress === 42 ? 68 : 42)}><span style={{ width: `${progress}%` }} /><i style={{ right: `${100 - progress}%` }} /></div><span className="mono-value">{progress}%</span><button><SlidersHorizontal size={15} /></button></div></div><div className="summary-card panel"><SectionTitle eyebrow="ملخص مرتبط بالمصدر" title="ما الذي قيل؟" action={<Badge tone="warning">إرشادي</Badge>} /><p className="summary-lead">الفكرة المركزية: في <b>ETL</b> يحدث التحويل قبل التخزين في المستودع، بينما في <b>ELT</b> نحمّل البيانات أولًا ثم نترك التحويل لطبقة التخزين والتحليل.</p><div className="timeline-list"><div className="timeline-item active"><span className="timeline-time">٠١:٥٢</span><div><strong>الفكرة الأساسية</strong><p>الفرق ليس في الأحرف فقط، بل في مكان حدوث التحويل.</p></div><button>اذهب <ArrowLeft size={13} /></button></div><div className="timeline-item"><span className="timeline-time">٠٣:١٦</span><div><strong>متى نستخدم ELT؟</strong><p>عندما تكون طبقة التخزين مرنة وقابلة للتوسع.</p></div><button>اذهب <ArrowLeft size={13} /></button></div><div className="timeline-item"><span className="timeline-time">٠٦:٠٨</span><div><strong>تنبيه المصدر</strong><p>المثال يشرح المبدأ ولا يحدد إجابة امتحان بعينها.</p></div><button>اذهب <ArrowLeft size={13} /></button></div></div><div className="source-chip"><FileText size={14} /><span>صفحة ١٢ · شريحة «Modern warehouse patterns»</span><ExternalLink size={13} /></div></div></section>
    <div className="disclaimer-banner"><ShieldCheck size={17} /><span><strong>نقطة قوة هذا العرض:</strong> كل فكرة مرتبطة بتوقيت أو شريحة. ومع ذلك، قد يخطئ الملخص أو يفوّت سياقًا — ارجعي دائمًا للمادة الأصلية.</span></div>
  </>
}

function TutorPage({ answered, setAnswered, score, setScore, notify }: { answered: boolean; setAnswered: (value: boolean) => void; score: number | null; setScore: (value: number | null) => void; notify: (message: string) => void }) {
  const [question, setQuestion] = useState('ما الفرق بين ETL و ELT؟')
  const [asked, setAsked] = useState(true)
  const submitQuiz = (correct: boolean) => { setAnswered(true); setScore(correct ? 100 : 0); notify(correct ? 'إجابة صحيحة — أضفنا ETL إلى الموضوعات المستقرة' : 'الإجابة تحتاج مراجعة — سنقترح شرحًا إضافيًا') }
  return <>
    <div className="page-heading"><div><div className="eyebrow">المساعد التعليمي <span className="eyebrow-line" /></div><h1>اسألي بلغتك، واحتفظي بمصدر الإجابة.</h1><p>شرح عربي مع مصطلحات English، مبني على مادة DE-310 التجريبية لا على إجابة عامة من الإنترنت.</p></div><div className="subject-picker"><BookOpen size={15} /><span>DE-310 · هندسة البيانات</span><ChevronLeft size={14} /></div></div>
    <div className="tutor-layout"><section className="chat-panel panel"><div className="chat-header"><div className="ai-avatar"><Sparkles size={17} /></div><div><strong>مرشدي للمادة</strong><span>متصل بمصادر المساق · يستشهد عند الإجابة</span></div><Badge tone="success" dot>RAG</Badge></div><div className="chat-body"><div className="chat-date">اليوم · جلسة مراجعة قصيرة</div><div className="chat-bubble user-bubble">{question}</div>{asked && <div className="ai-response"><div className="response-avatar"><Sparkles size={14} /></div><div><div className="response-copy"><p><strong>ETL</strong> يعني أن البيانات تُستخرج <i>Extract</i> ثم تُحوّل <i>Transform</i> قبل تحميلها <i>Load</i> إلى المستودع.</p><p>أما <strong>ELT</strong> فيحمّل البيانات أولًا ثم ينفذ التحويل داخل منصة التخزين. الفارق العملي هو <mark>مكان وتوقيت التحويل</mark>، وليس أن أحدهما أفضل دائمًا.</p></div><div className="answer-source"><FileText size={13} /><span>المحاضرة ٠١:٥٢ · شريحة ١٢</span><Badge tone="info">ثقة إرشادية</Badge></div></div></div>}<div className="suggestion-chips"><button onClick={() => setQuestion('ما المقصود بـ Data Modeling؟')}>ما المقصود بـ Data Modeling؟</button><button onClick={() => setQuestion('متى أستخدم ELT؟')}>متى أستخدم ELT؟</button><button onClick={() => setQuestion('اختبريني في هذه الفكرة')}>اختبريني في هذه الفكرة</button></div></div><div className="chat-composer"><input value={question} onChange={(event) => setQuestion(event.target.value)} onKeyDown={(event) => { if (event.key === 'Enter') { setAsked(true); notify('تم تحديث السؤال مع الحفاظ على سياق المادة') } }} /><button onClick={() => { setAsked(true); notify('تم تحديث الإجابة من سياق DE-310 التجريبي') }}><ArrowUpLeft size={18} /></button></div></section><aside className="quiz-panel panel"><div className="quiz-head"><div className="quiz-number">٠١</div><div><span className="label-overline">اختبار سريع</span><h3>هل فهمتِ الفكرة؟</h3></div><CircleHelp size={18} /></div><p className="quiz-question">أين يحدث التحويل غالبًا في نمط <b>ELT</b>؟</p><div className="quiz-options"><button className={answered && score === 100 ? 'correct' : ''} onClick={() => submitQuiz(true)}><span>أ</span>بعد تحميل البيانات داخل المنصة</button><button className={answered && score === 0 ? 'wrong' : ''} onClick={() => submitQuiz(false)}><span>ب</span>قبل استخراج البيانات من المصدر</button><button onClick={() => submitQuiz(false)}><span>ج</span>لا يحدث أي تحويل</button></div>{answered && <div className={`quiz-result ${score === 100 ? 'good' : 'needs-work'}`}><div>{score === 100 ? <CheckCircle2 size={18} /> : <AlertTriangle size={18} />}</div><div><strong>{score === 100 ? 'إجابة صحيحة' : 'نراجعها سويًا'}</strong><span>{score === 100 ? 'أصبح موضوع ELT ضمن نقاطك المستقرة.' : 'سنضيف مراجعة قصيرة إلى خريطة الفجوات.'}</span></div></div>}<button className="full-button" onClick={() => { setAnswered(false); setScore(null); notify('اختبار جديد جاهز') }}>سؤال آخر <ArrowLeft size={15} /></button></aside></div>
  </>
}

function AdaptivePage({ notify, score }: { notify: (message: string) => void; score: number | null }) {
  const quizSummary = score === 100 ? '٣ / ٣' : score === 0 ? '٠ / ٣' : '١ / ٣'
  return <>
    <div className="page-heading"><div><div className="eyebrow">التعلم التكيفي <span className="eyebrow-line" /></div><h1>وقت مذاكرتك يذهب إلى المكان الأذكى.</h1><p>نحوّل نتيجة الاختبار إلى قرار مراجعة صغير، لا إلى حكم نهائي على مستواك.</p></div><Badge tone="warning" dot>٢ موضوعات تحتاج دعمًا</Badge></div>
    <div className="adaptive-hero panel"><div className="adaptive-copy"><div className="pill-label"><BrainCircuit size={15} />تحليل آخر اختبار</div><h2>فجوتك ليست في SQL.<br /><em>إنها في طبقة التحويل.</em></h2><p>نتيجة ١ من ٣ في محور ETL/ELT أشارت إلى حاجة لمثال بصري وتطبيق قصير قبل الانتقال إلى Data Modeling.</p><button className="button button-primary" onClick={() => notify('تمت إضافة جلسة مراجعة ETL إلى خطتك التجريبية')}>أضف جلسة مراجعة <ArrowLeft size={15} /></button></div><div className="adaptive-map"><div className="map-line line-one" /><div className="map-line line-two" /><div className="skill-node node-root"><span>DE-310</span><b>هندسة البيانات</b></div><div className="skill-node node-good"><Check size={15} /><b>SQL</b><span>مستقر</span></div><div className="skill-node node-weak"><AlertTriangle size={15} /><b>ETL / ELT</b><span>يحتاج دعم</span></div><div className="skill-node node-next"><Target size={15} /><b>Data Modeling</b><span>التالي</span></div></div></div>
    <div className="adaptive-grid"><section className="panel"><SectionTitle eyebrow="خطة مراجعة موجهة" title="جلسة ٢٥ دقيقة" action={<Badge tone="info">مقترحة</Badge>} /><div className="study-steps"><div><span>٠١</span><div><strong>شاهدي الدقيقة ٠١:٥٢</strong><small>الفرق بين مكان التحويل وتوقيته</small></div><Badge tone="success">٥ د</Badge></div><div><span>٠٢</span><div><strong>قارني المثالين</strong><small>اسحبي ETL وELT إلى مكانهما الصحيح</small></div><Badge tone="neutral">١٠ د</Badge></div><div><span>٠٣</span><div><strong>أعيدي الاختبار القصير</strong><small>نحتاج إجابتين صحيحتين قبل الانتقال</small></div><Badge tone="neutral">١٠ د</Badge></div></div></section><section className="panel evidence-panel"><SectionTitle eyebrow="لماذا هذا الاقتراح؟" title="الأدلة التي اعتمدنا عليها" /><div className="evidence-row"><BarChart3 size={16} /><span>نتيجة اختبار ETL / ELT</span><b>{quizSummary}</b></div><div className="evidence-row"><Video size={16} /><span>محاضرة مرتبطة بالمحور</span><b>٠١:٥٢</b></div><div className="evidence-row"><ShieldCheck size={16} /><span>نوع القرار</span><b>إرشادي</b></div><div className="evidence-foot"><Lightbulb size={14} /> لا نخلط بين نتيجة واحدة وقياس نهائي للكفاءة.</div></section></div>
  </>
}

function CareerPage({ selectedPath, setSelectedPath, selectedCareer, notify }: { selectedPath: string; setSelectedPath: (value: string) => void; selectedCareer: typeof paths[number]; notify: (message: string) => void }) {
  return <>
    <div className="page-heading"><div><div className="eyebrow">المرشد المهني <span className="eyebrow-line" /></div><h1>لا تختاري لقبًا. ابنِي دليلًا عليه.</h1><p>قارني المسارات عبر المهارات والمشاريع، ثم اختاري الخطوة التي يمكن اختبارها الآن.</p></div><div className="heading-actions"><Badge tone="info" dot>بيانات مهنية مؤرخة</Badge><button className="button button-primary" onClick={() => notify('تم حفظ Data Engineer كمسارك التجريبي')}>احفظ اختياري <Check size={16} /></button></div></div>
    <div className="career-layout"><section className="path-list panel"><SectionTitle eyebrow="أربع وجهات ممكنة" title="أي مسار يشبه ما تبنينه؟" description="النسبة مؤشر توافق أولي وليست توقعًا للتوظيف." />{paths.map((path) => <button key={path.id} className={`path-card ${selectedPath === path.id ? 'selected' : ''}`} onClick={() => setSelectedPath(path.id)}><div className={`path-symbol ${path.accent}`}><Route size={18} /></div><div className="path-copy"><div><strong>{path.ar}</strong><span>{path.id}</span></div><p>{path.desc}</p><div className="skill-pills">{path.skills.slice(0, 3).map((skill) => <span key={skill}>{skill}</span>)}</div></div><div className="path-match"><ProgressRing value={path.match} size={58} /><small>توافق</small></div><ChevronLeft size={17} className="path-chevron" /></button>)}</section><section className="career-detail"><div className="career-detail-head panel"><div className={`big-path-symbol ${selectedCareer.accent}`}><BriefcaseBusiness size={22} /></div><div><span className="label-overline">المسار المحدد</span><h2>{selectedCareer.ar}</h2><p>{selectedCareer.desc}</p></div><div className="detail-match"><strong>{selectedCareer.match}%</strong><span>توافق أولي</span></div></div><div className="panel skill-gap-card"><SectionTitle eyebrow="الفجوة الحالية" title="ما لديك مقابل ما يحتاجه المسار" /><div className="skill-comparison"><div className="comparison-head"><span>المهارة</span><span>حالتك الآن</span><span>الخطوة التالية</span></div><div className="comparison-row"><strong>SQL</strong><span className="skill-level good"><i style={{ width: '82%' }} />جيد</span><span className="next-skill">مشروع تحليلي صغير</span></div><div className="comparison-row"><strong>ETL / ELT</strong><span className="skill-level weak"><i style={{ width: '42%' }} />تحتاج دعم</span><span className="next-skill">مراجعة + تطبيق pipeline</span></div><div className="comparison-row"><strong>Data Modeling</strong><span className="skill-level weak"><i style={{ width: '36%' }} />بداية</span><span className="next-skill">نموذج star schema</span></div><div className="comparison-row"><strong>Cloud Basics</strong><span className="skill-level pending"><i style={{ width: '18%' }} />لم تبدأ</span><span className="next-skill">مقدمة تخزين سحابي</span></div></div></div><div className="panel roadmap-card"><SectionTitle eyebrow="Roadmap أولية" title="ثلاث محطات قابلة للبناء" action={<span className="roadmap-duration">٦–٨ أسابيع</span>} /><div className="roadmap"><div className="road-step done"><div className="road-index"><Check size={15} /></div><div><span>المحطة ١ · الآن</span><strong>ثبّتي ETL وData Modeling</strong><small>محاضرة + اختبار + مشروع pipeline مصغر</small></div></div><div className="road-connector" /><div className="road-step current"><div className="road-index">٢</div><div><span>المحطة ٢ · بعد ذلك</span><strong>ابني خط بيانات قابلًا للتكرار</strong><small>Python · SQL · اختبارات جودة البيانات</small></div></div><div className="road-connector" /><div className="road-step"><div className="road-index">٣</div><div><span>المحطة ٣ · لاحقًا</span><strong>انقلي المشروع إلى بيئة سحابية</strong><small>اختيار أداة وتوثيق قرارك، لا حفظ أسماء فقط</small></div></div></div></div></section></div>
    <div className="disclaimer-banner"><AlertTriangle size={17} /><span><strong>تنبيه مهم:</strong> المسار المهني هنا خارطة تعلم قابلة للتعديل. لا يعرض نسب توظيف ولا يضمن وظيفة.</span></div>
  </>
}

function DemoPage({ step, advance, navigate, selectStep }: { step: number; advance: () => void; navigate: (page: Page) => void; selectStep: (index: number) => void }) {
  const current = demoSteps[step]
  return <>
    <div className="demo-header"><div><div className="eyebrow"><span className="demo-pulse" />جلسة لجنة التخرج · Demo Mode</div><h1>من سؤال صغير إلى قرار <em>يمكن شرحه.</em></h1><p>سيناريو مدته ثلاث دقائق يوضح كيف يربط مرشدي الخطة، الفهم، القياس، والمسار في تجربة واحدة.</p></div><button className="button button-ghost" onClick={() => navigate('dashboard')}><X size={16} />إنهاء العرض</button></div>
    <div className="demo-progress"><div className="demo-progress-line"><span style={{ width: `${(step / (demoSteps.length - 1)) * 100}%` }} /></div>{demoSteps.map((item, index) => <button key={item.number} className={`demo-step ${index === step ? 'active' : ''} ${index < step ? 'complete' : ''}`} onClick={() => { if (index <= step) selectStep(index) }}><span>{index < step ? <Check size={14} /> : item.number}</span><strong>{item.title}</strong><small>{item.caption}</small></button>)}</div>
    <div className="demo-stage panel"><div className="demo-stage-mark"><span>الخطوة الحالية</span><strong>{current.number}</strong></div><div className="demo-stage-copy"><span className="label-overline">ما نثبته للجنة الآن</span><h2>{current.title}</h2><p>{step === 0 ? 'نبدأ من خطة معروفة: ١٢ ساعة مكتسبة، مادتان حاليتان، ومادتان قادمتان. لا ذكاء اصطناعي هنا — فقط قواعد يمكن اختبارها.' : step === 1 ? 'نغيّر قرارًا واحدًا فقط. محرك القواعد يشرح أن تأجيل هندسة البيانات يدفع MLOps فصلًا إلى الأمام، دون تنفيذ تسجيل فعلي.' : step === 2 ? 'نفتح المحاضرة ونعود إلى الدقيقة ٠١:٥٢. الملخص لا يكتفي بالصياغة؛ يترك أثرًا يمكن مراجعته في المصدر.' : step === 3 ? 'يسأل الطالب عن ETL مقابل ELT. الإجابة عربية، المصطلحات واضحة، والمصدر ظاهر. بعدها يجيب عن اختبار موضوعي.' : 'من إجابة واحدة لا نصنع حكمًا نهائيًا. نعرض الفجوة، ثم نبني Roadmap أولية لمسار Data Engineer.'}</p><div className="demo-proof"><div><CheckCircle2 size={16} /><span>{step === 4 ? 'فجوة مهارية + Roadmap قابلة للتعديل' : 'حالة تفاعلية مرتبطة بالخطوة التالية'}</span></div><div><ShieldCheck size={16} /><span>{step < 2 ? 'منطق حتمي' : 'مخرج توليدي مع مصدر وحدود'}</span></div></div><button className="button button-primary demo-next" onClick={advance}>{step === demoSteps.length - 1 ? 'أعد السيناريو من البداية' : 'الخطوة التالية'} <ArrowLeft size={16} /></button></div><div className="demo-stage-visual"><div className="visual-orbit orbit-one" /><div className="visual-orbit orbit-two" /><div className="visual-core"><LogoMark /><span>{step === 0 ? 'خطة' : step === 1 ? 'أثر' : step === 2 ? 'مصدر' : step === 3 ? 'فهم' : 'مسار'}</span></div><div className="visual-tag tag-top"><span />{step < 2 ? 'Rules engine' : 'Evidence linked'}</div><div className="visual-tag tag-bottom"><span />{step === 4 ? 'Data Engineer' : 'Student context'}</div></div></div>
    <div className="demo-footer-note"><ShieldCheck size={15} /><span>هذه جلسة عرض ببيانات تجريبية. النظام لا يسجل المادة رسميًا، ولا يؤكد أهلية التخرج، ولا يضمن نتيجة مهنية.</span></div>
  </>
}

export default App

type RootContainer = HTMLElement & {
  __murshidiRoot?: Root
}

type MurshidiHmrData = {
  root?: Root
}

const rootContainer = document.getElementById('root') as RootContainer
const hmrData = import.meta.hot?.data as MurshidiHmrData | undefined
const appRoot = hmrData?.root ?? rootContainer.__murshidiRoot ?? createRoot(rootContainer)
rootContainer.__murshidiRoot = appRoot
if (hmrData) hmrData.root = appRoot
appRoot.render(<App />)
