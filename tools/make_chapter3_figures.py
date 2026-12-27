import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, FancyArrowPatch, Rectangle
plt.rcParams['font.family'] = 'DejaVu Sans'
BLUE=('#E3EBF8','#3B6FD4'); ORG=('#FBE6D6','#D9741F'); GRN=('#DDF0E4','#2E9E5B'); GRY=('#EDEDED','#6B6B6B'); WHT=('#FFFFFF','#6B6B6B')
TXT='#111111'; ARR='#555555'

def canvas(w, h):
    fig = plt.figure(figsize=(w, h), dpi=300, facecolor='white')
    ax = fig.add_axes([0.01, 0.01, 0.98, 0.98]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); global SCALE; SCALE=h*72/100; ax.axis('off')
    ax.add_patch(Rectangle((0,0),100,100, fc='white', ec='#9A9A9A', lw=0.8, zorder=0))
    return fig, ax

def box(ax, x, y, w, h, title, sub='', c=BLUE, fs=6.8, lw=1.0, bold=True, ls='-'):
    ax.add_patch(FancyBboxPatch((x,y), w, h, boxstyle='round,pad=0.0,rounding_size=1.2', fc=c[0], ec=c[1], lw=lw, ls=ls, zorder=2))
    if sub:
        ax.text(x+w/2, y+h-1.6*(4.0/SCALE)*2.2, title, ha='center', va='top', fontsize=fs, fontweight='bold' if bold else 'normal', color=TXT, zorder=3, linespacing=1.15)
        ax.text(x+w/2, y+h-1.6*(4.0/SCALE)*2.2-fs*1.35*(title.count(chr(10))+1)/SCALE, sub, ha='center', va='top', fontsize=fs-1.0, color=TXT, zorder=3, linespacing=1.25)
    else:
        ax.text(x+w/2, y+h/2, title, ha='center', va='center', fontsize=fs, fontweight='bold' if bold else 'normal', color=TXT, zorder=3, linespacing=1.2)

def arrow(ax, p, q, rad=0.0, col=ARR, lw=1.0, ls='-'):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=7, lw=lw, color=col, ls=ls, connectionstyle=f'arc3,rad={rad}', zorder=1))

def label(ax, x, y, s, fs=5.8, ha='center', col=TXT, it=False, bold=False):
    ax.text(x, y, s, ha=ha, va='center', fontsize=fs, color=col, style='italic' if it else 'normal', fontweight='bold' if bold else 'normal', zorder=4)

def diamond(ax,cx,cy,w,h,text,c=ORG,fs=6.2):
    ax.add_patch(Polygon([(cx,cy+h/2),(cx+w/2,cy),(cx,cy-h/2),(cx-w/2,cy)],closed=True,fc=c[0],ec=c[1],lw=1.2,zorder=2))
    ax.text(cx,cy,text,ha='center',va='center',fontsize=fs,color=TXT,zorder=3,linespacing=1.2)
# ---------- Figure 1 ----------
def fig1():
    W,H=6.5,3.6; fig,ax=canvas(W,H); T=100
    label(ax,50,95,'CRISP-DM (adapted) for the data and AI work, inside two-week software sprints',fs=7.4,bold=True)
    names=[('Business\nunderstanding','Objectives, RQs,\nsuccess criteria'),('Data\nunderstanding','Pilot lectures, EDA,\nstudy plan, ESCO'),('Data\npreparation','Normalisation, glossary,\nsegmenter, split'),
           ('Modelling','ASR, correction,\nretrieval, rules'),('Evaluation','Protocol, metrics,\nerror analysis'),('Deployment','docker compose\ndemo, user trial')]
    bw,bh,gap=14.0,26,2.6; x0=2.2; y=62
    xs=[x0+i*(bw+gap) for i in range(6)]
    for i,(t,sb) in enumerate(names):
        box(ax,xs[i],y,bw,bh,t,sb,BLUE,fs=6.4)
        if i<5: arrow(ax,(xs[i]+bw,y+bh/2),(xs[i+1],y+bh/2))
    arrow(ax,(xs[4]+bw/2,y),(xs[3]+bw/2,y),rad=-0.6)
    arrow(ax,(xs[4]+bw/2-3,y),(xs[2]+bw/2,y),rad=-0.45)
    label(ax,(xs[2]+xs[4])/2+bw/2,y-17,'if term error or harmful edits stay high, go back',fs=5.6,it=True)
    ys=33
    ax.add_patch(Rectangle((2.2,ys),xs[3]+bw*0.55-2.2,9,fc=BLUE[0],ec=BLUE[1],lw=0.8,zorder=1))
    ax.add_patch(Rectangle((xs[3]+bw*0.55,ys),98-(xs[3]+bw*0.55),9,fc='#F2F2F2',ec='#6B6B6B',lw=0.8,zorder=1))
    label(ax,(2.2+xs[3]+bw*0.55)/2,ys+4.5,'Graduation Project 1: design, pilot, protocol',fs=6.0,bold=True)
    label(ax,(xs[3]+bw*0.55+98)/2,ys+4.5,'Graduation Project 2: full runs',fs=6.0,bold=True)
    label(ax,2.5,25,'Software lifecycle (planner, API, worker, UI)',fs=6.4,ha='left',bold=True)
    sw=(95.6-5*1.2)/6
    for i in range(6): box(ax,2.2+i*(sw+1.2),11,sw,10,f'Sprint {i+1}','',GRY,fs=6.3,bold=False)
    label(ax,50,4.5,'Every experiment is one YAML record (model revision, seed, prompt hash, data manifest hash) appended to results.csv.',fs=5.5,it=True)
    fig.savefig('C:/GP-Lab/doc/fig1.png'); plt.close(fig)

