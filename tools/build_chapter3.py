import docx, glob, copy, re, sys
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from docx.enum.text import WD_ALIGN_PARAGRAPH

SRC = glob.glob('C:/Users/Admin/.claude/uploads/02398013-d742-4b0d-aa76-2b2e79af3d7f/b8cef9e7*')[0]
OUT = sys.argv[1]
D = docx.Document(SRC)
P = list(D.paragraphs)
body = D.element.body

# ---------- references (numbered by first citation) ----------
REFS = {
 'crisp':  'P. Chapman et al., “CRISP-DM 1.0: Step-by-step data mining guide,” SPSS Inc., 2000.',
 'hypo':   'C. Chen et al., “HyPoradise: An open baseline for generative speech recognition with large language models,” in Proc. NeurIPS Datasets and Benchmarks, 2023, arXiv:2309.15701.',
 'csgec':  'C. Chen et al., “Generative error correction for code-switching speech recognition using large language models,” arXiv:2310.13013, 2023.',
 'sspeech':'H. Wang, F. Yu, X. Shi, Y. Wang, S. Zhang, and M. Li, “SlideSpeech: A large-scale slide-enriched audio-visual corpus,” in Proc. ICASSP, 2024, arXiv:2309.05396.',
 'mala':   'G. Yang, Z. Ma, F. Yu, Z. Gao, S. Zhang, and X. Chen, “MaLa-ASR: Multimedia-assisted LLM-based ASR,” arXiv:2406.05839, 2024.',
 'slides': 'S. Sinhamahapatra and J. Niehues, “Do slides help? Multi-modal context for automatic transcription of conference talks,” arXiv:2510.13979, 2025.',
 'whisper':'A. Radford et al., “Robust speech recognition via large-scale weak supervision,” arXiv:2212.04356, 2022.',
 'rag':    'P. Lewis et al., “Retrieval-augmented generation for knowledge-intensive NLP tasks,” in Proc. NeurIPS, 2020, arXiv:2005.11401.',
 'bge':    'J. Chen et al., “M3-Embedding: Multi-linguality, multi-functionality, multi-granularity text embeddings through self-knowledge distillation,” arXiv:2402.03216, 2024.',
 'me5':    'L. Wang et al., “Multilingual E5 text embeddings: A technical report,” arXiv:2402.05672, 2024.',
 'labse':  'F. Feng et al., “Language-agnostic BERT sentence embedding,” in Proc. ACL, 2022, arXiv:2007.01852.',
 'tt':     'M. A. Hearst, “TextTiling: Segmenting text into multi-paragraph subtopic passages,” Comput. Linguist., vol. 23, no. 1, pp. 33–64, 1997.',
 'c99':    'F. Y. Y. Choi, “Advances in domain independent linear text segmentation,” in Proc. NAACL, 2000.',
 'solb':   'A. Solbiati et al., “Unsupervised topic segmentation of meetings with BERT embeddings,” arXiv:2106.12978, 2021.',
 'wd':     'L. Pevzner and M. A. Hearst, “A critique and improvement of an evaluation metric for text segmentation,” Comput. Linguist., vol. 28, no. 1, pp. 19–36, 2002.',
 'etx':    'J. Etxaniz et al., “Do multilingual language models think better in English?,” arXiv:2308.01223, 2023.',
 'ragas':  'S. Es et al., “Ragas: Automated evaluation of retrieval augmented generation,” arXiv:2309.15217, 2023.',
 'v1':     'Elgouhary AI, “Unsupervised learning” (lecture video, Egyptian Arabic), YouTube. https://youtu.be/mvWZdHi7raw (accessed Dec. 27, 2026).',
 'v2':     'I. Almosallam, “Decision trees” (lecture video, Arabic), YouTube. https://www.youtube.com/watch?v=9SFtiNMXf9A (accessed Dec. 27, 2026).',
 'v3':     'A. Yousry, “Decision tree #31” (lecture video, Egyptian Arabic), YouTube. https://www.youtube.com/watch?v=T7SU-9o7HCE (accessed Dec. 27, 2026).',
}
ORDER = []
def cite(m):
    keys = m.group(1).split(',')
    nums = []
    for k in keys:
        k = k.strip()
        if k not in ORDER: ORDER.append(k)
        nums.append(ORDER.index(k)+1)
    return '[' + ', '.join(str(n) for n in sorted(nums)) + ']'
