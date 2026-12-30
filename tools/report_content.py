# Content of the rewritten GP1 report. Markers: {c:key,key} citation, {T:key} table number, {F:key} figure number, __x__ italic.
TITLE = 'Murshidi-AI: Bridging the Gap Between Academia and Real World'
ABSTRACT = ('Graduates of computing programs often find that what they studied in lecture slides is far from the problems companies ask them to solve. '
 'Students bridge this gap on their own, by combining course material, interactive demonstrations, online practice platforms and career resources that are not connected to one another or to their study plan. '
 'This report presents Murshidi-AI, a bilingual (Arabic and English) web platform for computing students at Amman Arab University that turns each topic a student has just studied into a three-stage loop. '
 'In the first stage the student names the course and slide range and the platform identifies the concepts covered. '
 'In the second stage the student works in a chat-style simulation lab where parameters can be changed and their effect observed immediately. '
 'In the third stage the student solves a company-style task on the same lab, graded by fixed criteria, and the result is recorded as evidence in a skill ledger that feeds a career pathfinder. '
 'Academic planning, with its prerequisite checks and what-if simulation, is kept as a deterministic module that no generative model can modify. '
 'The report covers the problem definition, a review of related work and the methodology; implementation and evaluation with students are reported in Graduation Project 2.')
KEYWORDS = 'Keywords: interactive simulation; active learning; skill-gap analysis; academic advising; Arabic educational technology'

