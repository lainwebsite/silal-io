import sys,re
css=open('/tmp/claude-0/s/990018478509/scratchpad/pending/ts.css').read()
for f in sys.argv[1:]:
    s=open(f).read()
    s=re.sub(r'<style id="pendingTsCss">.*?</style>','',s,flags=re.S)
    s=s.replace('</head>','<style id="pendingTsCss">'+css+'</style></head>',1)
    open(f,'w').write(s); print(f,'ok')
