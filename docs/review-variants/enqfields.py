"""Enquire form (owner 2026-12-18, follows Figma Contact 121:14401): 16px labels, 12px label-field gap, taller fields (58px, message 168px). Idempotent."""
import re
P='/tmp/claude-0/s/990018478509/scratchpad/pubroot/ivp-enquire.html'
s=open(P).read()
F='<style id="enqFields">#enqForm .e_field{gap:12px}#enqForm .e_field label,#enqForm .e_legend{font-size:1rem}#enqForm .e_chips legend{margin-bottom:12px}#enqForm .e_field input,#enqForm .e_field select{height:58px;padding:0 18px;font-size:1rem}#enqForm .e_field textarea{height:168px;padding:16px 18px;font-size:1rem}#enqForm .e_foot{justify-content:flex-start}#enqForm .e_foot small{display:none}</style>'
s=re.sub(r'<style id="enqFields">.*?</style>','',s,flags=re.S).replace('</head>',F+'</head>',1)
open(P,'w').write(s);print('ok')