REFS = {
 'freeman': 'S. Freeman, S. L. Eddy, M. McDonough, M. K. Smith, N. Okoroafor, H. Jordt, and M. P. Wenderoth, "Active learning increases student performance in science, engineering, and mathematics," __Proc. Natl. Acad. Sci. USA__, vol. 111, no. 23, pp. 8410-8415, 2014.',
 'icap': 'M. T. H. Chi and R. Wylie, "The ICAP framework: Linking cognitive engagement to active learning outcomes," __Educ. Psychol.__, vol. 49, no. 4, pp. 219-243, 2014.',
 'kaggle': 'Kaggle, "Kaggle: Your machine learning and data science community." [Online]. Available: https://www.kaggle.com',
 'smilkov': 'D. Smilkov, S. Carter, D. Sculley, F. B. Viegas, and M. Wattenberg, "Direct-manipulation visualization of deep networks," arXiv:1708.03788, 2017.',
 'cnnexp': 'Z. J. Wang, R. Turko, O. Shaikh, H. Park, N. Das, F. Hohman, M. Kahng, and D. H. Chau, "CNN Explainer: Learning convolutional neural networks with interactive visualization," __IEEE Trans. Vis. Comput. Graphics__, 2020, doi: 10.1109/TVCG.2020.3030418.',
 'ji': 'Z. Ji, N. Lee, R. Frieske, T. Yu, D. Su, Y. Xu, E. Ishii, Y. J. Bang, A. Madotto, and P. Fung, "Survey of hallucination in natural language generation," __ACM Comput. Surv.__, vol. 55, no. 12, pp. 1-38, 2023, doi: 10.1145/3571730.',
 'crisp': 'P. Chapman, J. Clinton, R. Kerber, T. Khabaza, T. Reinartz, C. Shearer, and R. Wirth, "CRISP-DM 1.0: Step-by-step data mining guide," SPSS Inc., 2000.',
 'scrum': 'K. Schwaber and J. Sutherland, "The Scrum Guide," Nov. 2020. [Online]. Available: https://scrumguides.org',
 'phet': 'C. E. Wieman, W. K. Adams, and K. K. Perkins, "PhET: Simulations that enhance learning," __Science__, vol. 322, no. 5902, pp. 682-683, 2008.',
 'dejong': 'T. de Jong, M. C. Linn, and Z. C. Zacharia, "Physical and virtual laboratories in science and engineering education," __Science__, vol. 340, no. 6130, pp. 305-308, 2013.',
 'brinson': 'J. R. Brinson, "Learning outcome achievement in non-traditional (virtual and remote) versus traditional (hands-on) laboratories: A review of the empirical research," __Comput. Educ.__, vol. 87, pp. 218-237, 2015.',
 'poe': 'R. White and R. Gunstone, __Probing Understanding__. London, U.K.: Falmer Press, 1992.',
 'pbl': 'C. E. Hmelo-Silver, "Problem-based learning: What and how do students learn?," __Educ. Psychol. Rev.__, vol. 16, no. 3, pp. 235-266, 2004.',
 'wolf': 'T. Wolf et al., "Transformers: State-of-the-art natural language processing," in __Proc. Conf. Empirical Methods Natural Lang. Process.: Syst. Demonstrations (EMNLP)__, 2020, pp. 38-45.',
 'vanlehn': 'K. VanLehn, "The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems," __Educ. Psychol.__, vol. 46, no. 4, pp. 197-221, 2011.',
 'kasneci': 'E. Kasneci et al., "ChatGPT for good? On opportunities and challenges of large language models for education," __Learn. Individ. Differ.__, vol. 103, Art. no. 102274, 2023.',
 'bull': 'S. Bull and J. Kay, "Open learner models," in __Advances in Intelligent Tutoring Systems__, R. Nkambou, J. Bourdeau, and R. Mizoguchi, Eds. Berlin, Germany: Springer, 2010, pp. 301-322.',
 'heileman': 'G. L. Heileman, C. T. Abdallah, A. Slim, and M. Hickman, "Curricular analytics: A framework for quantifying the impact of curricular reforms and pedagogical innovations," arXiv:1811.09676, 2018.',
 'xu': 'Z. Xu, X. Li, Y. Huan, V. Minaya, and R. Yu, "From course to skill: Evaluating large language model performance in curricular analytics," in __Proc. 26th Int. Conf. Artif. Intell. Educ. (AIED 2025)__, Lecture Notes in Artificial Intelligence, vol. 15882. Cham, Switzerland: Springer, 2025, pp. 203-211, doi: 10.1007/978-3-031-98465-5_26.',
 'uniskill': 'N. Musazade, J. Mezei, and M. Zhang, "UniSkill: A dataset for matching university curricula to professional competencies," in __Proc. 15th Lang. Resour. Eval. Conf. (LREC 2026)__, May 2026, pp. 456-469.',
 'esco': 'European Commission, "ESCO: European skills, competences, qualifications and occupations," dataset, CC BY 4.0. [Online]. Available: https://esco.ec.europa.eu',
 'onet': 'National Center for O*NET Development, "O*NET database," dataset, CC BY 4.0. [Online]. Available: https://www.onetcenter.org',
 'wcag': 'World Wide Web Consortium (W3C), "Web Content Accessibility Guidelines (WCAG) 2.2," W3C Recommendation, Oct. 5, 2023. [Online]. Available: https://www.w3.org/TR/WCAG22/',
 'hundhausen': 'C. D. Hundhausen, S. A. Douglas, and J. T. Stasko, "A meta-study of algorithm visualization effectiveness," __J. Vis. Lang. Comput.__, vol. 13, no. 3, pp. 259-290, 2002.',
 'sorva': 'J. Sorva, V. Karavirta, and L. Malmi, "A review of generic program visualization systems for introductory programming education," __ACM Trans. Comput. Educ.__, vol. 13, no. 4, Art. no. 15, 2013.',
 'verbert': 'K. Verbert, E. Duval, J. Klerkx, S. Govaerts, and J. L. Santos, "Learning analytics dashboard applications," __Am. Behav. Sci.__, vol. 57, no. 10, pp. 1500-1509, 2013.',
 'peffers': 'K. Peffers, T. Tuunanen, M. A. Rothenberger, and S. Chatterjee, "A design science research methodology for information systems research," __J. Manag. Inf. Syst.__, vol. 24, no. 3, pp. 45-77, 2007-2008.',
 'wef': 'World Economic Forum, "The Future of Jobs Report 2023," Geneva, Switzerland, 2023. [Online]. Available: https://www.weforum.org/reports/the-future-of-jobs-report-2023',
 'sus': 'J. Brooke, "SUS: A quick and dirty usability scale," in __Usability Evaluation in Industry__, P. W. Jordan, B. Thomas, B. A. Weerdmeester, and A. L. McClelland, Eds. London, U.K.: Taylor and Francis, 1996.',
}

ABBR = [('AAU','Amman Arab University'),('AI','Artificial intelligence'),('CNN','Convolutional neural network'),('CRISP-DM','Cross-Industry Standard Process for Data Mining'),
 ('ESCO','European Skills, Competences, Qualifications and Occupations'),('GP1 / GP2','Graduation Project 1 / Graduation Project 2'),('ICAP','Interactive, Constructive, Active, Passive (engagement framework)'),
 ('IT','Information technology'),('LLM','Large language model'),('O*NET','Occupational Information Network'),('PBL','Problem-based learning'),('POE','Predict, observe, explain'),
 ('RNN','Recurrent neural network'),('RQ','Research question'),('RTL','Right-to-left'),('SUS','System Usability Scale'),('TF-IDF','Term frequency, inverse document frequency'),
 ('V1 / V2','Version 1 / Version 2 of the platform'),('WCAG','Web Content Accessibility Guidelines')]

