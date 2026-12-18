"""Comparison tables (Program Management, Analytical Services, iO Sense): footer buttons centred in their columns (owner 2026-12-18). Idempotent."""
import re
for f in ['svc-program-management.html','svc-analytical-services.html','svc-io-sense.html']:
    P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/'+f
    s=open(P).read()
    C='<style id="pmTfCenter">.sw_tfoot .sw_tf{align-items:center;text-align:center;justify-content:space-between}</style>'
    s=re.sub(r'<style id="pmTfCenter">.*?</style>','',s,flags=re.S).replace('</head>',C+'</head>',1)
    open(P,'w').write(s);print(f,'ok')
