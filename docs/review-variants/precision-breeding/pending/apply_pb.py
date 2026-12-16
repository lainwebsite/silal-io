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
# rt-future: photo beside the cards
if 'class="pbf_grid"' not in s:
    i=s.find('id="rt-future"'); j=s.find('</section>',i)
    seg=s[i:j]; a=seg.find('<div class="rt_fcards')
    seg=seg[:a]+'<div class="pbf_grid"><figure class="pbf_img"><img src="photos/Professional_Facility_Photos__1_/PA__1464.jpg" alt="A researcher at an iO phenotyping platform with plants under an overhead imaging rig" loading="lazy" decoding="async"></figure>'+seg[a:]
    k=seg.rfind('</div></div>'); seg=seg[:k]+'</div></div></div>'+seg[k+len('</div></div>'):]
    s=s[:i]+seg+s[j:]
    print('rt-future photo added')
# rt-farmers: photo under the head
if 'class="pbFarm_img"' not in s:
    i=s.find('id="rt-farmers"'); a=s.find('<div class="rt_splitMain">',i); b=s.rfind('</div>',i,a)
    s=s[:b]+'<figure class="pbFarm_img"><img src="ivp/img/hd/rd_lt_l_field.webp" alt="Aerial view of open-field trial plots, greenhouses and nethouses at Innovation Oasis" loading="lazy" decoding="async"></figure>'+s[b:]
    print('rt-farmers photo added')
# rt-seed A: photo under the text
if 'class="pbSeed_img"' not in s:
    i=s.find('id="rt-seed"'); a=s.find('<ul class="rt_seedCards',i); b=s.rfind('</div>',i,a)
    s=s[:b]+'<figure class="pbSeed_img"><img src="ivp/img/lt_i_data.webp" alt="A researcher examining a sample under a microscope in an iO laboratory" loading="lazy" decoding="async"></figure>'+s[b:]
    print('rt-seed photo added')
# rt-featured: sharp photo instead of the upscaled 1280px cucumber shot (owner: "ganti image yang tidak blur")
i=s.find('id="rt-featured"'); j=s.find('</section>',i)
s=s[:i]+s[i:j].replace('<img src="img/coe/arc_cucumber.webp" alt="Cucumbers growing in a greenhouse at Innovation Oasis"','<img src="ivp/img/hd/hero_hd.webp" alt="Rows of vegetable crops growing in a greenhouse at Innovation Oasis"')+s[j:]
open(p,'w').write(s)