# ---- body: list of (kind, payload)
B = []
def h1(t): B.append(('h1', t))
def h2(t): B.append(('h2', t))
def h3(t): B.append(('h3', t))
def p(t): B.append(('p', t))
def bl(t): B.append(('bl', t))
def table(key, caption, widths, rows): B.append(('table', (key, caption, widths, rows)))
def fig(key, caption, path, width_cm): B.append(('fig', (key, caption, path, width_cm)))

# ===================== CHAPTER 1
h1('INTRODUCTION')
h2('Overview and Background')
p('Computing and artificial intelligence programs teach a large body of concepts, such as distributed storage, neural networks, convolution, sequence models and text representation, mostly through lecture slides and short exercises. Students graduate knowing the vocabulary of these topics, yet employers describe work as problems: a service that must survive the loss of a machine, a model that overfits a small data set, a support queue that must be routed automatically. The distance between a studied topic and such a problem is what we call the gap between academia and the real world.')
p('Murshidi-AI is our response. It is a bilingual (Arabic and English) web platform for computing students at Amman Arab University (AAU). The interface is written right to left in Arabic while technical terms stay in Latin script, as they do in the slides students already use. The platform has two parts that we deliberately keep apart. The first is academic advising, a rule-based module that checks prerequisites and answers what-if questions about a study plan. The second is a learning loop that starts from what the student studied today and ends with recorded evidence of a skill.')
p('The project sits between three established areas: interactive learning environments, practice on realistic problems, and skill-based career guidance. Each is well developed on its own. What a student usually lacks is a path that connects them and starts from the course they are actually taking. The primary users are undergraduate students in computing programs; lecturers and academic advisors are secondary stakeholders who benefit from a transparent record of what students practised.')
h2('Problem Statement')
p('Students in computing programs face three connected problems. First, study is largely passive. Slides explain how a method works, but they rarely let the student change a setting and watch the consequence, which is how intuition about overfitting, failover or filtering is built {c:freeman,icap}. Second, practice is disconnected from the course. Interactive demonstrations exist for individual topics {c:smilkov,cnnexp} and practice platforms offer realistic problems {c:kaggle}, but none of them knows which course the student is taking, which slides were covered this week, or how the topic fits the study plan. Third, career guidance rests on self-reported skills: a student can read the skills a job requires, but nothing records which of them have actually been demonstrated. The need is not local: employer surveys consistently rank analytical thinking and data skills among the capabilities that organisations most want to train {c:wef}.')
p('A tempting shortcut is a general-purpose chat assistant that answers every question. Such assistants mix generated text with institutional rules, and generated text can be fluent yet wrong {c:ji}. A wrong answer about a prerequisite has real consequences for a student\'s registration, so exact rules must not depend on generation.')
p('The problem addressed by this project is therefore: how can a computing student at AAU move, within one platform, from a topic studied in class to hands-on experimentation, to a realistic company-style problem, and to a recorded, evidence-based view of career readiness, without relying on generative text for rules that must be exact?')
h2('Proposed Solution')
p('{F:loop} summarises the solution. In Stage 1 the student names the course and slide range, and a rule-based classifier maps it to a small set of concepts that the student confirms. In Stage 2 the platform opens a simulation lab in a chat-style shell: the student predicts an outcome, changes parameters of a simulator and observes the effect immediately. In Stage 3 the student solves a company-style task on the same lab, graded by fixed criteria. The graded result is stored as evidence in a skill ledger, and the Career Pathfinder reads the ledger to show readiness for a career path, marking skills that were never assessed as unassessed instead of guessing. Academic advising continues to run as an independent deterministic module. Version 1 serves students of IT programs; other majors are added later through data.')
fig('loop', 'Learning loop of Murshidi-AI for one studied topic', 'report/figures/fig1_loop.png', 15.8)
h2('Project Objectives and Research Questions')
p('The project has five objectives. {T:obj} maps each of them to its deliverable and to the project in which it is assessed.')
table('obj', 'Project objectives, deliverables and where they are assessed', [1150, 4000, 2650, 1560], [
 ['Objective', 'Deliverable', 'Evidence', 'Assessed in'],
 ['O1', 'Deterministic academic advising: plan statistics, prerequisite checks, what-if simulation', 'Reference cases written from the study plan', 'GP1 design, GP2 test'],
 ['O2', 'Topic intake: catalogue of topics and rule-based classification of a course and slide range', 'Labelled topic phrases checked by reviewers', 'GP2'],
 ['O3', 'Six simulation labs in a chat-style shell, covering distributed storage, neural networks, convolution, recurrent networks, text representation and decision trees', 'Reference runs and student concept probes', 'GP2'],
 ['O4', 'Company-style task engine with fixed grading criteria and a justification step', 'Task completion and rubric ratings', 'GP2'],
 ['O5', 'Skill ledger and Career Pathfinder driven by evidence, with interest-based personalisation', 'Student survey and ledger review', 'GP2'],
])
p('Three research questions guide the work:')
bl('RQ1: How can a topic named by a student through a course and a slide range be mapped to the simulation lab that teaches it, using only transparent rules?')
bl('RQ2: Does working through a simulation lab and then a company-style task help students understand and apply a topic better than studying the slides alone?')
bl('RQ3: Does an evidence-based skill ledger give students a clearer and more trustworthy picture of their readiness for a career path than a self-assessed list of skills?')
p('RQ1 concerns the design and is examined through internal verification. RQ2 and RQ3 need students and are answered in Graduation Project 2 (GP2). No measured results are reported in this document.')
h2('Research Strategy (Framework)')
p('We follow an adapted version of the Cross-Industry Standard Process for Data Mining (CRISP-DM) {c:crisp}, organised in short build cycles in the spirit of Scrum {c:scrum}. CRISP-DM was written for data mining, but its phases transfer directly to a learning platform whose data are course content, simulator models and task scenarios: understand the need, understand and prepare the content, build, verify and evaluate. The short cycles let one part, such as a single lab, be built and checked before the next begins. Chapter 3 describes the process in detail.')
h2('Scope and Boundaries')
p('Graduation Project 1 (GP1) covers the Introduction, Related Work and Methodology together with the system design they describe. GP2 covers implementation, evaluation with students, results and conclusions. Version 1 is limited to students of IT programs (artificial intelligence, data science, computer science and related majors). Its content is a catalogue of topics from selected courses, six simulation labs, and company-style tasks built on synthetic data and fictional companies. Extending the platform to other majors, server-side persistence and optional language-model narration belong to Version 2.')
p('The platform does not perform official registration or graduation-eligibility checks, does not process lecture recordings, does not call external services during a demonstration, and does not claim partnerships with companies or with the platforms whose workflows inspire the tasks.')
h2('Project Outline')
p('Chapter 2 reviews related work and states the gap this project addresses. Chapter 3 describes the methodology: the process, the design of the system and of each stage of the learning loop, and the plan for verification and evaluation. Results and conclusions follow in GP2.')