def C(t): return re.sub(r'\{([a-z0-9, ]+)\}', cite, t)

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
        p = new_p('Figure Placeholder'); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(path, width=Inches(width))
        for r in p.runs: r.font.color.rgb = RGBColor(0,0,0)
        self.put(p); self.caption('Figure', n, text, False)
    def table(self, n, text, rows, widths, fs=10):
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

# ---------- COVER ----------
settext(P[5], 'Murshidi AI: Academic Planning, Lecture Understanding and Career Guidance')
delete(P[6]); delete(P[9])
tb = D.tables[0]
students = [('Hesham Mohammad Isaid Yehya','202320712'),('Ibraheem Basheer Adnan Shraiteh','202310794'),('Zaid Mohammad Ahmad Alshobaki','202420491'),('Ahmed Nibras Ahmed Abu Mallooh','202311088')]
while len(tb.rows) < 1 + len(students): tb._tbl.append(copy.deepcopy(tb.rows[-1]._tr))
for i, (nm, sid) in enumerate(students, 1):
    for c, v in zip(tb.rows[i].cells, (nm, sid)): settext(c.paragraphs[0], v)
settext(P[10], 'Supervisor: Dr. Hossam Almahasneh')
cover_note_anchor = P[14]

# ---------- FRONT MATTER ----------
delete(P[17]); settext(P[18], '[Acknowledgment text: to be completed by the team]')
delete(P[20]); settext(P[21], '[Abstract text: to be written with the Introduction (Ahmed Nibras Abu Mallooh)]')
settext(P[22], 'Keywords: lecture intelligence; Arabic–English code-switching; speech recognition correction; retrieval-augmented generation; academic planning')

def field_par(instr, placeholder):
    p = new_p()
    def fc(t):
        r = OxmlElement('w:r'); f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), t); r.append(f); return r
    p._p.append(fc('begin'))
    r = OxmlElement('w:r'); it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr; r.append(it); p._p.append(r)
    p._p.append(fc('separate'))
    r = OxmlElement('w:r'); t = OxmlElement('w:t'); t.text = placeholder; r.append(t); p._p.append(r)
    p._p.append(fc('end'))
    return p
for idx in (24, 26, 28): delete(P[idx])
delete(P[30])
ab = D.tables[1]
abbr = [('API','Application programming interface'),('ASR','Automatic speech recognition'),('CER','Character error rate'),('CRISP-DM','Cross-industry standard process for data mining'),
        ('EDA','Exploratory data analysis'),('ESCO','European skills, competences, qualifications and occupations'),('LLM','Large language model'),('OCR','Optical character recognition'),
        ('QA','Question answering'),('RAG','Retrieval-augmented generation'),('RTL','Right-to-left'),('WER','Word error rate')]
while len(ab.rows) < 1 + len(abbr): ab._tbl.append(copy.deepcopy(ab.rows[-1]._tr))
for i, (a, m) in enumerate(abbr, 1):
    for c, v in zip(ab.rows[i].cells, (a, m)): settext(c.paragraphs[0], v)

# ---------- CHAPTERS 1 and 2 : remove guidance, mark owner ----------
for i in range(33, 66):
    if sty(P[i]) in ('Guidance', 'FigurePlaceholder') or i == 48:
        delete(P[i])
n1 = new_p(None, '[Chapter 1 text: to be written by Ahmed Nibras Abu Mallooh. The Gantt chart and project outline belong here.]', italic=True)
P[32]._p.addnext(n1._p)
n2 = new_p(None, '[Chapter 2 text: to be written by Ibraheem Basheer Shraiteh. The comparison table below is the template’s sample and should be replaced.]', italic=True)
P[51]._p.addnext(n2._p)

# ---------- CHAPTER 3 ----------
H = {i: P[i] for i in range(66, 101)}
for i in (68, 70, 72, 73, 74, 76, 77, 78, 79, 80, 82, 84, 86, 88, 90):
    if i in (73, 74): delete(H[i]); continue
    delete(H[i])
