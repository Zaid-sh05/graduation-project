import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, FancyArrowPatch, Rectangle, Ellipse
plt.rcParams['font.family'] = 'DejaVu Sans'
INK='#1B1B1B'; EDGE='#5B6573'; ARR='#4A4A4A'
BLUE=('#E4ECF9','#3B6FD4'); ORG=('#FCE8D8','#D9741F'); GRN=('#DFF1E6','#2E9E5B'); GRY=('#EFEFEF','#7A7A7A'); WHT=('#FFFFFF','#7A7A7A')
OUT='C:/GP-Lab/doc/'

def canvas(DW,DH,w_in=6.5):
    fig=plt.figure(figsize=(w_in,w_in*DH/DW),dpi=300,facecolor='white')
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,DW); ax.set_ylim(0,DH); ax.axis('off')
    ax.add_patch(Rectangle((0.4,0.4),DW-0.8,DH-0.8,fc='white',ec='#B0B0B0',lw=0.8,zorder=0))
    return fig,ax
def box(ax,x,y,w,h,txt,c=BLUE,fs=7.5,bold=True,lw=1.1,ls='-',r=3):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',fc=c[0],ec=c[1],lw=lw,ls=ls,zorder=2))
    ax.text(x+w/2,y+h/2,txt,ha='center',va='center',fontsize=fs,fontweight='bold' if bold else 'normal',color=INK,zorder=3,linespacing=1.25)
def arrow(ax,p,q,lw=1.1,col=ARR,ls='-',rad=0):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=8,lw=lw,color=col,ls=ls,connectionstyle=f'arc3,rad={rad}',shrinkA=0,shrinkB=0,zorder=1))
def line(ax,pts,col=ARR,lw=1.1,ls='-'):
    ax.plot([p[0] for p in pts],[p[1] for p in pts],color=col,lw=lw,ls=ls,zorder=1,solid_capstyle='butt')
def elbow(ax,pts,col=ARR,lw=1.1,ls='-'):
    line(ax,pts[:-1],col,lw,ls); arrow(ax,pts[-2],pts[-1],lw,col,ls)
def txt(ax,x,y,s,fs=7,ha='center',col=INK,it=False,b=False):
    ax.text(x,y,s,ha=ha,va='center',fontsize=fs,color=col,style='italic' if it else 'normal',fontweight='bold' if b else 'normal',zorder=4)
def diamond(ax,cx,cy,w,h,s,c=ORG,fs=7.2):
    ax.add_patch(Polygon([(cx,cy+h/2),(cx+w/2,cy),(cx,cy-h/2),(cx-w/2,cy)],closed=True,fc=c[0],ec=c[1],lw=1.2,zorder=2))
    ax.text(cx,cy,s,ha='center',va='center',fontsize=fs,fontweight='bold',color=INK,zorder=3,linespacing=1.2)


def fig1():
    DW,DH=150,92; f,ax=canvas(DW,DH)
    names=['Business\nunderstanding','Data\nunderstanding','Data\npreparation','Modeling','Evaluation','Deployment']
    bw,bh,g=18.5,24,5.6; x0=(DW-(6*bw+5*g))/2; y=56
    xs=[x0+i*(bw+g) for i in range(6)]
    for i,n in enumerate(names):
        box(ax,xs[i],y,bw,bh,n,BLUE,fs=6.5)
        if i<5: arrow(ax,(xs[i]+bw,y+bh/2),(xs[i+1],y+bh/2))
    yb=y-6
    line(ax,[(xs[4]+bw/2+3,y),(xs[4]+bw/2+3,yb),(xs[3]+bw/2,yb)]); arrow(ax,(xs[3]+bw/2,yb),(xs[3]+bw/2,y))
    line(ax,[(xs[4]+bw/2-3,y),(xs[4]+bw/2-3,yb-5),(xs[2]+bw/2,yb-5)]); arrow(ax,(xs[2]+bw/2,yb-5),(xs[2]+bw/2,y))
    yp=26
    ax.add_patch(Rectangle((xs[0],yp),xs[3]+bw*0.5-xs[0]-1,9,fc=BLUE[0],ec=BLUE[1],lw=1,zorder=1))
    ax.add_patch(Rectangle((xs[3]+bw*0.5+1,yp),xs[5]+bw-(xs[3]+bw*0.5+1),9,fc=GRY[0],ec=GRY[1],lw=1,zorder=1))
    txt(ax,(xs[0]+xs[3]+bw*0.5)/2,yp+4.5,'Graduation Project 1',fs=7.2,b=True); txt(ax,(xs[3]+bw*0.5+xs[5]+bw)/2,yp+4.5,'Graduation Project 2',fs=7.2,b=True)
    gx0=xs[3]+bw*0.5+1; gx1=xs[5]+bw; ys=5; sw=(gx1-gx0-5*2)/6
    for i in range(6): box(ax,gx0+i*(sw+2),ys,sw,10,f'S{i+1}',GRY,fs=6.8,bold=False,r=2)
    txt(ax,gx0,ys+15.5,'Two-week sprints S1–S6 (Graduation Project 2)',fs=6.6,ha='left',it=True)
    txt(ax,xs[0],ys+5,'Graduation Project 1: design, pilot and protocol',fs=6.6,ha='left',it=True)
    f.savefig(OUT+'fig1.png'); plt.close(f)