# ===================== CHAPTER 2
h1('LITERATURE REVIEW')
h2('Overview')
p('This chapter reviews the work that surrounds the platform. Following the structure of the learning loop, it covers five strands: evidence on active learning and interactive simulation; interactive visualisation tools for artificial intelligence topics; prediction-based and problem-based pedagogy; tutoring systems and language-model assistants; and learner models, curricular analytics and skill taxonomies. A comparison table and a gap analysis close the chapter.')
h2('Related Work')
h3('Active Learning and Interactive Simulation')
p('The evidence that active learning outperforms lecture-only teaching is broad. A meta-analysis of undergraduate courses in science, engineering and mathematics found that examination performance improved and failure rates dropped when courses used active learning instead of traditional lecturing {c:freeman}. Chi and Wylie explain why with the ICAP framework, which distinguishes passive, active, constructive and interactive engagement and predicts that learning grows as students move from receiving material towards generating and discussing it {c:icap}.')
p('Interactive simulations are a practical way to make that move. The PhET project reported that students cannot make sense of a simulation by watching it and must interact with it, which is why its simulations are built for direct manipulation {c:phet}. Reviews of virtual and physical laboratories conclude that each has strengths and recommend combining them {c:dejong}, and a review of empirical comparisons found that most studies reported learning outcomes from virtual or remote laboratories to be equal to or better than those from hands-on laboratories {c:brinson}. Work on algorithm and program visualisation adds an important caveat: what matters is how students engage with a visualisation, not only what it shows {c:hundhausen}, and reviews of visualisation systems for programming education point towards more interactive engagement {c:sorva}. These findings justify our choice of simulation as the central learning activity, and our insistence that the student predicts and manipulates instead of only watching. They come mostly from the physical sciences, however, and they do not tell a computing student which simulation matches the slides studied today.')
h3('Interactive Visualisation Tools for AI Topics')
p('Several tools already make machine-learning concepts tangible. TensorFlow Playground lets learners train a small neural network in the browser and change its structure and settings by direct manipulation, without writing code, so that they build intuition about how networks behave {c:smilkov}. CNN Explainer does the same for convolutional networks, presenting their layers and the operations inside them interactively for non-experts {c:cnnexp}. These tools are well designed and freely available, and we do not try to replace them. Each covers a single topic and stands alone: it does not know which course a student is enrolled in, which slides were taught, how the topic fits the study plan or what the student should do next. They also stop at understanding. There is no step in which the learner applies the concept to a realistic problem, and nothing is recorded.')
h3('Prediction-Based and Problem-Based Learning')
p('Predict-observe-explain, introduced by White and Gunstone, asks students to state a prediction and the reason for it, observe what actually happens and reconcile the difference {c:poe}. It suits simulations because the observation is immediate and repeatable, and it exposes misconceptions that passive reading hides. Problem-based learning goes a step further by using realistic, loosely structured problems and has been associated with flexible knowledge and problem-solving strategies {c:pbl}.')
p('Computing students can already find realistic problems on public practice platforms. Kaggle hosts data-science problems and data sets {c:kaggle}, and the Hugging Face ecosystem provides the open model libraries and data sets used throughout natural-language processing {c:wolf}. These platforms are valuable, but they assume that the learner already knows which concept to practise and they are not connected to a course. We therefore borrow only the style of such problems: our tasks follow their workflows on synthetic data and fictional companies, so no external service or partnership is required.')
h3('Tutoring Systems and Language-Model Assistants')
p('Intelligent tutoring systems that give feedback at the level of individual solution steps have been found to come close to the effectiveness of human tutors {c:vanlehn}, which supports giving students immediate, specific feedback inside a lab. Large language models promise a more flexible tutor. A widely cited position paper lists real opportunities for education, such as generating content and personalising support, but stresses bias, the need for human oversight and the need to teach students to check answers critically {c:kasneci}. A central risk is hallucination: generation can produce fluent text that is not faithful to any source {c:ji}.')
p('For a platform that advises students on prerequisites and records evidence of skills, that risk is not acceptable. This is why Murshidi-AI keeps advising and grading deterministic and uses the chat-style shell as an interface with a closed set of intents and templated narration in Version 1. Any language-model contribution is reserved for Version 2 and restricted to structured proposals that must pass the same validators as hand-written content.')
h3('Learner Models, Curricular Analytics and Skill Taxonomies')
p('A learner model that is visible to the student is called an open learner model, and Bull and Kay describe the purposes such models serve, including promoting reflection and planning {c:bull}. Our skill ledger is such a model, with the added rule that a level is shown only where evidence exists. Learning-analytics dashboards show learners and teachers the traces of their activity {c:verbert}; the ledger is a small dashboard of this kind whose traces are graded work. On the curriculum side, curricular analytics treats a study plan as a graph of courses and prerequisites and quantifies how its structure delays or blocks students {c:heileman}, which supports implementing advising as exact graph rules instead of generated text.')
p('Recent work links courses to skills. One study evaluates how well large language models map course content to skills in curricular analytics {c:xu}, and a data set matches university curricula to professional competencies {c:uniskill}. Occupational taxonomies provide the vocabulary for such links: ESCO {c:esco} and O*NET {c:onet} are open descriptions of occupations and the skills they require, and we use them as a reference when defining career paths. Finally, because the interface is right to left, we follow the Web Content Accessibility Guidelines {c:wcag} for contrast, labelling and keyboard operation.')
h3('Comparison of Approaches')
p('{T:cmp} compares the strands with the proposed platform. The last column states what each strand does not provide for the purpose of this project.')
table('cmp', 'Comparison of related approaches with the proposed platform', [1500, 2200, 2800, 2860], [
 ['Approach', 'Representative work', 'What it contributes', 'What it does not provide here'],
 ['Active-learning evidence', '{c:freeman,icap,hundhausen}', 'Justifies hands-on engagement', 'No tool and no mapping to course topics'],
 ['Science simulations and virtual laboratories', 'PhET {c:phet}; {c:dejong,brinson}', 'Direct manipulation; outcomes comparable to hands-on work', 'Physical-science focus; not tied to computing courses'],
 ['AI visualisation tools', 'TensorFlow Playground {c:smilkov}; CNN Explainer {c:cnnexp}', 'Interactive understanding of one model family', 'One topic each; no course link, task or record'],
 ['Pedagogical methods', 'Predict-observe-explain {c:poe}; problem-based learning {c:pbl}', 'Structure for prediction and realistic problems', 'Methods only; no platform'],
 ['Practice platforms', 'Kaggle {c:kaggle}; Hugging Face {c:wolf}', 'Realistic problems, data sets and open models', 'Not tied to a course or slides; no evidence record'],
 ['Tutors and language-model assistants', '{c:vanlehn,kasneci,ji}', 'Immediate feedback; flexible dialogue', 'Generated text is unsuitable for exact rules and grading'],
 ['Learner models and curricular analytics', '{c:bull,verbert,heileman,xu,uniskill}', 'Visible learner model; plan as a graph; course-to-skill links', 'No hands-on activity that produces the evidence'],
 ['Murshidi-AI (proposed)', 'This report', 'Course-linked loop: topic, lab, task, ledger, career path', 'To be evaluated with students in GP2'],
])
h3('Challenges and Limitations in Related Work')
p('The literature has four limitations that matter here. Much of the evidence on simulations comes from the physical sciences and from other student populations, so it supports the approach without proving its effect for computing students at AAU. Visualisation tools are rarely examined for how they fit into a course. Language-model tutors raise reliability concerns that are unresolved for rule-bound tasks such as advising. Finally, most of the tools we reviewed are designed for English-language interfaces.')
h3('Critical Evaluation and Gap Analysis')
p('Taken together, the literature supports each building block of our approach separately: active engagement improves learning, simulations are effective, prediction and realistic problems deepen understanding, step-level feedback helps, and open learner models and skill taxonomies make progress visible. In the sources we reviewed we did not find a system that joins these blocks into one loop which starts from the slides a student has just studied in a named course, provides a matching simulation, follows it immediately with a company-style task, records graded evidence of skills, serves Arabic-speaking computing students in their own interface and technical vocabulary, and keeps institutional rules outside generative text.')
p('Murshidi-AI is positioned in this gap. Its contribution is integration and alignment with the curriculum, not a new simulator or a new learning theory. We therefore claim no novelty for the individual labs, which re-implement well-known demonstrations, and we will report in GP2 whether the integration helps students.')
h2('Summary')
p('The literature gives strong support for active, simulation-based and problem-based learning, and for visible, evidence-based learner models, while warning against unconstrained generated text in settings that need exact answers. It also shows that these elements are usually offered as separate tools. The methodology in Chapter 3 therefore concentrates on connecting them in one loop tied to the student\'s course.')