settext(H[71], 'Methodology Process (CRISP-DM Adapted)')

# Overview
c = Cursor(H[67]._p)
c.para('This chapter describes the data, the methodological framework and the planned evaluation of Murshidi AI, a bilingual (Arabic and English) web platform that combines a deterministic academic planner, a lecture-understanding pipeline and a career-pathway module. The platform is a hybrid project: part of it is conventional software (rules, database, user interface) and part of it is a data-driven AI pipeline. The chapter therefore adopts CRISP-DM {crisp} for the data and AI work and nests it in an iterative software lifecycle of two-week sprints.')
c.para('The chapter has one methodological focus: the lecture pipeline, where recorded lectures are turned into timestamped, slide-aligned, citable text. Its research component is an evidence-gated, sentence-level correction of Arabic–English code-switched speech-recognition output, in which a correction is applied only when independent evidence (the slide shown at that moment, or repetition elsewhere in the same lecture) supports it. The rest of the platform is engineering and is described only as far as it affects the evaluation.')
c.para('**Status of this chapter.** This is the methodology of Graduation Project 1. No result of the proposed experiments is reported. Quantities that will be produced by those experiments are marked [TBM] (to be measured) and will be filled in during Graduation Project 2. The only numbers measured so far are the runtime and memory figures of a small pilot (Section “Pilot observations”), which are not accuracy results.')

# Data availability
c = Cursor(H[69]._p)
c.para('Feasibility was assessed along five dimensions before the methodology was fixed (Table 2). The main constraints are permission to use lecture recordings and the limited memory of the development GPU.')
c.table(2, 'Feasibility assessment', [
 ['Dimension','Rating','Evidence and action'],
 ['Data and permissions','Amber','Lecture access exists through a student account, but the rights belong to the lecturer and the university. Written consent is required before any university recording is used in the report. Study plans are official AAU documents. ESCO and O*NET are open; the licence text and version date will be recorded.'],
 ['Computing','Green (pilot), amber (full)','Laptop with Intel Core i5-13420H, 15.6 GB RAM and an NVIDIA RTX 4050 with 6 GB. Whisper small and medium run on it (Section “Pilot observations”); the large model is untested [TBM].'],
 ['Technical skills','Amber','Speech recognition and OCR on Windows are the main risk (CUDA libraries). Fallback: WSL or CPU decoding.'],
 ['Deployment','Green','One laptop with docker compose; a demo mode with stored sample data.'],
 ['Cost','Green','Local open models; a free-tier API is optional and only used if university terms allow it.'],
], [1700, 1500, 6160])
c.table(3, 'Data sources', [
 ['Source','Type','Volume','Access'],
 ['Recorded lectures and slides','Video or audio; PPTX/PDF','Pilot: first 10 minutes of three public lecture videos. Project 2 target: about 8 university lectures [TBM]','Pilot: public videos, kept locally for research only. University lectures: portal access plus written lecturer consent'],
 ['AAU study plan and course descriptions','PDF or web','One programme, about 40–60 courses','Official documents, transcribed to tables'],
 ['ESCO and O*NET','CSV or database','Counts recorded at download','Open licences'],
 ['Course slides and PDFs','PDF/PPTX','2–3 courses','University material; used only to build glossaries, not redistributed'],
], [2000, 1500, 3100, 2760])
c.para('**Ethics and permissions.** Lecture recordings and slides are the intellectual property of the lecturers and Amman Arab University. A team member’s account provides access only; it does not transfer rights. University recordings will be used solely for academic research and only after written consent from each lecturer and approval of the supervisor; no university clip appears in the report before that consent is on file. Recordings are stored locally, are not redistributed and are not committed to version control; only derived, non-identifying artefacts (short transcript excerpts and metrics) appear in the report. Lecturers are referred to by codes (L1, L2, …) and incidental student voices are not transcribed. Local models are used by default so that no recording leaves the machine, and any external API is checked against the university’s terms first. The system is a study aid and makes no eligibility or grading decisions.')
c.para('**Pilot material.** While consent is being requested, the tools are tested on the first ten minutes of three publicly available Arabic lecture videos {v1,v2,v3} (two in Egyptian Arabic and one in Saudi Arabic, all with English technical terms and visible slides). They are used only to test tools and to look at the data, are kept in a private folder outside version control, are not redistributed and will be deleted after the experiments. They do not stand in for university lectures: the results of the final study will be obtained on university lectures, and if consent is refused a lecture recorded by the team will be used instead.')

