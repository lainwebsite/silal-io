# comment 8008c179 "kurang terasa branding silal": master brand cues on rt-seed A
import re
p='/tmp/claude-0/s/990018478509/scratchpad/vars/rt-seed/A.html'; s=open(p).read()
if 'sdA_n' not in s:
    s=s.replace('<figure class="sdA_img">','<figure class="sdA_img x_corners">',1)
    k=s.find('</figure>',s.find('sdA_img')); s=s[:k]+'<div class="rt_pCap"><b>Crop-health laboratory</b></div>'+s[k:]
    i=s.find('<ul class="sdA_list">'); j=s.find('</ul>',i); n=[0]
    def f(m): n[0]+=1; return f'<li><span class="sdA_n">{n[0]:02d}</span><strong>'
    s=s[:i]+re.sub(r'<li><strong>',f,s[i:j])+s[j:]
    open(p,'w').write(s); print('brandA',n[0])
c='/tmp/claude-0/s/990018478509/scratchpad/vars/rt-seed/A.css'; t=open(c).read()
if 'sdA_n' not in t:
    t+='''
/* v289 Silal brand cues (comment 8008c179): corner frame + caption on the photo, IO Blue numbers and IO Blue rules on every item */
#rt-seed .pbv[data-opt="A"] .sdA_list li{border-top-color:var(--io,#3ca7d2)!important}
#rt-seed .pbv[data-opt="A"] .sdA_n{display:block;margin:0 0 10px;font-size:.75rem;line-height:1;font-weight:500;letter-spacing:.12em;color:var(--io,#3ca7d2);font-variant-numeric:tabular-nums}
#rt-seed .pbv[data-opt="A"] .sdA_list strong{color:var(--io-ink,#1a6f96)}
#rt-seed .pbv[data-opt="A"] .sdA_img .rt_pCap{z-index:2}
'''
    open(c,'w').write(t); print('css')
