"""Program Management 'You pick what you need' (#sv-models): Enquire buttons centred in their columns (owner 2026-12-18). Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/svc-program-management.html'
s=open(P).read()
C='<style id="pmTfCenter">#sv-models .sw_tfoot .sw_tf{align-items:center;text-align:center}</style>'
s=re.sub(r'<style id="pmTfCenter">.*?</style>','',s,flags=re.S).replace('</head>',C+'</head>',1)
open(P,'w').write(s);print('ok')
