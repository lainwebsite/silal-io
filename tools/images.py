"""Convert the design's images to the site's WebP set (public/assets/img, public/assets/logos).
Usage: <python with Pillow> tools/images.py <design-folder>  (the unzipped silal-io-pages folder)
Prints name, size and bytes for each output."""
import json, os, sys
from PIL import Image, ImageOps

SRC = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'public', 'assets')
G = [["photos/Archive/Screenshot_2026-09-24_164012.jpg","photos/Archive/Screenshot_2026-09-24_163505.jpg","photos/Archive/Screenshot_2026-09-24_163545.jpg"],
     ["photos/Professional_Facility_Photos__1_/PA__1211-Edit-Edit.jpg","photos/Professional_Facility_Photos__1_/PA__1065.jpg","photos/General_MarCom_Photos__1_/SAM_8874.jpg"],
     ["photos/Professional_Facility_Photos__1_/PA__1405.jpg","photos/Professional_Facility_Photos__1_/PA__1410.jpg","photos/Professional_Facility_Photos__1_/PA__1281.jpg","photos/Professional_Facility_Photos__1_/PA__1285.jpg"],
     ["photos/General_MarCom_Photos__1_/PA__1490.jpg","photos/General_MarCom_Photos__1_/PA__1526.jpg","photos/Professional_Facility_Photos__1_/PA__1464.jpg","photos/Professional_Facility_Photos__1_/PA__1488.jpg"],
     ["photos/Archive/Screenshot_2026-09-24_163612.jpg","photos/Archive/Screenshot_2026-09-24_163836.jpg","photos/Archive/Screenshot_2026-09-24_163545.jpg"],
     ["photos/General_MarCom_Photos__1_/SAM_9200.jpg","photos/General_MarCom_Photos__1_/SMJ_2763.jpg","photos/General_MarCom_Photos__1_/DSC04723__1_.jpg"],
     ["photos/Archive/Screenshot_2026-09-24_163505.jpg","photos/Archive/Screenshot_2026-09-24_163812.jpg","photos/Archive/Screenshot_2026-09-24_164012.jpg"]]

jobs = []  # (src, out, width, crop_ratio or None, quality)
for i in range(4): jobs.append((f'img/hero{i+1}.jpg', f'img/hero-{i+1}.webp', 1800, None, 72))
for i in range(5): jobs.append((f'img/bg_{i}.jpg', f'img/method-bg-{i+1}.webp', 640, None, 70))
for a, b in [('research','research'),('innov','innovation'),('tech','technology'),('centres','centres'),('talent','talent')]:
    jobs.append((f'img/hx_{a}.jpg', f'img/method-{b}.webp', 800, None, 74))
jobs += [('img/blueberry.jpg','img/blueberry.webp',1600,None,72), ('img/press.jpg','img/press.webp',1400,None,74)]
seen = {}
for grp in G:
    for p in grp:
        if p not in seen: seen[p] = 'img/site-photo-%02d.webp' % (len(seen) + 1)
for p, o in seen.items(): jobs.append((p, o, 1280, 16/10, 72))
HQ = 'v1/hq/'
jobs += [(HQ+'Professional_Facility_Photos__1_/PA__1211-Edit-Edit.jpg','img/about-atrium.webp',1600,16/10,72),
         (HQ+'Professional_Facility_Photos__1_/PA__1288.jpg','img/about-seed-lab.webp',960,4/5,72),
         (HQ+'General_MarCom_Photos__1_/PA_L0008-Edit__1_.jpg','img/about-scientist.webp',960,4/5,72),
         (HQ+'General_MarCom_Photos__1_/DSC04723__1_.jpg','img/about-greenhouse.webp',1920,None,68)]
for i in range(8): jobs.append((f'nh2/img/j{i+1}.webp', f'img/journey-{i+1}.webp', 1400, None, 72))

def convert(src, out, width, ratio, q):
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, src))).convert('RGB')
    if ratio:
        w, h = im.size
        if w / h > ratio: nw = round(h * ratio); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else: nh = round(w / ratio); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    if im.width > width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    path = os.path.join(OUT, out); os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, 'WEBP', quality=q, method=6)
    return im.size, os.path.getsize(path)

def logo(src, out, height=104, crop=True):
    im = Image.open(os.path.join(SRC, src)).convert('RGBA')
    bbox = im.getbbox() if crop else None; im = im.crop(bbox) if bbox else im
    im = im.resize((round(im.width * height / im.height), height), Image.LANCZOS)
    path = os.path.join(OUT, out); os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, 'WEBP', quality=88, method=6)
    return im.size, os.path.getsize(path)

# Our Ecosystem page (python3 tools/images.py <design> --only=eco): stage photos are shown blurred (26px) or as a
# 360px card, so 960px wide is enough; logos at 2x their largest shown height (design heights, 84px max).
ECO_IMG = [('img/card_plots.jpg', 'img/eco-intro.webp'), ('img/card_master.jpg', 'img/eco-industry.webp'),
           ('img/card_fields.jpg', 'img/eco-government.webp'), ('ivp/img/inc_people.webp', 'img/eco-startups.webp')]
ECO_LOGO = [('logos/raincatcher.webp', 'logos/raincatcher.webp', 168), ('logos/ef-polymer.webp', 'logos/ef-polymer.webp', 116),
            ('logos/m4life.png', 'logos/m4life.webp', 100), ('logos/krilltech.png', 'logos/krilltech.webp', 128),
            ('logos/mbzwi.png', 'logos/mbzwi.webp', 134)]
if '--only=eco' in sys.argv:
    sizes = json.load(open(os.path.join(ROOT, 'public', 'assets', 'image-sizes.json')))
    for s, o in ECO_IMG:
        size, b = convert(s, o, 960, None, 68); sizes[o] = size; print(o, size, b)
    for s, o, h in ECO_LOGO:
        # uncropped: the design's heights include each file's own margin
        size, b = logo(s, o, h, crop=False); sizes[o] = size; print(o, size, b)
    json.dump(sizes, open(os.path.join(ROOT, 'public', 'assets', 'image-sizes.json'), 'w'), indent=1)
    sys.exit(0)

sizes = {}
for j in jobs:
    size, b = convert(*j); sizes[j[1]] = size; print(j[1], size, b)
for s, o in [('logos/adafsa.png','logos/adafsa.webp'),('logos/adio.png','logos/adio.webp'),('logos/zayed-for-good.png','logos/zayed-for-good.webp')]:
    size, b = logo(s, o); sizes[o] = size; print(o, size, b)
json.dump(sizes, open(os.path.join(ROOT, 'public', 'assets', 'image-sizes.json'), 'w'), indent=1)