def fig2():
    DW,DH=130,72; f,ax=canvas(DW,DH)
    lect=[('L1','P1','dev'),('L2','P1','dev'),('L3','P2','dev'),('L4','P2','test'),('L5','P3','test'),('L6','P3','test'),('L7','P4','test'),('L8','P4','test')]
    bw,g=11,2.4; x0=(DW-(8*bw+7*g))/2+6; y=38
    for i,(l,p,s) in enumerate(lect):
        x=x0+i*(bw+g); box(ax,x,y,bw,14,l,BLUE if s=='dev' else ORG,fs=7.8)
        txt(ax,x+bw/2,y-6,p,fs=7.2)
    txt(ax,x0-3,y-6,'lecturer',fs=6.6,ha='right',it=True); txt(ax,x0-3,y+7,'lecture',fs=6.6,ha='right',it=True)
    xd0=x0; xd1=x0+3*bw+2*g; xt0=x0+3*(bw+g); xt1=x0+8*bw+7*g
    line(ax,[(xd0,y+19),(xd1,y+19)],col=BLUE[1],lw=1.8); txt(ax,(xd0+xd1)/2,y+25,'development',fs=7.2,b=True,col=BLUE[1])
    line(ax,[(xt0,y+19),(xt1,y+19)],col=ORG[1],lw=1.8); txt(ax,(xt0+xt1)/2,y+25,'test',fs=7.2,b=True,col=ORG[1])
    xu0=x0+4*(bw+g)
    line(ax,[(xu0,y-12),(xt1,y-12)],col=ORG[1],lw=1.2,ls=(0,(3,2))); txt(ax,(xu0+xt1)/2,y-17,'unseen lecturers',fs=6.8,it=True,col=ORG[1])
    box(ax,4,2,58,13,'Glossary of lecture i:\nits own slides and course material',GRN,fs=6.6)
    box(ax,76,3,44,11,'Gold transcript of lecture i',GRY,fs=6.8)
    arrow(ax,(76,8.5),(62.6,8.5),col='#C0392B',lw=1.3)
    ax.plot([66,70],[5.6,11.4],color='#C0392B',lw=1.8,zorder=5); ax.plot([66,70],[11.4,5.6],color='#C0392B',lw=1.8,zorder=5)
    f.savefig(OUT+'fig2.png'); plt.close(f)

def fig3():
    DW,DH=150,118; f,ax=canvas(DW,DH)
    def zone(x,y,w,h,title):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=4',fc='#FAFAFA',ec='#C4C4C4',lw=0.9,zorder=0))
        txt(ax,x+4,y+h-5,title,fs=6.6,ha='left',it=True,col='#555555')
    zone(4,56,38,58,'Client'); zone(48,56,54,58,'Application'); zone(108,56,38,58,'Data'); zone(48,4,98,42,'Worker'); zone(4,4,38,42,'Model host')
    box(ax,9,78,28,15,'Next.js\n(AR / EN, RTL)',BLUE,fs=7.0)
    box(ax,9,60,28,12,'Voice\n(demo only)',WHT,fs=6.4,bold=False,ls=(0,(3,2)))
    box(ax,53,92,44,13,'FastAPI',BLUE,fs=7.4)
    for i,n in enumerate(['Planner','Lecture','Career','Tutor']):
        box(ax,53+i*11.2,60,10,26,'',BLUE)
        ax.text(53+i*11.2+5,73,n,rotation=90,ha='center',va='center',fontsize=6.6,fontweight='bold',color=INK,zorder=3)
    box(ax,113,84,28,20,'PostgreSQL\n+ pgvector',GRN,fs=7.0)
    box(ax,113,60,28,16,'Files\n(local)',GRN,fs=7.0)
    box(ax,53,22,28,16,'Job poller',BLUE,fs=7.0); box(ax,88,22,26,16,'Pipeline',ORG,fs=7.0,lw=1.7); box(ax,119,28,22,12,'ASR (GPU)',BLUE,fs=6.4); box(ax,119,10,22,12,'OCR (CPU)',BLUE,fs=6.4)
    box(ax,9,18,28,18,'Ollama\n(local LLM)',BLUE,fs=7.0)
    arrow(ax,(37,85),(53,97)); arrow(ax,(97,98),(113,96)); arrow(ax,(97,70),(113,68))
    arrow(ax,(23,72),(23,78),ls=(0,(3,2)),col='#8A8A8A')
    elbow(ax,[(67,38),(67,50),(144,50),(144,94),(141,94)],ls=(0,(4,2)))
    txt(ax,105,52.8,'polls jobs (outbound only)',fs=6.2,it=True)
    arrow(ax,(81,30),(88,30)); arrow(ax,(114,34),(119,34),lw=0.9); line(ax,[(114,26),(116.5,26),(116.5,16)],lw=0.9); arrow(ax,(116.5,16),(119,16),lw=0.9)
    elbow(ax,[(101,22),(101,12),(23,12),(23,18)],lw=1.0)
    f.savefig(OUT+'fig3.png'); plt.close(f)

