import docx, glob, copy, re, sys
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from docx.enum.text import WD_ALIGN_PARAGRAPH

SRC = 'C:/GP-Lab/intro/draft_v3.docx'
OUT = sys.argv[1]
D = docx.Document(SRC)
P = list(D.paragraphs)
body = D.element.body

# ---------- references (numbered by first citation) ----------
REFS = {
 'crisp':  'P. Chapman et al., “CRISP-DM 1.0: Step-by-step data mining guide,” SPSS Inc., 2000.',
 'v1':     'Elgouhary AI, “Unsupervised learning,” lecture video, YouTube. [Online]. Available: https://youtu.be/mvWZdHi7raw (accessed Dec. 27, 2026).',
 'v2':     'I. Almosallam, “Decision trees,” lecture video, YouTube. [Online]. Available: https://www.youtube.com/watch?v=9SFtiNMXf9A (accessed Dec. 27, 2026).',
 'v3':     'A. Yousry, “Decision tree #31,” lecture video, YouTube. [Online]. Available: https://www.youtube.com/watch?v=T7SU-9o7HCE (accessed Dec. 27, 2026).',
 'whisper':'A. Radford, J. W. Kim, T. Xu, G. Brockman, C. McLeavey, and I. Sutskever, “Robust speech recognition via large-scale weak supervision,” in Proc. 40th Int. Conf. Mach. Learn. (ICML), 2023, pp. 28492–28518.',
 'ragas':  'S. Es, J. James, L. Espinosa-Anke, and S. Schockaert, “Ragas: Automated evaluation of retrieval augmented generation,” in Proc. EACL (Demonstrations), 2024, pp. 150–158.',
 'wd':     'L. Pevzner and M. A. Hearst, “A critique and improvement of an evaluation metric for text segmentation,” Comput. Linguist., vol. 28, no. 1, pp. 19–36, 2002.',
 'pk':     'D. Beeferman, A. Berger, and J. Lafferty, “Statistical models for text segmentation,” Mach. Learn., vol. 34, no. 1–3, pp. 177–210, 1999.',
 'hypo':   'C. Chen, Y. Hu, C.-H. H. Yang, S. M. Siniscalchi, P.-Y. Chen, and E. S. Chng, “HyPoradise: An open baseline for generative speech recognition with large language models,” in Proc. NeurIPS (Datasets and Benchmarks Track), 2023, arXiv:2309.15701.',
 'csgec':  'C. Chen, Y. Hu, C.-H. H. Yang, H. Liu, S. M. Siniscalchi, and E. S. Chng, “Generative error correction for code-switching speech recognition using large language models,” arXiv:2310.13013, 2023.',
 'sspeech':'H. Wang, F. Yu, X. Shi, Y. Wang, S. Zhang, and M. Li, “SlideSpeech: A large-scale slide-enriched audio-visual corpus,” in Proc. IEEE ICASSP, 2024, arXiv:2309.05396.',
 'mala': 'G. Yang, Z. Ma, F. Yu, Z. Gao, S. Zhang, and X. Chen, “MaLa-ASR: Multimedia-assisted LLM-based ASR,” in Proc. Interspeech, 2024, arXiv:2406.05839.',
 'slides': 'S. Sinhamahapatra and J. Niehues, “Do slides help? Multi-modal context for automatic transcription of conference talks,” in Proc. Conf. Empir. Methods Nat. Lang. Process. (EMNLP), 2025, pp. 16100–16110.',
 'solb':   'A. Solbiati, K. Heffernan, G. Damaskinos, S. Poddar, S. Modi, and J. Calì, “Unsupervised topic segmentation of meetings with BERT embeddings,” arXiv:2106.12978, 2021.',
 'tt':     'M. A. Hearst, “TextTiling: Segmenting text into multi-paragraph subtopic passages,” Comput. Linguist., vol. 23, no. 1, pp. 33–64, 1997.',
 'c99':    'F. Y. Y. Choi, “Advances in domain independent linear text segmentation,” in Proc. 1st Meeting North Amer. Chapter Assoc. Comput. Linguist. (NAACL), 2000.',
 'bge': 'J. Chen, S. Xiao, P. Zhang, K. Luo, D. Lian, and Z. Liu, “M3-Embedding: Multi-linguality, multi-functionality, multi-granularity text embeddings through self-knowledge distillation,” in Findings Assoc. Comput. Linguist.: ACL 2024, pp. 2318–2335.',
 'me5':    'L. Wang, N. Yang, X. Huang, L. Yang, R. Majumder, and F. Wei, “Multilingual E5 text embeddings: A technical report,” arXiv:2402.05672, 2024.',
 'labse':  'F. Feng, Y. Yang, D. Cer, N. Arivazhagan, and W. Wang, “Language-agnostic BERT sentence embedding,” in Proc. 60th Annu. Meeting Assoc. Comput. Linguist. (ACL), 2022, pp. 878–891.',
 'etx': 'J. Etxaniz, G. Azkune, A. Soroa, O. Lopez de Lacalle, and M. Artetxe, “Do multilingual language models think better in English?,” in Proc. Conf. North Amer. Chapter Assoc. Comput. Linguist. (NAACL), Short Papers, 2024, pp. 550–564.',
 'rag':    'P. Lewis et al., “Retrieval-augmented generation for knowledge-intensive NLP tasks,” in Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), vol. 33, 2020, pp. 9459–9474.',
 'bm25':   'S. Robertson and H. Zaragoza, “The probabilistic relevance framework: BM25 and beyond,” Found. Trends Inf. Retr., vol. 3, no. 4, pp. 333–389, 2009.',
 'kappaw': 'J. Cohen, “Weighted kappa: Nominal scale agreement provision for scaled disagreement or partial credit,” Psychol. Bull., vol. 70, no. 4, pp. 213–220, 1968.',
 'kripp': 'K. Krippendorff, Content Analysis: An Introduction to Its Methodology, 4th ed. Thousand Oaks, CA, USA: SAGE, 2018.',
 'holm': 'S. Holm, “A simple sequentially rejective multiple test procedure,” Scand. J. Stat., vol. 6, no. 2, pp. 65–70, 1979.',
 'mcnemar': 'Q. McNemar, “Note on the sampling error of the difference between correlated proportions or percentages,” Psychometrika, vol. 12, no. 2, pp. 153–157, 1947.',
 'nllb': 'NLLB Team, “Scaling neural machine translation to 200 languages,” Nature, vol. 630, pp. 841–846, 2024.',
 'cp':     'C. J. Clopper and E. S. Pearson, “The use of confidence or fiducial limits illustrated in the case of the binomial,” Biometrika, vol. 26, no. 4, pp. 404–413, 1934.',
 'wcag':   'World Wide Web Consortium (W3C), “Web Content Accessibility Guidelines (WCAG) 2.2,” W3C Recommendation, Oct. 5, 2023. [Online]. Available: https://www.w3.org/TR/WCAG22/ (accessed Nov. 4, 2026).',
 'esco':   'European Commission, “ESCO: European skills, competences, qualifications and occupations,” dataset, CC BY 4.0. [Online]. Available: https://esco.ec.europa.eu',
 'onet':   'National Center for O*NET Development, “O*NET database,” dataset, CC BY 4.0. [Online]. Available: https://www.onetcenter.org',
}
ORDER = ['whisper','rag','esco','onet','wcag','v1','v2','v3','hypo','csgec','sspeech','mala','slides','wd','ragas','etx','crisp','bge','me5','labse']  # Chapter 1 citation order (fixed)
def cite(m):
    keys = m.group(1).split(',')
    nums = []
    for k in keys:
        k = k.strip()
        if k not in ORDER: ORDER.append(k)
        nums.append(ORDER.index(k)+1)
    return '[' + ', '.join(str(n) for n in sorted(nums)) + ']'
