"""Analytical Services 'Our services' (#sv-capabilities): list and content joined into one block with a hairline divider (owner 2026-12-18: "sambungkan saja tapi kasih lining untuk pembatasnya"). Replaces the v309 connector. Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/svc-analytical-services.html'
s=open(P).read()
CSS='''<style id="ctLinkCss">
@media (min-width:901px){
#sv-capabilities .ct{column-gap:0!important;background:#fff}
#sv-capabilities .ct_stage{border-top:0!important;border-left:1px solid var(--line,rgba(89,84,83,.18))}
#sv-capabilities .ct_list{border-right:0}
#sv-capabilities .ct_panels{position:relative}
#sv-capabilities .ct_pan:not([data-on]){position:absolute;left:0;right:0;top:0}
}
</style>'''
s=re.sub(r'<style id="ctLinkCss">.*?</style>','',s,flags=re.S);s=re.sub(r'<script id="ctLinkJs">.*?</script>','',s,flags=re.S)
s=s.replace('</head>',CSS+'</head>',1)
open(P,'w').write(s);print('ok')