# Methodology process
c = Cursor(H[71]._p)
c.para('CRISP-DM was chosen as the primary workflow because its phases map directly onto the objectives and the evaluation of this project, and because its loop-back arrows match the expected iteration (for example, if term-level error stays high, the correction stage is revised). It is silent on user interface, requirements and deployment, so it is combined with two-week software sprints that deliver the planner, the API, the GPU worker and the interface. The alternatives considered are in Table 4.')
c.table(4, 'Comparison of candidate frameworks', [
 ['Alternative','Reason it is not the primary framework'],
 ['CRISP-DM alone','Does not cover user interface, requirements or deployment'],
 ['ML lifecycle / MLOps','Too heavy for a one-laptop demonstration; only data versioning, fixed seeds and an experiment log are borrowed'],
 ['Waterfall','Cannot absorb ASR or LLM results that change the design'],
 ['KDD / SEMMA','No business-understanding phase'],
], [2300, 7060])
c.figure('C:/GP-Lab/doc/fig1.png', 1, 'Phases of the adopted methodology')
c.para('Table 5 shows what is done in each phase during Graduation Project 1 and what is deferred to Graduation Project 2. The AI track never modifies the planner, so the rule engine can be tested on its own. Every experiment is stored as one YAML record (model identifier and revision, random seed, prompt hash, SHA-256 hash of the data manifest) and appended to a results file, so every reported figure can be regenerated.')
c.table(5, 'Phase mapping for Graduation Projects 1 and 2', [
 ['CRISP-DM phase','Graduation Project 1 (to January 2027)','Graduation Project 2'],
 ['Business understanding','Objectives, research questions, success criteria','Revisit with results'],
 ['Data understanding','Pilot clips, exploratory analysis, study-plan and ESCO profiling','Profiling of the full lecture set'],
 ['Data preparation','Text normalisation, glossary builder, segmentation prototype','Final data set and full annotation'],
 ['Modelling','Run: systems A and A+ on a short gold sample. Smoke test only: the translation arm B*. Specified but not run: B, C, D, E and the gate','Implement and tune C, D, E and the gate; run B*'],
 ['Evaluation','Protocol fixed; development-only numbers [TBM]','Development and test evaluation, error analysis'],
 ['Deployment','docker-compose skeleton','Demo mode and a small user trial'],
], [2100, 4300, 2960])
c.para('The research question guiding the lecture module is: **does evidence-gated, slide-grounded sentence-level correction of Arabic–English code-switched lecture transcripts improve technical-term accuracy and downstream question-answering correctness, without introducing harmful edits?** A second question concerns the faithfulness of cited answers. The wording of both questions is proposed and will be aligned with Chapter 1 and confirmed with the supervisor.')


# ---- Data collection ----
c = Cursor(H[75]._p)
c.para('The data of the project are of four kinds, and there is no single target variable: the target is a gold transcript for speech recognition, a gold answer and gold supporting sentences for question answering, and a rule outcome for the planner. Lecture material is stored per lecture, sentence, edit and question. Table 6 gives the planned data dictionary.')
c.table(6, 'Planned data dictionary', [
 ['Entity','Fields'],
 ['Lecture','lecture_id, course_code, lecturer_code, language_mix, duration_s, has_slides, slide_count, recording_date, consent_ref'],
 ['Sentence','sentence_id, lecture_id, t_start, t_end, raw_text, corrected_text, lang_spans, slide_id, segment_id'],
 ['Edit','edit_id, sentence_id, span, candidate, tier (T1, T2 or abstain), evidence_ref, judged (ok, unsupported, mis-supported)'],
 ['Gold term','term_id, surface_raw, surface_gold, is_technical, lang, annotator'],
 ['Question','q_id, lecture_id, text, language, gold_sentence_ids, gold_answer, type'],
 ['Course and plan','course_code, credits, prerequisites, offered_term'],
 ['Skill','skill_id, label_en, label_ar (optional), source, version'],
], [1800, 7560])
c.para('Data quality will be checked for silence, music and low signal-to-noise ratio, missing slides and OCR failure rate. Privacy and ethics measures are those of Section “Data Availability”: coded lecturer names, no student voices, local storage, and no redistribution of recordings.')