TAB={'feas':4,'src':5,'ret':6,'fw':7,'phase':8,'sprint':9,'dict':10,'pilot':11,'split':12,'metrics':13,'fail':14,'systems':15,'risks':16}
FIG={'phases':2,'split':3,'arch':4,'pipe':5,'gate':6}
SEC={'avail':'3.2','pilot':'3.3.3','prep':'3.3.4','valid':'3.3.5','model':'3.3.6','arch':'3.3.7','pipe':'3.3.8','gate':'3.3.9','systems':'3.3.10','seg':'3.3.11','bstar':'3.3.12','plan':'3.3.13','tools':'3.3.14','eda':'3.3.2'}
def C(t):
    t = re.sub(r'\{T:(\w+)\}', lambda m: 'Table %d' % TAB[m.group(1)], t)
    t = re.sub(r'\{F:(\w+)\}', lambda m: 'Figure %d' % FIG[m.group(1)], t)
    t = re.sub(r'\{S:(\w+)\}', lambda m: 'Section ' + SEC[m.group(1)], t)
    return re.sub(r'\{([a-z0-9, ]+)\}', cite, t)

# ---------- low-level helpers ----------
IDS = {'Heading 2':'Heading2','Heading 3':'Heading3','Caption':'Caption','Figure Placeholder':'FigurePlaceholder','Table Text':'TableText','Reference':'Reference','List Paragraph':'ListParagraph'}
def setsty(p, name):
    pPr = p._p.get_or_add_pPr()
    for e in pPr.findall(qn('w:pStyle')): pPr.remove(e)
    e = OxmlElement('w:pStyle'); e.set(qn('w:val'), IDS[name]); pPr.insert(0, e)
def sty(p):
    e = p._p.find(qn('w:pPr'))
    if e is None: return '-'
    x = e.find(qn('w:pStyle'))
    return x.get(qn('w:val')) if x is not None else '-'
def new_p(style=None, text='', bold=None, italic=None, align=None, keep_next=False):
    p = D.add_paragraph()
    if style: setsty(p, style)
    if text:
        r = p.add_run(C(text))
        if bold is not None: r.bold = bold
        if italic is not None: r.italic = italic
    if align is not None: p.alignment = align
    if keep_next: p.paragraph_format.keep_with_next = True
    return p

def add_runs(p, text):
    # **bold** segments
    for i, seg in enumerate(re.split(r'\*\*', C(text))):
        if not seg: continue
        r = p.add_run(seg)
        if i % 2: r.bold = True

