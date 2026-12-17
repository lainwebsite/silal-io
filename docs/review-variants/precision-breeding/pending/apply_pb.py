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
# rt-opportunity (comment e621ae77 "image lebih lebar" + 43a24cb1 order): eyebrow, heading|body, wide photo, focus list
if False and 'class="rt_oppB3 opN"' not in s:  # v289: back to master layout (owner)
    i=s.find('id="rt-opportunity"'); a=s.find('<div class="rt_oppB3">',i)
    m=re.match(r'<div class="rt_oppB3">(<div class="x_img x_corners rt_oppImgW" data-img>.*?</div>)<div class="rt_oppBR">(<span class="c_eyebrow"[^>]*>.*?</span>)(<h2 class="x_h2"[^>]*>.*?</h2>)(<p class="x_body"[^>]*>.*?</p>)(<p class="x_body"[^>]*>.*?</p>)',s[a:],flags=re.S)
    img,eb,h2,p1,p2=m.groups()
    img=img.replace('src="ivp/img/lt_l_chamber.webp" alt="A researcher working with plants in a controlled growth chamber"','src="ivp/img/hd/rd_lt_l_chamber.webp" alt="Two researchers tending young plants in a controlled growth chamber at iO"')
    new='<div class="rt_oppB3 opN">'+eb+'<div class="opN_head">'+h2+'<div class="opN_body">'+p1+p2+'</div></div>'+img+'<div class="rt_oppBR">'
    s=s[:a]+new+s[a+m.end():]; print('opp restructured')

# rt-farmers (43a24cb1 order): eyebrow, heading|body, then photo | list
if 'class="s_wrap fmN"' not in s:
    i=s.find('id="rt-farmers"'); a=s.find('<div class="s_wrap rt_split">',i)
    m=re.match(r'<div class="s_wrap rt_split">\s*<div class="rt_splitHead">(<span class="c_eyebrow"[^>]*>.*?</span>)(<h2 class="x_h2"[^>]*>.*?</h2>)(<p class="x_body"[^>]*>.*?</p>)(<figure class="pbFarm_img">.*?</figure>)</div>\s*(<div class="rt_splitMain">)',s[a:],flags=re.S)
    eb,h2,p1,fig,main=m.groups()
    new='<div class="s_wrap fmN">'+eb+'<div class="fmN_head">'+h2+'<div class="fmN_body">'+p1+'</div></div><div class="fmN_row">'+fig+main
    j=s.find('</section>',a); k=s.rfind('</div>',a,j)
    s=s[:a]+new+s[a+m.end():k]+'</div></div>'+s[k+6:]
    # move the "Across every environment" panel out of the row, full width below it
    i=s.find('id="rt-farmers"'); t=s.find('<div class="rt_take">',i); j=s.find('</section>',i)
    seg=s[t:j]; e=seg.find('</a></p></div>')+len('</a></p></div>'); take=seg[:e]
    rest=s[t+e:j]; q=rest.find('</div></div>')
    s=s[:t]+rest[:q]+'</div>'+take+'</div>'+rest[q+len('</div></div>'):]+s[j:]
    i=s.find('id="rt-farmers"'); j=s.find('</section>',i)
    s=s[:i]+re.sub(r'(<ul class="rt_takeGrid pb_takeW">.*?</ul>)',lambda m:re.sub(r'</b>\s*(.*?)</li>',r'</b><span class="fmN_tk">\1</span></li>',m.group(1)),s[i:j],flags=re.S)+s[j:]
    print('farmers restructured')

# rt-opportunity: HD photo in the master layout (v289)
s=s.replace('src="ivp/img/lt_l_chamber.webp" alt="A researcher working with plants in a controlled growth chamber"','src="ivp/img/hd/rd_lt_l_chamber.webp" alt="Two researchers tending young plants in a controlled growth chamber at iO"')

open(p,'w').write(s)