# ---------- Figure 3 ----------
def fig3():
    W,H=6.5,3.9; fig,ax=canvas(W,H); T=100
    label(ax,50,96,'Lecture-processing pipeline (GPU worker); the research module is outlined in orange',fs=7.2,bold=True)
    bh=17
    box(ax,3,60,19,bh,'1 Poll job','jobs table,\nevery 5 s, outbound',BLUE)
    box(ax,30,60,19,bh,'2 FFmpeg','16 kHz mono audio,\nframes',BLUE)
    box(ax,60,72,34,15,'3 faster-whisper','words + probability, sampled alternatives',BLUE,fs=6.4)
    box(ax,60,51,34,15,'4 + 5 Slide text','scene detect, then PPTX/PDF text or OCR',BLUE,fs=6.4)
    arrow(ax,(22,68.5),(30,68.5)); arrow(ax,(49,70),(60,79.5)); arrow(ax,(49,67),(60,58.5))
    label(ax,54.5,86,'parallel',fs=5.6,it=True)
    ax.plot([94,97.5],[79.5,79.5],color=ARR,lw=1.0,zorder=1); ax.plot([97.5,97.5],[79.5,48],color=ARR,lw=1.0,zorder=1); ax.plot([97.5,91],[48,48],color=ARR,lw=1.0,zorder=1); arrow(ax,(91,48),(91,43.2))
    ax.plot([77,77],[51,44],color=ARR,lw=1.0,zorder=1); arrow(ax,(77,44),(77,43.2))
    box(ax,77,26,19,17,'6a Candidates','LLM proposals +\nglossary matches',ORG,lw=1.8)
    box(ax,52,26,19,17,'6b Evidence gate','apply / suggest /\nabstain, audited',ORG,lw=1.8)
    box(ax,27,26,19,17,'7 Segment + embed','topic segments of\nsentences, pgvector',BLUE,fs=6.2)
    box(ax,2,26,19,17,'8 Summary','LLM, every point\ncited',BLUE)
    arrow(ax,(77,34.5),(71,34.5)); arrow(ax,(52,34.5),(46,34.5)); arrow(ax,(27,34.5),(21,34.5))
    label(ax,73,47.2,'transcript + slide text meet',fs=5.4,it=True)
    box(ax,77,5,19,11,'edits table','',GRN,fs=6.2); box(ax,52,5,19,11,'sentences:\nraw + corrected','',GRN,fs=5.9); box(ax,27,5,19,11,'chunks +\nembeddings','',GRN,fs=5.9)
    for x in (86.5,61.5,36.5): arrow(ax,(x,26),(x,16),col='#2E9E5B')
    label(ax,11.5,10.5,'(second row reads\nright to left)',fs=5.4,it=True)
    fig.savefig('C:/GP-Lab/doc/fig3.png'); plt.close(fig)

