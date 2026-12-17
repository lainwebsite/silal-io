"""Remove review-only switchers: in-section A/B/C (.pbv_sw + .pbv B/C) and PB V2 Layout pill (nav.v2_vfab + .v2_var b)."""
import re,sys
def span(s,i):
    """s[i] is '<' of a start tag; return end index of its matching end tag."""
    tag=re.match(r'<(\w+)',s[i:]).group(1)
    depth=0
    for m in re.compile(r'<(/?)%s\b[^>]*>'%tag).finditer(s,i):
        if m.group(0).endswith('/>'): continue
        depth+= -1 if m.group(1) else 1
        if depth==0: return m.end()
    raise ValueError('unclosed '+tag)
def remove_all(s,pat):
    n=0
    while True:
        b=s.find('<body')
        m=re.compile(pat).search(s,b)
        if not m: return s,n
        st=s.rfind('<',0,m.start()+1) if s[m.start()]!='<' else m.start()
        s=s[:st]+s[span(s,st):]; n+=1
def strip(s):
    out={}
    s,out['pbv_sw']=remove_all(s,r'<\w+[^>]*class="pbv_sw[^"]*"')
    s,out['pbv BC']=remove_all(s,r'<div class="pbv" data-opt="[BC]"')
    s,out['v2_vfab']=remove_all(s,r'<nav class="v2_vfab"')
    s,out['v2_var b']=remove_all(s,r'<div class="v2_var" data-v="b"')
    return s,out
if __name__=='__main__':
    s,o=strip(open(sys.argv[1]).read()); open(sys.argv[2],'w').write(s); print(sys.argv[1].split('/')[-1],o)