# ---- EDA ----
c = Cursor(H[81]._p)
c.para('Exploratory analysis is planned on the pilot clips first and on the full lecture set in Graduation Project 2. Its purpose is to decide, before any modelling, which components are worth building. The planned items are: (1) a lecture inventory table; (2) the share of Latin-script tokens per lecture; (3) the detected language per 30-second window; (4) speech rate and silence; (5) OCR quality (tokens per slide and the share of term-like tokens); (6) the frequency of technical terms and the **gate ceiling**, i.e. the share of gold technical terms that appear on a slide or are repeated in the lecture and can therefore be repaired by the gate at all; (7) **how the recogniser writes English terms** (in Arabic script, in Latin script, or dropped); (8) segment and sentence lengths; and (9) prerequisite-graph degrees and ESCO skills per career path. Figures will show aggregate statistics and short coded excerpts only, never faces or raw audio. All values are [TBM].')
c.para('Item 7 tests a hypothesis (H0) that is not assumed: that the recogniser often writes English terms in Arabic letters while the slides show them in Latin letters. Only if this is common will a script bridge be built, in which each glossary term is mapped to a few Arabic renderings by a small hand-written rule table, both sides are reduced to a consonant skeleton and compared by normalised edit distance. Otherwise plain fuzzy matching on Latin text is sufficient.')
c.h3('Pilot observations (preliminary)')
c.para('To check that the toolchain works on the target laptop, Whisper {whisper} (faster-whisper implementation, FP16, beam size 5, voice-activity filter, word timestamps) was run with the small and medium models on the first ten minutes of each pilot video (the first video is 7 min 17 s long). Table 7 reports runtime and memory. Each configuration was run once; memory is the peak of the whole GPU, not of the model alone.')
c.table(7, 'Pilot ASR runs on the development laptop (single run each)', [
 ['Model','Video','Audio (s)','Time (s)','Real-time factor','Peak GPU memory'],
 ['small','v1','437','84','0.19','1.05 GB'],['small','v2','600','67','0.11','1.05 GB'],['small','v3','600','83','0.14','1.05 GB'],
 ['medium','v1','437','103','0.24','2.79 GB'],['medium','v2','600','74','0.12','2.79 GB'],['medium','v3','600','190','0.32','2.79 GB'],
], [1300, 1000, 1400, 1400, 2000, 2260])
c.para('Both models fit in 6 GB and run faster than real time. Reading the transcripts (no gold transcript exists yet, so this is an impression, not a measurement) suggests four things that the design must handle: English technical terms are often written in Arabic letters, and more often in Latin letters by the medium model; occasional repetition loops and invented words occur; stray characters from another script appeared inside an Arabic sentence in one clip; and some technical words are misheard (for example “benign” and “malignant”). These observations motivate the gate and the audit table, but they are not evidence that the correction method works.')

# ---- Preprocessing ----
c = Cursor(H[83]._p)
c.para('Audio is converted to 16 kHz mono, with optional voice-activity detection, and transcribed. Text is then normalised for matching and metrics only (the displayed text is unchanged and the map is reversible): tatweel and diacritics are removed, alef forms are unified, alef maqsura and ya are unified, Arabic-Indic digits become ASCII digits, and the text is put in Unicode NFC form. The transcript is split into sentences using the recogniser’s punctuation or, failing that, pauses, and each token is tagged by script (Arabic or Latin) as a language span.')
c.para('Slide text is taken from the PPTX or PDF text layer when available and from OCR (Arabic and English) otherwise; page numbers and footers are removed. A glossary is built per lecture from its own slides and the course material. Sentences are embedded with one multilingual model. For the gate, the features are word probability, string distance to a glossary candidate, an in-slide flag and a repetition flag. Thresholds (the distance limit and the segmentation depth cut-off) are tuned on development lectures only.')
c.para('Jordanian and Levantine speech is not Modern Standard Arabic. No dialect-to-MSA step is added; the recogniser is evaluated against a hand-corrected transcript, and dialect is stated as a limitation. Because Arabic output is unvocalised, ambiguity is resolved from sentence and slide context rather than by a diacritiser.')

