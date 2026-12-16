import re,sys
p=sys.argv[1]; s=open(p).read()
css=open('/tmp/claude-0/s/990018478509/scratchpad/pending/pb.css').read()
s=re.sub(r'<style id="pendingPbCss">.*?</style>','',s,flags=re.S)
s=s.replace('</head>','<style id="pendingPbCss">'+css+'</style></head>',1)
# hero image
s=s.replace('<img src="ivp/img/hd/comm_hd.webp" alt="Tomato plants in a greenhouse at Innovation Oasis"','<img src="ivp/img/hd/s_phys.webp" alt="A researcher working with plant samples in an iO laboratory"')
# rt-value A: drop "Responsible use" note (owner: hapus)
i=s.find('id="rt-value"'); a=s.find('<div class="pbv" data-opt="A">',i); b=s.find('<div class="pbv" data-opt="B"',a)
seg=s[a:b]; seg2=re.sub(r'<p class="rt_gate2"><b>Responsible use\.</b>.*?</p>','',seg,flags=re.S); s=s[:a]+seg2+s[b:]
print('gate removed in A:',seg!=seg2)
# rt-farmers: item titles without trailing period
for t in ['Analytical Services','Digital and Phenotyping Capabilities']: s=s.replace('<b>'+t+'.</b>','<b>'+t+'</b>')
open(p,'w').write(s)
