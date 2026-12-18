# 2026-12-18 client: Paid Trials = the R&D Trials page (one page, linked from both menus); Training page dropped
# (the "Trainings" menu item was a repeat of the iO Academy link). Idempotent; run after any page rebuild.
import re,sys,glob,os
ROOT='/tmp/claude-0/s/990018478509/scratchpad/pubroot'
SKIP={'precision-breeding-b.html','technology-services-v3.html'}
def fix(s):
    s=s.replace('<a href="#">Paid Trials</a>','<a href="rd-trials.html">Paid Trials</a>')
    s=re.sub(r'<a href="#"( class="(?:fd_ghost|s_btn s_btnPrimary s_btnSm|s_textLink|sv_rel)")>(?=(?:<span>)?(?:Explore )?(?:R&amp;D Trials / )?Paid Trials)',r'<a href="rd-trials.html"\1>',s)
    s=s.replace('<li><a href="io-academy.html">Trainings</a></li>','')
    s=s.replace('<span class="x_iO">iO</span>&nbsp;Academy</summary><ul><li><a href="#">Overview</a></li>','<span class="x_iO">iO</span>&nbsp;Academy</summary><ul><li><a href="io-academy.html">Overview</a></li>')
    return s
files=sys.argv[1:] or [f for f in glob.glob(ROOT+'/*.html') if os.path.basename(f) not in SKIP]
ch=[]
for f in files:
    a=open(f).read();b=fix(a)
    if a!=b: open(f,'w').write(b); ch.append(os.path.basename(f))
print(len(ch),'changed')