# ---- Validation ----
c = Cursor(H[85]._p)
c.para('Splits are made by lecture, never by sentence, because neighbouring sentences and the glossary would leak information across a sentence-level split. Lectures are grouped by lecturer, and the test set contains at least one lecturer who does not appear in development (Figure 2). A lecture’s glossary is built from its own slides and course material, never from its gold transcript. Thresholds and prompts are tuned on development lectures only, frozen with a commit hash and run once on the test lectures.')
c.figure('C:/GP-Lab/doc/fig5.png', 2, 'Planned validation split and leakage controls', width=5.6)
c.para('Baselines are systems A, A+ and B (Section “Compared systems and hypotheses”), BM25 for retrieval, and a hand-written truth table for the planner. Uncertainty is reported with counts, paired bootstrap or McNemar tests on identical questions, and confidence intervals; conclusions are limited to the lecturers and courses sampled. Any LLM used as a judge must not be the model that produced the correction, and generation runs use temperature 0 and a fixed seed, with one repeat to show variance.')
c.table(8, 'Annotation scale for the pilot and for Graduation Project 2', [
 ['Item','Graduation Project 1 (pilot)','Graduation Project 2 (plan)'],
 ['Lectures','3 clips of about 10 minutes','8 lectures: 3 development, 5 test, including one unseen lecturer [TBM]'],
 ['Gold transcript','About 8 minutes in total','About 40 minutes (8 × 5 minutes)'],
 ['Questions','20–30, to debug the protocol only','60–100, written by one student and checked by a second'],
 ['Agreement','None claimed','Cohen’s kappa on a 20% overlap'],
], [1700, 3300, 4360])
c.table(9, 'Evaluation metrics per task', [
 ['Task','Metric'],
 ['Speech recognition','WER and CER on normalised text, per language span'],
 ['Technical terms','Term-error rate and term recall'],
 ['Correction safety','Share of applied edits that are unsupported or mis-supported, with counts and an exact one-sided 95% upper bound; at least 60 annotated applied edits are needed for a threshold claim, otherwise counts only'],
 ['Question answering','Correctness on a 3-point scale by two annotators, per system'],
 ['Cited answers','Citation precision and claim coverage; Ragas {ragas} only as a secondary signal checked against human judgement'],
 ['Retrieval','Recall@k and MRR'],
 ['Segmentation','Pk and WindowDiff {wd} on hand-labelled segments'],
 ['Planner','Pass rate on the listed test cases (proves only those cases)'],
 ['Skill gap','Precision and recall of the set difference against hand-made sets'],
], [2400, 6960])