def fig4():
    DW,DH=135,112; f,ax=canvas(DW,DH)
    bw,bh=21,18
    box(ax,6,86,bw,bh,'1  Audio and\nframe extract',BLUE,fs=7.0); box(ax,36,86,bw,bh,'2  Speech\nrecognition\n(Stage 1 flags)',BLUE,fs=6.4)
    box(ax,6,56,bw,bh,'3  Slide text',BLUE,fs=7.0); box(ax,36,56,bw,bh,'4  Frame–slide\nalignment',BLUE,fs=7.0)
    arrow(ax,(27,95),(36,95)); arrow(ax,(27,65),(36,65)); arrow(ax,(27,88),(40,74),ls=(0,(3,2)),col='#8A8A8A'); txt(ax,23.5,81.5,'frames',fs=6.0,it=True,ha='right')
    txt(ax,6,108,'speech lane',fs=6.4,ha='left',it=True); txt(ax,6,78,'slide lane',fs=6.4,ha='left',it=True)
    box(ax,68,70,bw,bh,'5  Candidates\n(Stage 2)',ORG,fs=7.0,lw=1.8); box(ax,98,70,bw,bh,'6  Evidence\ngate',ORG,fs=7.0,lw=1.8)
    line(ax,[(57,95),(63,95),(63,79)]); line(ax,[(57,65),(63,65),(63,79)]); arrow(ax,(63,79),(68,79)); arrow(ax,(89,79),(98,79))
    box(ax,98,38,bw,bh,'7  Topic\nsegments',BLUE,fs=7.0); box(ax,68,38,bw,bh,'8  Summary\n& Q&A',BLUE,fs=7.0)
    arrow(ax,(108.5,70),(108.5,56)); arrow(ax,(98,47),(89,47))
    box(ax,86,6,33,12,'edits · sentences',GRN,fs=6.8,bold=False,r=2); box(ax,36,6,27,12,'chunks',GRN,fs=6.8,bold=False,r=2)
    elbow(ax,[(119,79),(127,79),(127,12),(119,12)],col=GRN[1])
    elbow(ax,[(108.5,38),(108.5,28),(49.5,28),(49.5,18)],col=GRN[1])
    line(ax,[(63,12),(74,12)],col='#8A8A8A',ls=(0,(3,2))); elbow(ax,[(74,12),(74,38)],col='#8A8A8A',ls=(0,(3,2))); txt(ax,76,24,'retrieval',fs=6.0,it=True,ha='left')
    f.savefig(OUT+'fig4.png'); plt.close(f)

def fig5():
    DW,DH=152,130; f,ax=canvas(DW,DH); cx=76
    box(ax,cx-28,114,56,12,'Sentence + slide (+ neighbors in D)',BLUE,fs=7.0)
    diamond(ax,cx,98,48,22,'Weak span?\n(Stage 1)')
    box(ax,cx-28,66,56,12,'Candidates (LLM, glossary)',ORG,fs=7.0)
    diamond(ax,cx,50,58,26,'Slide evidence\nand d ≤ τ ?')
    diamond(ax,cx,22,56,22,'Repetition or\nglossary only?',fs=6.8)
    arrow(ax,(cx,114),(cx,109)); arrow(ax,(cx,87),(cx,78)); txt(ax,cx+3,82.5,'yes',fs=6.4,ha='left')
    arrow(ax,(cx,66),(cx,63)); arrow(ax,(cx,37),(cx,33)); txt(ax,cx+3,35,'no',fs=6.4,ha='left')
    box(ax,114,42,34,16,'APPLY',GRN,fs=7.4); arrow(ax,(cx+29,50),(114,50)); txt(ax,(cx+29+114)/2,54,'yes',fs=6.4)
    box(ax,114,14,34,16,'SUGGEST',BLUE,fs=7.4); arrow(ax,(cx+28,22),(114,22)); txt(ax,(cx+28+114)/2,26,'yes',fs=6.4)
    box(ax,6,90,34,16,'KEEP RAW',GRY,fs=7.4); arrow(ax,(cx-24,98),(40,98)); txt(ax,(cx-24+40)/2,102,'no',fs=6.4)
    box(ax,6,14,34,16,'ABSTAIN',GRY,fs=7.4); arrow(ax,(cx-28,22),(40,22)); txt(ax,(cx-28+40)/2,26,'no',fs=6.4)
    box(ax,cx-48,1.5,96,8,'Every outcome (apply, suggest, abstain, keep raw) is logged in the edits table',GRN,fs=6.2,bold=False,r=2)
    f.savefig(OUT+'fig5.png'); plt.close(f)

fig1(); fig2(); fig3(); fig4(); fig5(); print('ok')