# ---------- Figure 4 ----------
def fig4():
    W,H=6.5,4.6; fig,ax=canvas(W,H); T=100
    label(ax,50,96.5,'Evidence gate (step 6b): a change is applied only when independent evidence supports it',fs=7.0,bold=True)
    box(ax,33,82,34,8,'Sentence + neighbours + slide text','',BLUE,fs=5.9)
    diamond(ax,50,70,36,13,'Weak span?\n(low word probability, term written in\nArabic script, sampled decodes disagree)',fs=5.3)
    box(ax,3,66,22,8,'Keep raw text','',GRY,fs=6.2)
    arrow(ax,(50,82),(50,76.5)); arrow(ax,(32,70),(25,70)); label(ax,28.5,72,'no',fs=5.6)
    box(ax,36,49,28,10,'Candidates','LLM + glossary within distance tau',ORG,fs=5.9); arrow(ax,(50,63.5),(50,59)); label(ax,52.5,61.3,'yes',fs=5.6)
    diamond(ax,50,36,40,14,'T1 evidence? (term in slide window or\nadjacent slide, or repeated confidently\nin the lecture) and distance <= tau',fs=5.1)
    arrow(ax,(50,49),(50,43)); box(ax,77,32,20,8,'APPLY','',GRN,fs=6.6); arrow(ax,(70,36),(77,36)); label(ax,73.5,38,'yes',fs=5.6)
    diamond(ax,50,17,30,11,'Only in the global\nglossary? (T2)',fs=5.5); arrow(ax,(50,29),(50,22.5)); label(ax,52.8,25.8,'no',fs=5.6)
    box(ax,77,12,20,10,'SUGGEST only','shown as a hint',BLUE,fs=6.0); arrow(ax,(65,17),(77,17)); label(ax,71,19,'yes',fs=5.6)
    box(ax,3,12,22,10,'ABSTAIN','keep raw text',GRY,fs=6.0); arrow(ax,(35,17),(25,17)); label(ax,30,19,'no',fs=5.6)
    box(ax,22,2,56,6.5,'Every decision is written to the edits table (audit)','',GRN,fs=6.0)
    fig.savefig('C:/GP-Lab/doc/fig4.png'); plt.close(fig)

# ---------- Figure 5 ----------
def fig5():
    W,H=6.5,2.7; fig,ax=canvas(W,H); T=100
    label(ax,50,94,'Planned validation split (Project 2): by lecture and lecturer, never by sentence',fs=7.0,bold=True)
    lect=[('L1','dev'),('L2','dev'),('L3','dev'),('L4','test'),('L5','test'),('L6','test'),('L7','test'),('L8','test')]
    w=10.4; gap=1.6; x0=5.5; y=50
    for i,(n,sp) in enumerate(lect):
        box(ax,x0+i*(w+gap),y,w,14,n,'',BLUE if sp=='dev' else ORG,fs=7.0)
        label(ax,x0+i*(w+gap)+w/2,y-6,sp,fs=5.8,it=True)
    for g,(a,b) in {'A':(0,1),'B':(2,3),'C':(4,5),'D':(6,7)}.items():
        xa=x0+a*(w+gap); xb=x0+b*(w+gap)+w
        ax.plot([xa,xb],[y+19,y+19],color='#555555',lw=0.9); label(ax,(xa+xb)/2,y+24,f'lecturer {g}',fs=5.8)
    label(ax,50,y-17,'Lecturer D appears only in test (an unseen lecturer). Thresholds and prompts are tuned on dev lectures, then frozen.',fs=5.5,it=True)
    box(ax,5.5,3,52,13,"Glossary of lecture i: built from lecture i's own slides and course material",'',GRN,fs=5.5)
    box(ax,70,3,25,13,'Gold transcript of lecture i','',GRY,fs=5.6)
    ax.add_patch(FancyArrowPatch((70,9.5),(58.5,9.5),arrowstyle='-|>',mutation_scale=7,lw=1.2,color='#C0392B',zorder=1))
    ax.plot([62.5,66],[6.8,12.2],color='#C0392B',lw=1.6,zorder=5); ax.plot([62.5,66],[12.2,6.8],color='#C0392B',lw=1.6,zorder=5)
    label(ax,64,19,'never',fs=5.6,col='#C0392B',bold=True)
    fig.savefig('C:/GP-Lab/doc/fig5.png'); plt.close(fig)

fig1(); fig3(); fig4(); fig5(); print('ok')
