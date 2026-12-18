"""Analytical Services 'Prepare your sample' (#sv-prep): tabs and content joined into one white block, hairline dividers between tabs and under the inactive tabs; the active tab opens into the panel (owner 2026-12-18). Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/svc-analytical-services.html'
s=open(P).read()
L='var(--line,rgba(89,84,83,.18))'
CSS=('<style id="prepJoinCss">'
 '#sv-prep .pt{background:#fff}'
 '#sv-prep .pt_tabs{gap:0!important}'
 '#sv-prep .pt_tab{background:#fff!important;border-bottom:1px solid '+L+';border-right:1px solid '+L+'}'
 '#sv-prep .pt_tab:last-child{border-right:0}'
 '#sv-prep .pt_tab:hover{background:#f8f9f9!important}'
 '#sv-prep .pt_tab[aria-selected="true"]{border-bottom-color:transparent}'
 '#sv-prep .pt_stage{margin-top:0!important}'

 '</style>')
s=re.sub(r'<style id="prepJoinCss">.*?</style>','',s,flags=re.S).replace('</head>',CSS+'</head>',1)
open(P,'w').write(s);print('ok')
