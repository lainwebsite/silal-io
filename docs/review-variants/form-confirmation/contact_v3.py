"""Contact Var 3 (owner 2026-12-18): background photo from Figma 121:16300 (img/contact_v3_bg.webp); form button = primary (IO Ink), not white. Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/contact.html'
s=open(P).read()
s=s.replace('<img class="mv3x_bg" src="ivp/img/contact_office.webp"','<img class="mv3x_bg" src="img/contact_v3_bg.webp"')
CSS='<style id="cxV3Btn">html body #ms-contact .mv3x_form.e_form.ms_ct .s_btn.s_btnPrimary{--b-bg:#1a6f96;--b-fg:#fff;--b-bgh:#0f3f57;--b-fgh:#fff;background:var(--b-bg)!important;color:var(--b-fg)!important;border-color:var(--b-bg)!important}html body #ms-contact .mv3x_form.e_form.ms_ct .s_btn.s_btnPrimary:hover{background:var(--b-bgh)!important;border-color:var(--b-bgh)!important}</style>'
s=re.sub(r'<style id="cxV3Btn">.*?</style>','',s,flags=re.S).replace('</head>',CSS+'</head>',1)
open(P,'w').write(s); print(s.count('img/contact_v3_bg.webp'))