# ===================== CHAPTER 3
h1('METHODOLOGY')
h2('Overview')
p('This chapter explains how we will carry out the project. It describes the process we follow (Section 3.2), the content and data the platform relies on (Section 3.3), the design of the system and of each stage of the learning loop (Section 3.4), the plan for verification and evaluation (Section 3.5) and the main risks (Section 3.6). The methodology addresses the research questions of Chapter 1: the process and design answer RQ1, and the evaluation plan prepares RQ2 and RQ3. No measurements appear in this report; they belong to GP2.')
h2('Methodology Process (CRISP-DM Adapted)')
p('We considered three ways of organising the work. A plain sequential plan was rejected because content and simulators need repeated adjustment after review. A pure Scrum approach {c:scrum} gives a good rhythm but has no explicit place for understanding the learners and the content before building. CRISP-DM {c:crisp} supplies exactly those steps, so we use its phases, adapted to a learning platform, inside short build cycles of fixed length. This also matches the logic of design science research, in which an artefact is designed, demonstrated and evaluated against the problem it addresses {c:peffers}. {F:process} shows the process.')
fig('process', 'Phases of the adopted methodology', 'report/figures/fig3_process.png', 15.8)
p('In the first phase we study the study plan, the course outlines and the gap described in Chapter 1 to decide which topics and skills Version 1 must cover. In the second phase we identify, for every chosen topic, the concepts, the slides in which they are taught and the parameters that change the behaviour of the underlying method, and we select the open taxonomies that supply career paths. In the third phase topics, concepts, tasks, scenarios and career paths are written as structured data and reviewed by the team and the supervisor. In the fourth phase each simulator and the grader are specified before they are implemented: parameters and their ranges, outputs, explanations and reference cases. In the fifth phase every simulator is checked against reference cases computed independently and the interface is checked against accessibility guidelines. The last phase evaluates understanding, usability and perceived readiness with students. {T:phases} shows how the phases are divided between the two graduation projects.')
table('phases', 'Phase content in Graduation Project 1 and Graduation Project 2', [2300, 3500, 3560], [
 ['Phase', 'Graduation Project 1', 'Graduation Project 2'],
 ['Understand learning needs', 'Gap analysis, objectives and requirements', 'Revisit requirements with student feedback'],
 ['Understand content and data', 'Topic and concept list, data sources', 'Extend the catalogue to further courses'],
 ['Prepare content', 'Structure of units, tasks and career paths; sample units', 'Complete catalogue, task scenarios and career data'],
 ['Design and build', 'Architecture, specifications, prototype pages for advising', 'Implement the labs, grader, ledger and Pathfinder'],
 ['Verify', 'Review of specifications by team and supervisor', 'Reference cases, interface and accessibility checks'],
 ['Evaluate', 'Evaluation plan and instruments', 'Study with students and analysis'],
])
h2('Content and Data Sources')
p('The platform uses no personal data and no lecture recordings. Its content comes from five sources.')
bl('Study plan and course outlines: course codes, names, credits and prerequisites. The prototype uses sample data; the real plan is entered by the team with the consent of the faculty.')
bl('Slide ranges: the student types the course and range. The platform stores no slide content, so no copyrighted material is held.')
bl('Synthetic data: point clouds, images, sentences, ticket texts and customer-like tables generated by seeded procedures, so every run is repeatable and no real data are exposed.')
bl('Open occupational taxonomies: ESCO {c:esco} and O*NET {c:onet} supply names and descriptions of skills and occupations, and their licences allow reuse with attribution.')
bl('Interaction records: predictions, parameter changes and task submissions. In Version 1 they are stored on the student\'s device and are used for evaluation only with the student\'s consent.')
h2('System Design')
h3('Architecture and Separation Principle')
p('{F:arch} shows the layered architecture. A right-to-left single-page web application presents five engines: the advising engine, the topic classifier, the lab engine, the task grader and the skill ledger with its career path data. Version 1 runs entirely in the browser so that a demonstration needs neither a server nor a network. Version 2 adds a service with a database for persistence and embedding-based classification.')
fig('arch', 'Layered architecture of Murshidi-AI', 'report/figures/fig2_architecture.png', 15.8)
p('One principle governs the design: academic rules, grading and evidence records are produced by deterministic functions of their inputs, and generated text never writes to them. Every explanation shown to the student names the rule or the run that produced it. This is the technical answer to the reliability concern raised in Chapter 2.')
h3('Stage 1: Topic Intake and Classification')
p('The student enters a course and a slide range, for example the course and slides covered in a week, or picks a unit from a catalogue. The catalogue links each unit to concepts in a small taxonomy and to the lab that teaches them. A rule-based classifier compares the words of the entry with concept names, aliases and typical phrases, resolves the course and range, and proposes concepts with a visible reason. When the match is weak, the platform asks the student to choose among candidates instead of guessing. The student always confirms the result before a lab opens. Rules were chosen over a trained model for Version 1 because the catalogue is small, every decision can be explained, and no training data exist yet.')
h3('Stage 2: Simulation Lab')
p('Each lab is a pre-built simulator with declared parameters, ranges and outputs, opened inside a chat-style shell. The shell shows a conversation thread, a control panel and charts. It accepts only a closed set of intents, such as changing a parameter, stopping a node, resetting or asking for an explanation, and answers with narration written in advance for each rule. Pre-built simulators were chosen instead of code generated on demand because they cannot crash a demonstration or run unreviewed code. Every lab follows the interaction cycle in {F:cycle}, which applies predict-observe-explain {c:poe}: the student predicts, changes a parameter, observes the result and reads which rule explains it. All randomness is seeded, so a run can be repeated exactly. {T:labs} lists the six labs.')
fig('cycle', 'Interaction cycle inside a simulation lab', 'report/figures/fig4_lab_cycle.png', 15.8)
table('labs', 'Simulation labs, student controls and observable outputs', [1700, 2150, 2850, 2660], [
 ['Lab', 'Topic', 'Student controls', 'Observable output'],
 ['Cluster failover', 'Replication, sharding, consistency', 'Stop a node; replication, consistency level, shard count', 'Which replicas serve requests, rebalancing, latency and availability'],
 ['Neural network playground', 'Multilayer networks, overfitting', 'Layers and neurons, activation, learning rate, regularisation, edit one weight', 'Decision boundary, per-neuron activations, training and validation loss'],
 ['Convolution workbench', 'Filters and feature maps in CNNs', 'Kernel values, stride, padding, pooling, noise', 'Feature map and the products behind a chosen pixel'],
 ['Hidden-state lab', 'Recurrent networks, vanishing gradients', 'Sentence, recurrent weight scale, cell type', 'Hidden-state heat map and influence of earlier words'],
 ['Text understanding lab', 'Tokenisation, weighting, similarity', 'Tokenizer, weighting, Arabic normalisation', 'Tokens and similarity ranking with per-term contributions'],
 ['Decision-boundary lab', 'Trees, regression, overfitting', 'Depth, noise, minimum leaf size, data set', 'Training versus validation behaviour and boundary'],
])
h3('Stage 3: Company-Style Tasks')
p('A task is data, not code: a short brief from a fictional company, a pointer to a lab with some settings locked, hidden evaluation scenarios, pass or fail criteria expressed over lab metrics, and a form in which the student justifies the choice. The student works in the same shell, submits, and receives criterion-by-criterion feedback. Tasks follow the workflow of public practice platforms, for example a customer-churn problem with imbalanced classes, but use synthetic data and fictional companies, so no external service is called and no partnership is implied. Because criteria refer to metric names and not to a particular simulator, the same grader serves every lab. Tasks are ranked for a student by the match with the concepts just studied, the chosen interest and the skills not yet evidenced.')
h3('Skill Ledger and Career Pathfinder')
p('The ledger holds one evidence record for each graded probe or task, linked to a skill name. A skill shows a level only when evidence exists; otherwise it is shown as unassessed. The Career Pathfinder reads the ledger against career paths defined as data and inspired by ESCO {c:esco} and O*NET {c:onet}, and shows readiness together with how many skills of the path have been assessed, so that incomplete evidence is visible and not hidden inside a single score. This design follows the idea of an open learner model {c:bull} and replaces a self-assessed list of skills with recorded practice.')
h3('Personalisation and Extension to Other Majors')
p('On first use the student selects an IT interest, such as artificial intelligence, data engineering, computer vision, natural-language processing or cloud systems. The interest changes only the order in which labs and tasks are offered and which career paths are highlighted; it never hides content. Interests, concepts, labs, tasks and career paths are all data with identifiers, so adding another major in Version 2 means adding data and a lab where needed, not rewriting the engines.')
h3('Technology and Reproducibility')
p('The interface uses React and TypeScript built with Vite, with an Arabic right-to-left layout and Latin technical terms. The planned Version 2 service uses FastAPI with PostgreSQL and the pgvector extension. The work is kept in a version-controlled repository, content is stored as reviewed data files, randomness is seeded, and each build runs a self-check of the reference cases before it is accepted. No new third-party packages are needed for Version 1, which keeps the demonstration lightweight and easy to reproduce.')
h2('Validation and Evaluation Plan')
h3('Internal Verification')
p('Before any student sees the platform, we verify it in three ways. Each simulator and the grader are checked against reference cases whose expected behaviour is derived independently of the implementation. The classifier is checked against topic phrases written by the team and by reviewers who did not write the rules. The interface is reviewed against the accessibility guidelines {c:wcag}, including contrast, labelling and keyboard use in the right-to-left layout.')
h3('Evaluation with Students')
p('In GP2 we will invite students of the target programs to use the platform on topics from their courses. {T:eval} lists what each research question needs. Participation will be voluntary and anonymous, will not affect grades, and will take place after the faculty approves the study. Results will be reported as indicative where the number of participants is small.')
table('eval', 'Evaluation plan', [2300, 3500, 3560], [
 ['Question', 'Evidence collected', 'Instrument'],
 ['RQ1: topic mapping', 'Whether the proposed concepts and lab match the intended topic', 'Labelled topic phrases reviewed by lecturers'],
 ['RQ2: understanding', 'Change in answers to concept questions after using a lab, compared with studying the slides only', 'Concept probes before and after; comparison group'],
 ['RQ2: application', 'Whether the student completes the task and justifies the choice', 'Task records and a rating rubric'],
 ['Usability', 'Ease of use and clarity of the Arabic interface', 'System Usability Scale {c:sus} and observation notes'],
 ['RQ3: readiness view', 'Agreement and perceived usefulness compared with a self-assessed list', 'Short survey and review of the ledger'],
])
h2('Risks and Mitigation')
p('{T:risk} lists the main risks and how we address them.')
table('risk', 'Risks and responses', [3300, 6060], [
 ['Risk', 'Response'],
 ['The scope is larger than the time available', 'Build in priority order: advising and one complete loop first, further labs afterwards; the design stays valid if fewer labs are finished.'],
 ['A simplified simulator teaches a wrong idea', 'Each lab states its simplifications in its narration; reference cases and lecturer review before use.'],
 ['The classifier misreads an unfamiliar phrase', 'Visible reasons, a confirmation step and a request to choose when the match is weak.'],
 ['Generated text leaks into rules or grading', 'Separation principle enforced in the design and by validators on every content file.'],
 ['A small student sample gives weak evidence', 'Report findings as indicative and avoid claims beyond what the sample supports.'],
 ['A demonstration fails without a network', 'Everything runs in the browser with no external calls, and a recording is kept as backup.'],
])
h2('Summary')
p('The methodology adapts CRISP-DM to the construction of a learning platform and applies it in short build cycles. The design connects topic intake, simulation, company-style tasks and an evidence-based skill ledger in one loop while keeping advising and grading deterministic. Verification relies on independent reference cases, and the study with students that tests the research questions is planned for GP2.')
