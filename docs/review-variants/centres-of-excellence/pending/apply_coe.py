import re,sys
p=sys.argv[1]; s=open(p).read()
css=open('/tmp/claude-0/s/990018478509/scratchpad/pending/coe.css').read()
s=re.sub(r'<style id="pendingCoeCss">.*?</style>','',s,flags=re.S)
s=s.replace('</head>','<style id="pendingCoeCss">'+css+'</style></head>',1)
s=s.replace('industry<br class="ecoBr"> and government','industry and government')
open(p,'w').write(s); print('ecoBr' in s)