# ---- Modelling ----
c = Cursor(H[87]._p)
c.h3('Proposed System Architecture')
c.para('The architecture keeps one FastAPI service (planner, lecture, career and tutor modules and an LLM gateway), one PostgreSQL database with the pgvector extension (relational data, embeddings and a jobs table used as a queue), file storage, a Next.js client with right-to-left support, and a GPU worker that polls the jobs table and only makes outbound connections (Figure 3). A separate message broker was not added because there is no measured need for one on a single laptop. The architecture is a baseline and not a fixed design; it will be revised if the experiments require it.')
c.figure('C:/GP-Lab/doc/arch.png', 3, 'System architecture of Murshidi AI', width=6.4)
c.para('Five changes were made to the first sketch of the lecture module so that the research component is separable and auditable: (1) step 6 is split into candidate generation (6a) and an evidence gate (6b), with an edits table; (2) every sentence stores its raw text, corrected text and edit evidence, so citations can always fall back to the raw text; (3) the stored unit is the sentence and a chunk is a topic segment over sentences; (4) one multilingual embedding model is used by default, and translation is an optional experiment arm; and (5) tokens carry language-span tags (Arabic or Latin).')
c.h3('Lecture Pipeline')
c.para('A lecture is processed in eight steps by the GPU worker (Figure 4): the worker polls for a job (1); FFmpeg extracts audio and frames (2); faster-whisper transcribes with word probabilities and, for weak spans, a few sampled alternative decodes (3); in parallel, scene detection finds slide changes (4) and slide text is read or OCR-ed (5); candidate corrections are generated (6a) and passed through the evidence gate (6b); sentences are segmented by topic and embedded (7); and a cited summary is generated (8). Speech recognition and the LLM run one after the other, because 6 GB cannot hold both. The language is detected once from the first 30-second window, or per 30-second chunk as a fallback, and is never forced to Arabic or English for a whole lecture.')
c.figure('C:/GP-Lab/doc/fig3.png', 4, 'Lecture-processing pipeline with the research module outlined')
c.h3('Evidence-Gated Correction (Research Component)')
c.para('The LLM reads a sentence, its neighbours and the slide text, and proposes repairs. The gate only vetoes: a span is considered when its word probability is low, when an English-like term is written in Arabic script, or when sampled decodes disagree. Candidates come from the LLM and from glossary terms within a distance limit. Evidence has two tiers. **Tier 1 (apply):** the candidate appears in the slide text shown in that time window or an adjacent slide, or repeats as a high-probability occurrence elsewhere in the same lecture, and its distance is within the limit. **Tier 2 (suggest only):** the candidate is supported only by the global glossary; it is logged and shown as a hint but never applied and never used for citations. Otherwise the raw text is kept. Every decision is written to the edits table (Figure 5).')
c.figure('C:/GP-Lab/doc/fig4.png', 5, 'Decision flow of the evidence gate', width=5.4)
c.para('The design has two stated limits. First, the gate bounds fluent but unsaid output; it does not stop a wrong substitution that a nearby slide term supports (for example a similar-sounding word that is also on the slide). This is why the raw text is kept beside the correction and why mis-supported edits are counted separately. Second, terms that a lecturer says but never shows or repeats cannot be repaired by design; the gate ceiling (EDA item 6) is reported as the upper limit of the method.')
c.para('Correcting ASR output with an LLM is established {hypo,csgec}, and slide text as context for recognition is also established {sspeech,mala,slides}. The claim of this project is therefore not that slides help recognition. What is open, to the best of our knowledge, is (i) Arabic–English code-switched university lectures, (ii) an audited apply, suggest or abstain gate with harm metrics, and (iii) the effect on question answering and citations rather than on word error rate alone. A limited search cannot prove that no earlier work exists, and Chapter 2 should say so. Note that faster-whisper returns one hypothesis rather than the N-best list used in {hypo}; alternatives are therefore the beam output plus three sampled decodes (temperature 0.4–0.8, fixed seeds) on pilot and gold segments only.')
c.h3('Compared Systems and Hypotheses')
c.para('Six systems are compared, each differing from the previous one by one factor: **A**, raw Whisper; **A+**, Whisper with a glossary in its initial prompt; **B**, LLM sentence correction without context; **C**, B plus the current slide text; **E**, C plus the gate; and **D**, E plus a window of two or three neighbouring sentences (sentence memory). The contrasts are C against B (slide context), E against C (the gate) and D against E (sentence memory). The last is the form in which the idea of understanding words from sentence context is tested.')
c.bullets([
 '**H1.** D and E outperform A and B on technical-term question-answering accuracy. D outperforms E only if sentence memory adds value; D equal to E is a reportable result.',
 '**H2 (safety).** Among applied edits, the harmful share (unsupported or mis-supported) is low. With at least 60 annotated applied edits the exact one-sided 95% upper bound is reported (0 harmful out of 60 gives about 4.9%); with fewer, only counts are reported and no threshold is claimed. The acceptable bound is a decision for the supervisor.',
])
c.h3('Topic-Coherent Segmentation')
c.para('Retrieval works on topic segments of sentences. The primary method detects valleys in the cosine similarity between smoothed windows of multilingual sentence embeddings (as in {solb}), with minima chosen by depth. It is combined with a slide-change prior: a slide change is a boundary candidate and valleys refine the boundaries inside a slide. TextTiling {tt} (with light clitic stripping) and C99 {c99} are baselines. Segmentation is evaluated with Pk and WindowDiff {wd} on hand-labelled segments [TBM]. Slide boundaries may be hard to beat, and if so this will be reported.')
c.h3('Language Strategy and the Translation Experiment (B*)')
c.para('The team proposed understanding both languages through a shared representation, and possibly translating Arabic to English before processing. A shared space is useful, and multilingual encoders already provide one {bge,me5,labse}. Two points limit the idea. Unicode code points identify characters, not meaning, so the useful numeric representation is a learned embedding. Translating first may also hide dialect, code-switched terms and the very recognition errors being repaired. Whether translating to English helps some tasks is reported in the literature {etx} but is unknown for Arabic–English lecture question answering with a small local model, so it is treated as a measured experiment (B*) and not as a design assumption.')
c.para('B* uses the same questions in Arabic and English phrasings. For retrieval it compares R1 (a native multilingual embedding), R2 (translate Arabic sentences to English, then embed) and R3 (R1 on corrected text), by recall@k and MRR. For answers it compares Q1 (answer directly in the question language), Q2 (translate question and sources to English, answer, return to Arabic) and Q3 (answer in English, then translate), by correctness and citation precision. Translation tools (NLLB-200 distilled or a quantised local LLM) are checked at installation time. Translation is adopted only if it beats the native route by a pre-set margin on a paired test within the latency budget. With 60–100 questions only large differences (roughly 15–20 points) are detectable; smaller differences are “inconclusive”, not “no effect”, and the 20–30 pilot questions serve only to debug the protocol.')
c.h3('Planner and Skill-Gap Components')
c.para('The academic planner is plain Python rules over the study-plan tables (prerequisites, credit limits, offering terms), tested against a hand-written truth table; it proves correctness only on the listed cases. The skill gap is a set difference between the skills of a career path (from ESCO and O*NET) and the skills inferred for the student, computed in SQL and checked against hand-made sets. The tutor answers only from retrieved sentences, cites sentence identifiers and suppresses claims without a source {rag}.')
c.para('The correcting model is a quantised 3–8B instruction-tuned model served locally that fits in 6 GB; candidates are tested for Arabic before one is chosen. Functional requirements are lecture upload, a cited summary, question answering, a what-if plan and a skill-gap view. Non-functional requirements are correct right-to-left layout, a citation on every generated claim, offline operation on the laptop, and an acceptable latency for a ten-minute clip [TBM].')

