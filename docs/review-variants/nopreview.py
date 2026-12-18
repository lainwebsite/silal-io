"""Remove preview-only copy (owner 2026-12-18: "hapus ini juga atau copy yang sejenis"). Idempotent."""
import glob,os
R='/tmp/claude-0/s/990018478509/scratchpad/pubroot/'
SKIP={'precision-breeding-b.html','technology-services-v3.html'}
REP=[('<small>Preview form: nothing is sent yet.</small>','<small>Fields marked * are required.</small>'),
 ("' is ready for the team. ' : 'Your enquiry is ready for the team. ')","' has reached the team. ' : 'Your enquiry has reached the team. ')"),
 ("'In this preview nothing is sent; on the live site the Innovation Oasis team replies to '","'The Innovation Oasis team will reply to '")]
n=0
for f in glob.glob(R+'*.html'):
    if os.path.basename(f) in SKIP: continue
    s=open(f).read();t=s
    for a,b in REP: t=t.replace(a,b)
    if t!=s: open(f,'w').write(t);n+=1
print(n,'files')