class Cursor:
    def __init__(self, el): self.el = el
    def put(self, p):
        el = p._p if hasattr(p, '_p') else p
        self.el.addnext(el); self.el = el
        return p
    def para(self, text, style=None, **kw):
        p = new_p(style); add_runs(p, text); return self.put(p)
    def bullets(self, items):
        for t in items:
            p = new_p('List Paragraph'); p.paragraph_format.left_indent = Inches(0.3); p.paragraph_format.first_line_indent = Inches(-0.2)
            p.paragraph_format.space_after = Pt(3); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_runs(p, '•  ' + t)
            for r in p.runs: r.font.name = 'Times New Roman'; r.font.size = Pt(14)
            self.put(p)
    def h3(self, text): return self.put(new_p('Heading 3', text, keep_next=True))
    def h2(self, text): return self.put(new_p('Heading 2', text, keep_next=True))
    def caption(self, kind, n, text, above):
        p = new_p('Caption'); p.paragraph_format.keep_with_next = above
        p.add_run(kind + ' ')
        fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), f' SEQ {kind} \\* ARABIC ')
        r = OxmlElement('w:r'); t = OxmlElement('w:t'); t.text = str(n); r.append(t); fld.append(r); p._p.append(fld)
        p.add_run(': ' + C(text))
        return self.put(p)
    def figure(self, path, n, text, width=6.1):
        n = FIG[n] if isinstance(n, str) else n
        p = new_p('Figure Placeholder'); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(path, width=Inches(width))
        for r in p.runs: r.font.color.rgb = RGBColor(0,0,0)
        self.put(p); self.caption('Figure', n, text, False)
    def table(self, n, text, rows, widths, fs=10, mono=()):
        n = TAB[n] if isinstance(n, str) else n
        self.caption('Table', n, text, True)
        t = D.add_table(rows=len(rows), cols=len(rows[0]))
        tblPr = t._tbl.tblPr
        for e in list(tblPr): 
            if e.tag in (qn('w:tblStyle'), qn('w:tblW'), qn('w:tblBorders'), qn('w:jc')): tblPr.remove(e)
        tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:type="dxa" w:w="{sum(widths)}"/>'))
        tblPr.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
        tblPr.append(parse_xml(f'<w:tblBorders {nsdecls("w")}>' + ''.join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="000000"/>' for s in ('top','left','bottom','right','insideH','insideV')) + '</w:tblBorders>'))
        tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
        grid = t._tbl.tblGrid
        for gc, w in zip(grid.findall(qn('w:gridCol')), widths): gc.set(qn('w:w'), str(w))
        for ri, row in enumerate(rows):
            for ci, txt in enumerate(row):
                cell = t.cell(ri, ci); cell.width = Inches(widths[ci]/1440)
                tcPr = cell._tc.get_or_add_tcPr()
                for e in tcPr.findall(qn('w:shd')): tcPr.remove(e)
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{"D9D9D9" if ri==0 else "FFFFFF"}"/>'))
                cp = cell.paragraphs[0]; setsty(cp, 'Table Text'); cp.alignment = WD_ALIGN_PARAGRAPH.LEFT
                add_runs(cp, txt)
                for r in cp.runs:
                    r.font.size = Pt(fs); r.font.name = 'Times New Roman'; r.font.color.rgb = RGBColor(0,0,0)
                    if ri == 0: r.bold = True
                    if ci in mono and ri > 0: r.font.name = 'Courier New'; r.font.size = Pt(8.5)
        if len(rows) <= 9:
            for row in t.rows[:-1]:
                for cell in row.cells:
                    for cp2 in cell.paragraphs: cp2.paragraph_format.keep_with_next = True
        # header repeat
        trPr = t.rows[0]._tr.get_or_add_trPr(); trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
        for row in t.rows:
            row._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        self.el.addnext(t._tbl); self.el = t._tbl
        gap = new_p(); gap.paragraph_format.space_after = Pt(4); self.put(gap)

def delete(p):
    p._p.getparent().remove(p._p)

def settext(p, text):
    for r in p.runs[1:]: r._r.getparent().remove(r._r)
    if p.runs: p.runs[0].text = text
    else: p.add_run(text)


# ---------- locate Chapter 3 in the merged draft and clear its old body ----------
def ptext(el): return ''.join(t.text or '' for t in el.iter(qn('w:t'))).strip()
kids = list(body)
h1 = next(k for k in kids if k.tag == qn('w:p') and ptext(k) == 'DATA AND METHODOLOGY')
rf = next(k for k in kids if k.tag == qn('w:p') and ptext(k) == 'REFERENCES')
i1, i2 = kids.index(h1), kids.index(rf)
for k in kids[i1 + 1:i2]: body.remove(k)
# old reference list and merge note
for k in list(body)[list(body).index(rf) + 1:]:
    if k.tag == qn('w:p'): body.remove(k)
for p_ in D.paragraphs:
    if p_.text.startswith('[Chapter 2 text'):
        settext(p_, '[Chapter 2 text: Related Works. The comparison table below is the template’s sample and is replaced by the review.]'); break
c = Cursor(h1)
def start(title, lvl):
    global c
    p = new_p('Heading %d' % lvl, title, keep_next=True); c.put(p); c = Cursor(p._p); return c
abbr = [('AAU','Amman Arab University'),('API','Application programming interface'),('ASCII','American standard code for information interchange'),('ASR','Automatic speech recognition'),('BM25','Best Matching 25 ranking function'),
 ('CER','Character error rate'),('CPU','Central processing unit'),('CRISP-DM','Cross-industry standard process for data mining'),('CSV','Comma-separated values'),('CUDA','Compute unified device architecture'),
 ('EDA','Exploratory data analysis'),('ESCO','European skills, competences, qualifications and occupations'),('FP16','16-bit floating point'),('FR / NFR','Functional / non-functional requirement'),
 ('GPU','Graphics processing unit'),('JSON','JavaScript object notation'),('KDD','Knowledge discovery in databases'),('LLM','Large language model'),('ML','Machine learning'),('MLOps','Machine learning operations'),
 ('MRR','Mean reciprocal rank'),('MSA','Modern Standard Arabic'),('NFC','Unicode normalization form C'),('NLLB','No Language Left Behind (translation model)'),('OCR','Optical character recognition'),
 ('O*NET','Occupational information network'),('PDF','Portable document format'),('pHash','Perceptual hash'),('PPTX','PowerPoint open XML presentation'),('QA','Question answering'),('RAG','Retrieval-augmented generation'),
 ('RAM','Random-access memory'),('REST','Representational state transfer'),('RQ','Research question'),('RTL','Right-to-left'),('SEMMA','Sample, explore, modify, model, assess'),('SHA-256','Secure hash algorithm, 256-bit'),
 ('SQL','Structured query language'),('TBM','To be measured'),('UI','User interface'),('VRAM','Video random-access memory'),('WER','Word error rate'),('WSL','Windows Subsystem for Linux'),('YAML','YAML Ain’t Markup Language')]

# ---------- CHAPTER 3 ----------

# ===== 3.1 Overview =====
start('Overview', 2)
c.para('This chapter specifies the data, the methodological framework and the evaluation design of Murshidi AI, a bilingual (Arabic and English) web platform that combines a deterministic academic planner, a lecture-understanding pipeline and a career-pathway module. The platform is a hybrid system: the planner and the interface are conventional software, while the lecture pipeline is a data-driven AI workflow. The data and AI work follows CRISP-DM {crisp}, nested in two-week software sprints that deliver the rest of the system.')
c.para('The methodological focus is the lecture pipeline, which turns a recorded lecture and its slides into timestamped, slide-aligned, citable text. Its research component is an **evidence-gated, sentence-level correction** of Arabic–English code-switched speech-recognition output: a correction is applied only when independent evidence, namely the slide shown at that moment, supports it. Three research questions organize the evaluation.')
c.bullets([
 '**RQ1.** Does evidence-gated, slide-grounded, sentence-level correction of Arabic–English code-switched lecture transcripts improve technical-term accuracy and downstream question-answering correctness over raw recognition output, without introducing harmful edits? (H1, H2)',
 '**RQ2.** Are answers generated over the corrected and topic-segmented transcript faithful to the sentences they cite, with unsupported claims withheld? (H3)',
 '**RQ3.** Does translating Arabic lecture sentences into English before embedding or answering outperform native multilingual embeddings for small local models within the local latency limit? (H4)',
])
c.para('The remaining components, namely the rule-based planner and the skill-gap module, are engineering contributions. They are specified in {S:plan} and evaluated by test cases and by agreement with hand-built reference sets. Quantities that the experiments will produce are marked [TBM] (to be measured). The only values measured so far are the runtime and memory figures of the tool check in {S:pilot}.')

# ===== 3.2 Data Availability =====
start('Data Availability', 2)
c.para('Feasibility was assessed on five dimensions before the design was fixed ({T:feas}). Permission to use lecture recordings and the 6 GB memory of the development GPU are the binding constraints, and the design addresses both: recordings are used only under written consent, and every GPU stage runs sequentially within a measured memory budget ({S:pipe}). {T:src} lists the data sources.')
c.table('feas', 'Feasibility assessment', [
 ['Dimension','Rating','Evidence and design response'],
 ['Data and permissions','Amber','Lecture rights belong to the lecturers and the university; a student account provides access only. Written consent from each lecturer is required before a university recording is used. Study plans are official AAU documents. ESCO and O*NET are released under CC BY 4.0; the version and download date are recorded.'],
 ['Computing','Green (pilot), amber (full)','Laptop with an Intel Core i5-13420H, 15.6 GB RAM and an NVIDIA RTX 4050 (6 GB). Whisper small and medium run on it ({S:pilot}). Peak memory of the full stack is measured in Sprint 2 [TBM].'],
 ['Technical skills','Amber','CUDA library compatibility on Windows is the main risk; WSL2 and CPU decoding are the fallbacks.'],
 ['Deployment','Green','One laptop with docker compose; a demo mode with synthetic data.'],
 ['Cost','Green','Local open models only. No external API receives university or student data.'],
], [1700, 1500, 6160])
c.table('src', 'Data sources', [
 ['Source','Type','Volume','Access'],
 ['Recorded lectures and slides','Video or audio; PPTX or PDF','Tool check: first 10 minutes of three public videos. Study: 8 AAU lectures from 4 lecturers, including at least one in Jordanian dialect','Public videos for the tool check. AAU lectures through the portal under written lecturer consent'],
 ['AAU study plan and course descriptions','PDF or web','One program, about 40–60 courses','Official documents, transcribed to tables'],
 ['ESCO and O*NET','CSV or database','Counts recorded at download','Open licenses (CC BY 4.0)'],
 ['Course slides and PDFs','PDF or PPTX','2–3 courses','University material; used only to build glossaries, never redistributed'],
], [2000, 1500, 3100, 2760])
c.para('**Ethics and permissions.** Lecture recordings and slides are the intellectual property of the lecturers and Amman Arab University. A student account gives access, not rights. Data collection from a university lecture begins only after written consent from its lecturer is on file, and the study follows the college’s research-ethics procedure and the Jordanian Personal Data Protection Law (No. 24 of 2023). Recordings remain on the local machine. Published artifacts contain only coded lecturer identifiers (P1–P4), short transcript excerpts and metrics, and omit recording dates and course codes, because a lecturer in a small department could otherwise be re-identified. Retention and withdrawal follow {T:ret}.')
c.para('**Student voices.** The pipeline does not run speaker diarization. Student speech is excluded by manual review: before any transcript excerpt is kept beyond the local working copy, sentences in which a student speaks are deleted, and the gold-transcript clips are reviewed in full.')
c.para('**Legal basis and trials.** Processing follows Jordan’s Personal Data Protection Law No. 24 of 2023: data are collected for a stated research purpose, minimized, kept locally and deleted on the schedule in {T:ret}. The user trial in Graduation Project 2 enrolls adult student volunteers who give written informed consent, use synthetic accounts and may withdraw at any time; no audio or personal data are collected. The team-recorded lecture that serves as a fallback is a synthetic case with consenting speakers and is reported separately from real lectures.')
c.para('**Privacy of the voice assistant.** The voice assistant uses the browser’s Web Speech API, which may send audio to the browser vendor’s servers. It is therefore a demo-only feature: it is disabled whenever university or student data are loaded, and no experiment in this study uses it. External language-model APIs are likewise excluded from all runs on university data.')
c.table('ret', 'Retention and withdrawal rules', [
 ['Item','Rule'],
 ['Raw recordings, audio and extracted frames','Stored locally; deleted within 30 days after the Graduation Project 2 defense'],
 ['Transcripts','Student speech removed before storage; coded identifiers only'],
 ['Reported artifacts','Short coded excerpts and metrics; no dates, course codes or audio'],
 ['Consent withdrawal','Lecturer data deleted within 7 days and excluded from later runs'],
 ['Application user data','Synthetic accounts only during the study; real-user deployment requires opt-in consent'],
], [3400, 5960])
c.para('**Tool-check material.** The toolchain was validated on the first ten minutes of three public Arabic lecture videos {v1,v2,v3}: two in Egyptian Arabic and one in Saudi Arabic, all with English technical terms and visible slides. They serve only to test tools and inspect the data; they are stored locally, are not redistributed and are deleted after the experiments. Downloading outside the platform’s own player is not covered by its terms of service, so no derived text is published and the clips are not used beyond the Graduation Project 1 tool check. Their dialects differ from the Jordanian and Levantine speech of the target lectures, so they carry no accuracy claim. The study’s test set includes at least one Jordanian-dialect lecture for this reason.')

# ===== 3.3 Methodology Process =====
start('Methodology Process (CRISP-DM Adapted)', 2)
c.para('CRISP-DM is the primary workflow because its phases correspond to the objectives and evaluation of this project and its loop-backs match the expected iteration: when term-level error or harmful edits remain high, the correction stage is revised. It does not cover requirements, interface or deployment, so two-week sprints deliver the planner, the API, the GPU worker and the interface in parallel ({T:sprint}).')
c.table('fw', 'Candidate frameworks and the reason each is not primary', [
 ['Alternative','Reason'],
 ['CRISP-DM alone','Does not cover requirements, interface or deployment'],
 ['ML lifecycle / MLOps','Too heavy for a one-laptop system; only data versioning, fixed seeds and an experiment log are adopted'],
 ['Waterfall','Cannot absorb recognition or LLM results that change the design'],
 ['KDD / SEMMA','No business-understanding phase'],
], [2300, 7060])
c.figure('C:/GP-Lab/doc/fig1.png', 'phases', 'Phases of the adopted methodology', width=6.0)
c.para('{F:phases} shows the six phases, the loop-backs from evaluation to preparation and modeling, and the division of work between the two graduation projects. {T:phase} lists the content of each phase. The AI track never modifies the planner, so the rule engine is tested independently. Every experiment is stored as one YAML record (model identifier and revision, random seed, prompt hash, SHA-256 hash of the data manifest) appended to a results file, so every reported figure can be regenerated.')
c.table('phase', 'Phase content in Graduation Projects 1 and 2', [
 ['CRISP-DM phase','Graduation Project 1','Graduation Project 2'],
 ['Business understanding','Objectives, research questions RQ1–RQ3, success criteria','Revisit with results'],
 ['Data understanding','Tool check on public clips, EDA design, study-plan and ESCO profiling','Profiling of the full lecture set'],
 ['Data preparation','Normalization, glossary builder, segmentation prototype','Final data set and full annotation'],
 ['Modeling','Systems A and A+ on a gold sample; the translation arm on 10 sentences as a protocol check','Systems A-turbo, G, B, C, E, D, the gate and the translation experiment'],
 ['Evaluation','Evaluation protocol fixed','Development and test evaluation, error analysis'],
 ['Deployment','docker-compose skeleton','Demo mode and a small user trial'],
], [2100, 4300, 2960])
c.para('The two-week sprints and the closing phases are planned in {T:sprint}. Requirements are functional (lecture upload, cited summary, question answering, what-if plan, skill-gap view) and non-functional (correct right-to-left layout, a citation on every generated claim, offline operation on the laptop, and an answer latency of at most 20 seconds per question [TBM]).')
c.table('sprint', 'Sprint plan for Graduation Project 2', [
 ['Sprint','Dates (2027)','Deliverable'],
 ['1','1–14 Feb','Planner rules, study-plan tables, planner test suite; consent requests sent and corpus collection (1–26 Feb)'],
 ['2','15–28 Feb','Ingestion: audio extraction, recognition, slide text, frame–slide alignment; peak-memory measurement'],
 ['3','1–14 Mar','Correction systems A, A+, A-turbo, G, B, C, E, D and the evidence gate; edits table'],
 ['4','15–28 Mar','Segmentation, retrieval, tutor with citations, summary; gold transcripts and 100–130 questions complete by 26 Mar'],
 ['5','29 Mar–11 Apr','Career module and skill-gap evaluation; development tuning frozen with a commit hash'],
 ['6','12–25 Apr','Integration and demo mode; test-lecture runs on the frozen configuration'],
 ['Evaluation','26 Apr–16 May','B* arm, user trial, error analysis; the optional voice assistant (O5) runs in parallel only if Sprint 6 closed on time'],
 ['Report','17 May–15 Jun','Final report and demo rehearsal; final defense on 15 June'],
], [1300, 1700, 6360])

c.h3('Data Collection and Dataset Description')
c.para('The study has three targets: a gold transcript for recognition, gold answers with their supporting sentences for question answering, and rule outcomes for the planner. {T:dict} gives the data dictionary, which covers every entity of the architecture in {F:arch}. Prerequisites are stored as an expression tree so that AND and OR conditions are represented exactly. Data quality is checked for silence, music, signal-to-noise ratio, missing slides and OCR failure rate; every lecture receives a quality record before it enters the study.')
c.table('dict', 'Data dictionary', [
 ['Entity','Fields'],
 ['Lecture','lecture_id, course_code, lecturer_code, language_mix, duration_s, has_slides, recording_date, consent_ref, split'],
 ['Slide','slide_id, lecture_id, index, text, image_hash, n_chars'],
 ['Glossary','glossary_id, lecture_id, term, script, source (slide or course material), slide_id, frequency'],
 ['Sentence','sentence_id, lecture_id, t_start, t_end, raw_text, corrected_text, word_probs, sampled_decodes, lang_spans, slide_id, segment_id'],
 ['Segment','segment_id, lecture_id, t_start, t_end, sentence_ids, embedding vector(d)'],
 ['Edit','edit_id, run_id, sentence_id, span, candidate, tier, applied, evidence_ref, judged_by, judged_label'],
 ['Gold term','term_id, lecture_id, sentence_id, surface_raw, surface_gold, is_technical, lang, annotator'],
 ['Question','q_id, lecture_id, text, language, type, gold_sentence_ids, gold_answer'],
 ['Summary and citation','claim_id, lecture_id, claim_text, cited_sentence_id'],
 ['Quality record','lecture_id, snr_db, silence_ratio, slide_count, ocr_failure_rate'],
 ['Job','job_id, lecture_id, status, lease_until, attempts'],
 ['Experiment run','run_id, system, git_hash, model_revision, seed, prompt_hash, manifest_sha256, split'],
 ['Course and plan','course_code, credits, prereq_expr, coreq_expr, offered_term'],
 ['Skill, Course_Skill, Career_Path_Skill','skill_id, label_en, label_ar, source, version; course_code, skill_id, match_type, annotator_1_choice, annotator_2_choice, adjudicated; career_id, skill_id, importance'],
 ['User and Quiz_Result','user_id, role; user_id, q_id, score, timestamp (synthetic accounts during the study)'],
], [2200, 7160], fs=9.5, mono=(1,))
c.para('Question types are definition, procedure, comparison, numeric and term lookup. The gold sample of each lecture is one five-minute window drawn at random with a fixed seed from the windows that contain a slide and speech in at least 80% of their duration. The window is drawn before any system is run, so its selection cannot depend on system output.')

c.h3('Exploratory Data Analysis (EDA)')
c.para('The EDA decides, before modeling, which components are worth building. It comprises nine analyses: (1) a lecture inventory; (2) the share of Latin-script tokens per lecture; (3) detected language per 30-second window; (4) speech rate and silence; (5) OCR quality (tokens per slide, share of term-like tokens); (6) technical-term frequency and the **gate ceiling**, the share of gold technical terms that appear on a slide and can therefore be repaired by the gate; (7) how the recognizer writes English terms (Arabic script, Latin script, or dropped); (8) segment and sentence lengths; and (9) prerequisite-graph degrees and ESCO skills per career path. Figures show aggregates and short coded excerpts, never faces or raw audio. All values are [TBM].')
c.para('Analysis (7) tests the **script hypothesis** (HS): that the recognizer often writes English terms in Arabic letters while slides show them in Latin letters. A script bridge is built only if HS holds. In that case each glossary term is mapped to a few Arabic renderings by a small rule table, both forms are reduced to a consonant skeleton, and they are compared by normalized edit distance. If HS fails, Latin fuzzy matching is used.')
c.h3('Pilot Observations')
c.para('To confirm that the toolchain runs on the target laptop, Whisper {whisper} (faster-whisper implementation, FP16, beam size 5, voice-activity filter, word timestamps) transcribed the first ten minutes of each public video with the small and medium models (the first video lasts 7 min 17 s). {T:pilot} reports runtime and memory; each configuration ran once, and memory is the peak of the whole GPU.')
c.table('pilot', 'Whisper runs on the development laptop (single run each)', [
 ['Model','Video','Audio (s)','Time (s)','Real-time factor','Peak GPU memory'],
 ['small','v1','437','84','0.19','1.05 GB'],['small','v2','600','67','0.11','1.05 GB'],['small','v3','600','83','0.14','1.05 GB'],
 ['medium','v1','437','103','0.24','2.79 GB'],['medium','v2','600','74','0.12','2.79 GB'],['medium','v3','600','190','0.32','2.79 GB'],
], [1300, 1000, 1400, 1400, 2000, 2260])
c.para('Both models fit in 6 GB and run faster than real time. The 2.6-fold difference in medium-model time between v2 and v3 (same audio length) is not yet explained; the cause is investigated in Sprint 2 by varying previous-text conditioning and voice-activity settings. Without a gold transcript, the transcripts support only qualitative observations, which shaped the design: English terms are often written in Arabic letters (and more often in Latin letters by the medium model); repetition loops and invented words occur; stray characters from another script appeared once; and technical words are sometimes misheard (“benign” and “malignant” among them). These are the failure modes that the gate and the audit table are built to handle. They are not evidence that the correction works.')

c.h3('Data Preprocessing and Feature Engineering')
c.para('Audio is converted to 16 kHz mono with optional voice-activity detection. For matching and metrics only (displayed text is unchanged and the mapping is reversible), text is normalized: tatweel and diacritics are removed; alef variants, alef maqsura and ya, teh marbuta and ha, and hamza carriers are unified; Arabic-Indic digits become ASCII digits; and the text is put in Unicode NFC. Sentences are split on the recognizer’s punctuation or, failing that, on pauses, and every token is tagged by script (Arabic or Latin) as a language span.')
c.para('Slide text comes from the PPTX or PDF text layer when available and from OCR (Arabic and English) otherwise; page numbers and footers are removed, and mathematical formulas are excluded from the glossary. A glossary is built per lecture from its own slides and the course material. Sentences are embedded with one multilingual model. The gate uses four features: word probability, string distance to a glossary candidate, an in-slide flag and a repetition flag. Thresholds are tuned on development lectures only.')
c.para('Jordanian and Levantine speech is not Modern Standard Arabic. No dialect-to-MSA step is applied; the recognizer is evaluated against hand-corrected transcripts in the original dialect, and dialect mismatch is reported as a limitation. Because Arabic output is unvocalized, ambiguity is resolved from sentence and slide context rather than by a diacritizer.')

c.h3('Validation Design')
c.para('Splits are made by lecture and grouped by lecturer, never by sentence ({F:split}). Lectures L1–L3 are development lectures (P1, P2); L4–L8 are test lectures. L4 belongs to a lecturer who also appears in development (P2) and is reported separately; L5–L8 belong to two lecturers (P3, P4) who are unseen. Development and test lectures do not share course material, so glossary vocabulary cannot leak across the split. A lecture’s glossary is built from its own slides and course material, never from its gold transcript. Thresholds, prompts and models are tuned on development lectures only, frozen with a commit hash, and run once on the test lectures. {T:split} gives the annotation volume in each graduation project.')
c.figure('C:/GP-Lab/doc/fig2.png', 'split', 'Validation split by lecture and lecturer', width=5.4)
c.table('split', 'Annotation scale', [
 ['Item','Graduation Project 1','Graduation Project 2'],
 ['Lectures','Three public clips of about 10 minutes (tool check)','8 lectures: L1–L3 development, L4–L8 test'],
 ['Gold transcript','About 8 minutes in total','40 minutes (8 windows of 5 minutes)'],
 ['Questions','20–30 for protocol debugging','20–30 on development lectures; 80–100 on test lectures (16–20 per lecture), written from the whole lecture with audio-verified support sentences'],
 ['Harmful-edit audit','Protocol only','Every applied edit in the five test lectures'],
 ['Double annotation','—','All question-answer judgments and audited edits by two annotators; 40% overlap for term, segment and claim labels'],
], [1800, 3300, 4260])
c.para('**Annotation protocol.** Two annotators judge every question-answer pair and every audited edit, blind to the system that produced it (outputs are shuffled), using a written rubric with worked examples. These judgments carry the confirmatory claims, so none of them is single-annotated. For the remaining labels (technical-term status, segment boundaries, atomic-claim support and skill matches), two annotators label a random 40% subset and one annotator labels the rest. Disagreements are resolved by a third annotator. Agreement is reported as quadratically weighted Cohen’s κ {kappaw} for ordinal scales and Krippendorff’s α {kripp} for categorical labels, each with a bootstrap confidence interval. Weighted statistics are used because three-point scales give very wide intervals for unweighted κ.')
c.para('**Question source.** Questions are written from the whole lecture, not only from the five-minute gold window, by a team member who did not annotate that lecture. Each question has an Arabic and an English phrasing and a list of gold support sentences. The annotators listen to the audio around each support sentence and its two neighbors (about 30 seconds) and correct the reference there, so an answer key never depends on a recognition error; questions outside a gold window are therefore scored against this audio check and not against the word-error gold.')
c.para('**Statistical design.** The unit of analysis is the lecture within the lecturer, because questions from one lecture are correlated. With three test lecturers (G = 3; P2 has one test lecture and P3 and P4 have two each), a bootstrap that resamples lecturers has only 10 distinct resamples and omits the only P2 lecture in 29.6% of draws, so it cannot give valid intervals and is not used. Inference is conditional on the observed lectures and lecturers instead. Every metric is reported for each lecture and each lecturer. Paired comparisons on identical questions use a sign-flip permutation test on per-question differences, stratified by lecture, or McNemar’s test {mcnemar} for binary outcomes; intervals come from a bootstrap that resamples questions within each lecture; and the number of lectures in which a difference has the same sign (k of 5) is reported as a consistency check. Claims therefore concern these lectures and lecturers, and generalization to other lecturers is argued only from the consistency between P3 and P4 and is stated as a limitation. The confirmatory contrasts (C vs B, E vs C, D vs E, and D or E vs A, A+, A-turbo and G) are corrected with the Holm–Bonferroni procedure {holm}. Clustering reduces the effective sample size: with 80 test questions in five lectures (16 per lecture) and an intraclass correlation of 0.05–0.20, the design effect is 1.75–4.0 and the effective sample falls to about 20–46 questions. Only large differences are therefore claimable, and the minimum detectable effect is computed by simulation on development data and reported with every result [TBM]. A difference that is not significant is reported as inconclusive, never as no effect.')
c.para('**Safety audit.** All Tier 1 edits applied in the five test lectures are judged by listening to the surrounding audio, so the audit is not limited to the gold windows. The exact one-sided 95% Clopper–Pearson upper bound {cp} on the harmful share is 4.87% for 0 harmful edits in 60, 7.66% for 1 in 60, and stays at or below 5% for one harmful edit only when at least 93 edits are audited. With fewer than 59 edits no threshold claim is made and counts are reported.')
c.table('metrics', 'Evaluation metrics and their definitions', [
 ['Task','Metric and definition'],
 ['Recognition','WER and CER on normalized text against the gold transcript, overall and separately for the Arabic-script and Latin-script words of the gold transcript (the partition is taken from the reference, not from the recognizer output)'],
 ['Technical terms','Term-error rate = gold technical-term tokens not matched exactly after alignment ÷ all gold technical-term tokens; a term in the wrong script counts as an error. A script-lenient variant also accepts transliterations found by the rule table. Term recall = 1 − term-error rate'],
 ['Correction safety','Harmful share = applied edits judged unsupported or mis-supported ÷ applied edits; reported with the exact one-sided 95% bound. Mis-supported means supported by a slide term that the lecturer did not say'],
 ['Question answering','Correctness on a 3-point scale (0 wrong, 1 partial, 2 correct) by two annotators; reported as mean score and share of fully correct answers'],
 ['Cited answers','Citation precision = claims whose cited sentence supports them ÷ claims with a citation. Claim coverage = claims with a citation ÷ all claims. Claims are the atomic sentences of an answer. Ragas {ragas} is a secondary signal, used only if its Spearman correlation with human judgment on 30% of items is at least 0.6'],
 ['Retrieval','Recall@k = share of questions with a gold sentence in the top k (k = 1, 3, 5); MRR; BM25 {bm25} baseline'],
 ['Segmentation','Pk {pk} and WindowDiff {wd} with k equal to half the mean reference segment length in sentences, plus boundary F1 within ±1 sentence'],
 ['Planner','Pass rate on the test cases for prerequisites, credit limits, offering terms and co-requisites'],
 ['Skill gap','Precision and recall of the computed gap set against two annotators’ reference sets for the target career paths'],
], [1800, 7560], fs=9.5)
c.para('A language model used as a judge is never the model that produced the correction. A separate local model from a different family serves as judge, and its agreement with human judgments is reported. Generation runs use temperature 0 and a fixed seed. Decoding at temperature 0 is nearly deterministic, so the three repeats vary the seed of the sampled decodes and the order of the questions, and their spread is reported as run-to-run variance.')

# ===== 3.3.6 Modeling =====
start('Modeling or Analytical Approach', 3)
c.para('The modeling approach has four parts: the architecture and the pipeline that process a lecture ({S:arch}, {S:pipe}); the evidence-gated correction that forms the research contribution ({S:gate}); the experimental design that tests it ({S:systems}, {S:seg}, {S:bstar}); and the planner and skill-gap components ({S:plan}). Engineering components are fixed by requirements; only the correction, the segmentation and the translation arm are treated as experiments.')
c.h3('Proposed System Architecture')
c.para('{F:arch} shows the architecture. One FastAPI service hosts the planner, lecture, career and tutor modules. One PostgreSQL database with the pgvector extension stores relational data, embeddings and the job queue, which removes the need for a separate message broker on a single laptop. The Next.js client supports Arabic and English with right-to-left layout. A GPU worker polls the job table and opens only outbound connections, so a lecture can be processed on a machine behind a firewall. The language model runs locally under Ollama. The queue uses row locks with leases (FOR UPDATE SKIP LOCKED), a 60-second heartbeat and at most three retries per job.')
c.figure('C:/GP-Lab/doc/fig3.png', 'arch', 'System architecture of Murshidi AI (RTL: right-to-left layout)', width=5.6)
c.para('Five design decisions make the research component separable and auditable: (1) correction is split into candidate generation and an evidence gate with an edits table; (2) each sentence stores its raw text, corrected text and evidence, so citations can fall back to the raw text; (3) the stored unit is the sentence, and a retrieval chunk is a topic segment over sentences; (4) one multilingual embedding model is the default, with translation as an experiment arm; and (5) tokens carry language-span tags.')
c.h3('Lecture Pipeline')
c.para('A lecture is processed in eight steps ({F:pipe}). The worker extracts 16 kHz audio and frames (1); faster-whisper transcribes with word probabilities, weak spans are flagged from that decode alone, and three sampled alternative decodes are produced only for the flagged windows (2); in parallel on the CPU, slide text is read from the PPTX or PDF text layer or by OCR (3), and scene detection finds slide changes (4); candidate corrections are generated (5) and passed through the evidence gate (6); sentences are grouped into topic segments and embedded (7); and a cited summary and question answering are produced (8).')
c.figure('C:/GP-Lab/doc/fig4.png', 'pipe', 'Lecture-processing pipeline; the research module is outlined in orange', width=5.4)
c.para('**Frame–slide alignment.** Step 4 assigns each scene-change keyframe to a slide by global matching rather than by position, so jumps forward or backward and non-linear PDF scrolling do not break it. For keyframe k and slide j the score is s(k, j) = 0.5·(1 − h(k, j)/64) + 0.5·J(k, j), where h is the Hamming distance between 64-bit perceptual hashes and J is the Jaccard overlap between the normalized OCR tokens of the keyframe and the slide text. The keyframe is assigned to the slide with the highest score if the score is at least γ (tuned on development lectures); otherwise it is marked unaligned, slide evidence is withheld for that interval, and only the OCR text of the frame is used. When no slide file exists, OCR text of the frames is the only slide evidence and follows the two-keyframe rule of {S:gate}.')
c.para('**Resource plan.** The GPU stages run strictly in sequence: recognition first, then the model is unloaded, then the language model runs, unloaded after batch jobs and kept loaded during interactive answering so that the 20-second limit is met; OCR runs on the CPU. The default correcting model is a 4-bit quantized 3–4B instruction-tuned model. A 7–8B model is adopted only if the measured peak of the complete stack (Docker, PostgreSQL, Next.js, FastAPI, worker and model) stays within 5.5 GB of VRAM and 14 GB of RAM [TBM]. The recognition language is detected on the first 30-second window and re-detected per 30-second chunk when the detected language changes, and is never forced to a single language for a whole lecture. {T:fail} lists the failure modes and how each is handled.')
c.table('fail', 'Pipeline failure modes and handling', [
 ['Failure mode','Handling'],
 ['Scene detection fails (lecturer camera, fades, scrolling slides)','Alignment by global matching; unaligned intervals have no slide evidence'],
 ['OCR on code, formulas, mixed right-to-left and left-to-right text','Text layer first; formulas excluded from the glossary; OCR text used only as candidate evidence, never as a replacement'],
 ['Language mis-detected in mixed lectures','Per-chunk re-detection; chunk language logged'],
 ['Repetition loops and invented words in recognition','Compression-ratio and probability filters mark weak spans; raw text kept unless the gate applies a correction'],
 ['Job interrupted','Lease expires and the job is retried (at most three times)'],
 ['Claim without source in an answer','Claim is withheld; every displayed claim carries a sentence identifier'],
], [3900, 5460])
c.h3('Evidence-Gated Correction (Research Component)')
c.para('The language model reads a sentence, its neighbors and the slide text, and proposes repairs; the gate only vetoes ({F:gate}). The gate has four rules.')
c.bullets([
 '**Weak span (Stage 1, greedy decode only).** A span is flagged when its word probability is below a threshold, when its window has a compression ratio above 2.4 (a sign of repetition loops), or when it is a token that is out of vocabulary for a general word list (Arabic) or for the glossary and a general English list (Latin). These word lists are independent of the match the gate is meant to find, so detection does not depend on the correction. **Stage 2** then draws three sampled decodes for flagged windows only; their disagreement ranks candidates and never flags a span.',
 '**Distance.** d is the Levenshtein distance divided by the longer length, computed on consonant skeletons for Arabic-script strings and on lowercase letters for Latin strings. Arabic clitics (ال, و, ب, ف, ل, ك) are separated before matching and restored afterward, so a prefix is neither counted as distance nor mistaken for a root letter. Acronyms of four letters or fewer (AI, UI, IO) have an empty or near-empty consonant skeleton, so they are matched through a table of Arabic letter-name spellings and require an exact match and slide co-occurrence. The out-of-vocabulary test for Arabic uses a general word list extended with Levantine forms, so that dialect words are not mistaken for recognition errors. Multiword terms are matched token by token, with the distance limit applied to each token. Ties are broken by lowest d, then by presence on the current slide over an adjacent slide, then by the language model’s rank. τ is chosen on development lectures from {0.2, 0.3, 0.4}.',
 '**Tier 1 (apply).** The candidate appears in the slide text of the aligned slide or an adjacent slide and its distance is at most τ. Repetition elsewhere in the lecture is never sufficient alone, because the recognizer can repeat the same confident error. When no slide file exists, evidence from the OCR text of keyframes counts as Tier 1 only if the term appears in at least two consecutive keyframes of the interval; otherwise it is Tier 2.',
 '**Tier 2 (suggest) and abstain.** A candidate supported only by repetition or only by the global glossary is logged and shown as a hint; it is never applied and never used for citations. If no evidence exists, the raw text is kept. All decisions are written to the edits table.',
])
c.figure('C:/GP-Lab/doc/fig5.png', 'gate', 'Decision flow of the evidence gate', width=4.9)
c.para('The gate bounds fluent but unsaid output; it cannot stop a substitution that a nearby slide term supports but that the lecturer did not say. That residual risk is the reason the raw text is kept beside every correction and why such edits are counted separately as mis-supported. Terms that a lecturer says but never shows cannot be repaired by design, and the gate ceiling (EDA analysis 6) is reported as the upper limit of the method. Errors that are decoded with high confidence and are in vocabulary are not flagged and lie outside what the method can correct. An ablation compares slide-only evidence with slide-plus-repetition evidence, and an exploratory arm C+N (C with neighboring sentences but no gate) separates the effect of sentence memory from that of the gate; it lies outside the confirmatory family.')
c.para('LLM correction of recognition output is established {hypo,csgec}, and slide text as recognition context is established {sspeech,mala,slides}; the contribution here is therefore not that slides help recognition. What remains open, to our knowledge, is (i) Arabic–English code-switched university lectures, (ii) an audited apply, suggest or abstain gate with harm metrics, and (iii) the effect on question answering and citations rather than on word error rate alone. faster-whisper returns one hypothesis rather than the N-best list used in {hypo}, so alternatives are the beam output plus three sampled decodes (temperature 0.4–0.8, fixed seeds), generated only for windows that contain weak spans.')
c.h3('Compared Systems and Hypotheses')
c.para('Eight systems are compared ({T:systems}). The chain B, C, E, D adds one factor at a time and carries the main contrasts; A, A+, A-turbo and G are reference baselines. Two further baselines bound the comparison from below and above: a deterministic glossary-only replacement without a language model (G), and the larger large-v3-turbo model in 8-bit precision without correction (A-turbo). The glossary in A+ is passed in the recognizer’s initial prompt, ranked by slide frequency and truncated to the 223-token limit of that prompt.')
c.table('systems', 'Compared systems', [
 ['System','Description','Contrast it supports'],
 ['A','Whisper, raw output','Baseline'],
 ['A+','Whisper with glossary in the initial prompt','Prompt biasing'],
 ['A-turbo','large-v3-turbo (8-bit), raw output','Stronger recognizer'],
 ['G','Deterministic glossary replacement, no LLM','Value of the LLM'],
 ['B','LLM correction of the sentence alone','LLM correction'],
 ['C','B plus current-slide text','C vs B: slide context'],
 ['E','C plus the evidence gate','E vs C: the gate'],
 ['D','E plus two or three neighboring sentences','D vs E: sentence memory'],
], [1300, 4700, 3360])
c.bullets([
 '**H1.** D and E outperform A, A+, A-turbo, G and B on technical-term accuracy and on question-answering correctness (RQ1). D and E are treated as equivalent if the 95% question-level bootstrap interval of their difference lies within ±3 points; equivalence is a reportable result.',
 '**H2 (safety).** Among applied edits, the harmful share has an exact one-sided 95% upper bound of at most 5% (RQ1).',
 '**H3.** At least 90% of the claims that carry a citation are supported by the sentence they cite; claim coverage is reported beside it (RQ2).',
 '**H4.** Translating to English does not improve retrieval or answers by the margin defined in {S:bstar} (RQ3); the experiment can reject this.',
])
c.h3('Topic-Coherent Segmentation')
c.para('Retrieval works on topic segments of sentences. The primary method finds valleys in the cosine similarity between smoothed windows of multilingual sentence embeddings, as in {solb}, selecting minima by depth, and combines them with a slide-change prior: a slide change is a boundary candidate and valleys refine boundaries within a slide. The embedding model is BGE-M3 {bge} (multilingual-e5 {me5} is the alternative), the smoothing window is three sentences and the depth cutoff is tuned on development lectures. TextTiling {tt} with light clitic stripping and C99 {c99} are baselines. Segmentation is evaluated with Pk, WindowDiff and boundary F1 ({T:metrics}); slide boundaries may be hard to beat, and the result is reported either way.')
c.h3('Language Strategy and the Translation Experiment (B*)')
c.para('A shared representation of both languages is useful, and multilingual encoders already provide one {bge,me5,labse}. Two points limit a stronger pivot. A Unicode code point identifies a character, not a meaning, so the useful numeric representation is a learned embedding. Translating first can also hide dialect, code-switched terms and the very recognition errors that the correction targets. Whether translating into English helps some tasks is reported in the literature {etx} but is untested for Arabic–English lecture question answering with a small local model, so it is run as experiment B*.')
c.para('B* uses the same questions in Arabic and English phrasings. Retrieval compares R1 (native multilingual embedding), R2 (Arabic sentences translated to English, then embedded), R3 (R1 on corrected text) and R4 (R2 on corrected text), so that the effect of correction is separated from the effect of translation. Answering compares Q1 (answer directly in the question language), Q2 (translate question and sources to English, answer, return to Arabic) and Q3 (answer in English, then translate). Translation uses NLLB-200 (distilled) {nllb} or a quantized local model, and back-translation errors on mixed-language terms are counted. Translation is adopted only if R2 over R1 and R4 over R3 both raise recall@3 by at least 5 points with a lower confidence bound above zero, answer correctness under Q2 or Q3 is not more than 3 points below Q1, and the answer latency stays within 20 seconds per question. The 5-point margin is a threshold of practical relevance and not a detectable effect: at this sample size the minimum detectable difference is much larger, so smaller measured gains are reported as inconclusive and are not evidence for adoption.')
c.h3('Planner and Skill-Gap Components')
c.para('The academic planner is plain Python over the study-plan tables (prerequisite expressions, credit limits, offering terms), tested against a hand-written truth table that covers prerequisites, credit limits, offering terms and co-requisites; it proves correctness only on the listed cases. The tutor answers only from retrieved sentences, cites sentence identifiers and withholds claims without a source {rag}. Withholding is mechanical: the answer is split into atomic claims, each claim must carry the identifier of a retrieved sentence, and a claim whose identifier is missing or not in the retrieved set is removed before display.')
c.para('**Skill matching.** Each course outcome in the AAU course descriptions is mapped to ESCO skills {esco} in three steps. A multilingual embedding model proposes the five nearest ESCO skills; two annotators independently select the matching skills (exact or partial); and a third annotator resolves disagreements. The result is the Course_Skill table, with the match type and both annotators’ choices recorded. A student’s skills are the union of the skills of completed courses, which is deterministic. The skills of a career path are the essential ESCO skills of the target occupation; O*NET {onet} supplies English occupation descriptions to cross-check occupations where ESCO coverage is thin. The skill gap is the set difference between path skills and student skills, ranked by the importance of the skill to the occupation and by the number of courses that teach it. Evaluation uses the two target career paths (Data Engineer and MLOps), extended to further ESCO occupations if time allows, with reference gap sets built by two annotators, and reports precision, recall and agreement. ESCO’s Arabic labels are used where present, and the English label is the fallback.')
c.para('**Student-facing features.** Short quizzes are generated from corrected sentences, each question linked to its source sentence and scored by the citation-precision rule. The roadmap text is a template filled from the gap set and the course catalog, not free generation. Conformance with WCAG 2.2 AA {wcag} is checked on the client by an automated audit and a manual keyboard and contrast pass in Sprint 6. These features support the platform and are not experimental claims.')

# ===== 3.3.14 Tools =====
start('Tools, Reproducibility and Deployment', 3)
c.para('The implementation uses Python 3.11 (newer interpreters can lack wheels for the speech and OCR libraries), faster-whisper, FFmpeg, PySceneDetect, EasyOCR (Arabic and English) or Tesseract, python-pptx and PyMuPDF for slide text, LibreOffice in headless mode to render PPTX files to PDF so that perceptual hashes can be computed, sentence-transformers, rank-bm25, SciPy, jiwer, Ragas, FastAPI, PostgreSQL with pgvector, Next.js, Ollama, Docker Compose and pytest. Package versions are pinned in a lock file; model revisions and Ollama model digests are recorded as SHA-256 hashes; seeds are fixed; the CUDA and CTranslate2 versions are logged; and each milestone is tagged in Git. The environment is rebuilt by a documented install script in the project repository.')
c.para('{T:risks} lists the principal risks and the planned response.')
c.table('risks', 'Risks and responses', [
 ['Risk','Response'],
 ['CUDA library mismatch on Windows','Pinned versions; WSL2 or CPU decoding as fallback'],
 ['GPU or RAM exhaustion','Sequential GPU stages, CPU OCR, 3–4B default model, peak-memory test in Sprint 2'],
 ['Medium model too slow','Use the small model; run a larger model on CPU for gold clips only'],
 ['Slide alignment fails','Unaligned intervals carry no slide evidence; OCR-only fallback'],
 ['Few Tier 1 edits for the H2 audit','Audit all edits in all test lectures; report counts only if fewer than 59'],
 ['Low annotator agreement','Weighted κ and α reported; third-annotator adjudication; rubric revised on development items'],
 ['Subjective skill mapping','Two annotators and a third for conflicts; agreement reported'],
 ['Judge model circularity','Separate local judge of a different model family'],
 ['Student voices in recordings','Manual removal before storage; local-only processing'],
 ['Lecturer consent refused or video link lost','Use a lecture recorded by the team; local copies of public clips are kept for the tool check only'],
 ['Correction shows no gain','Report as a finding; the contribution is then the gate, the audit and the protocol'],
], [3600, 5760])

# ===== 3.4 Summary =====
last = c.el
summ = new_p('Heading 2', 'Summary', keep_next=True)
last.addnext(summ._p)
c = Cursor(summ._p)
c.para('The methodology combines CRISP-DM with two-week software sprints. Its research component is an evidence-gated, slide-grounded correction of Arabic–English lecture transcripts, evaluated on lecture-level, lecturer-grouped splits with conditional, lecture-stratified statistics, blind annotation and an exact safety bound. The architecture, pipeline, data dictionary, ethics and retention rules, and metric definitions are fixed here, so Graduation Project 2 can proceed directly to implementation and evaluation.')

# ===== REFERENCES =====
cur = Cursor(rf)
for n, k in enumerate(ORDER, 1):
    p = new_p('Reference'); add_runs(p, f'[{n}]  ' + REFS[k]); cur.put(p)

# ===== ABBREVIATIONS: union of the draft's list and the Chapter 3 list =====
ab = D.tables[1]; cur_ab = {r.cells[0].text.strip(): r.cells[1].text.strip() for r in ab.rows[1:]}
mine = dict(abbr)
cur_ab.update(mine)
import re as _re
_W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
_txt = []
for _p in D.element.body.iter(_W + 'p'):
    if any(a is ab._tbl for a in _p.iterancestors()): continue
    _txt.append(''.join(t.text or '' for t in _p.iter(_W + 't')))
_txt = '\n'.join(_txt)
def _used(k): return _re.search(r'(?<![A-Za-z0-9])' + _re.escape(k) + r'(?![A-Za-z])', _txt) is not None
for k, v in {'CC BY': 'Creative Commons Attribution license', 'Q&A': 'Questions and answers', 'AR/EN': 'Arabic/English', 'W3C': 'World Wide Web Consortium'}.items():
    if _used(k) and k not in cur_ab: cur_ab[k] = v; print('abbr added', k)
for k in [k for k in cur_ab if not _used(k)]:
    print('abbr dropped (unused)', k); del cur_ab[k]
items = sorted(cur_ab.items(), key=lambda kv: kv[0].lower().replace('*', ''))
# full cell borders so adjacent rows never merge visually
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
_pr = ab._tbl.tblPr
for _b in _pr.findall(_W + 'tblBorders'): _pr.remove(_b)
_pr.append(parse_xml('<w:tblBorders %s>' % nsdecls('w') + ''.join('<w:%s w:val="single" w:sz="4" w:space="0" w:color="808080"/>' % e for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV')) + '</w:tblBorders>'))
while len(ab.rows) < 1 + len(items): ab._tbl.append(copy.deepcopy(ab.rows[-1]._tr))
while len(ab.rows) > 1 + len(items): ab._tbl.remove(ab.rows[-1]._tr)
for r, (k, v) in zip(ab.rows[1:], items):
    settext(r.cells[0].paragraphs[0], k); settext(r.cells[1].paragraphs[0], v)
D.save(OUT)
print('saved', OUT, 'refs', len(ORDER), 'abbr', len(items))