# ---- Tools ----
c = Cursor(H[89]._p)
c.para('The implementation uses Python 3.11 (newer interpreters may lack wheels for the speech and OCR libraries), faster-whisper, FFmpeg, PySceneDetect, EasyOCR (Arabic and English) or Tesseract, sentence-transformers, jiwer, FastAPI, PostgreSQL with pgvector, Next.js, Docker Compose and pytest. Seeds are fixed, model revisions are pinned, a lock file records package versions, and each milestone is tagged in Git. The pilot environment is recreated by a documented install script in the project repository.')
c.para('Known risks and fallbacks are listed in Table 10.')
c.table(10, 'Risks and fallbacks', [
 ['Risk','Fallback'],
 ['Whisper medium too slow','Use the small model; run a larger model on CPU for the gold clip only'],
 ['Poor Arabic slide OCR','Use the PPTX/PDF text layer'],
 ['LLM weak in Arabic','Correct English-term spans only; leave Arabic text raw'],
 ['Too few tier-1 edits for H2','Widen the annotated span; report counts only'],
 ['Correction shows no gain','Report it as a finding; the contribution is then the gate, the audit and the protocol'],
 ['Lecturer consent refused','Use a lecture recorded by the team'],
 ['Supervisor rejects the lecture-correction question','Make cited-answer faithfulness the core question'],
], [3600, 5760])

# ---------- REFERENCES ----------
refs_anchor = H[91]._p
# remove sample refs and guidance
for i in range(92, 101): delete(H[i])
cur = Cursor(refs_anchor)
cur.para('[Numbering below covers the references cited in Chapter 3 only, in order of first citation. When the chapters are merged, renumber all references in order of first citation across the whole report.]', style=None)
for n, k in enumerate(ORDER, 1):
    p = new_p('Reference'); add_runs(p, f'[{n}]  ' + REFS[k]); cur.put(p)
if 'crisp' in ORDER:
    pass

D.save(OUT)
print('saved', OUT, 'refs', len(ORDER))
