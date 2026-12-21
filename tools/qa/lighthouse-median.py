"""Median of Lighthouse JSON reports named <page>-<device>-<run>.json: python3 tools/qa/lighthouse-median.py <folder>"""
import sys,json,glob,statistics as st,collections
g=collections.defaultdict(list)
for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
    k=f.split('/')[-1].rsplit('-',1)[0]
    try: d=json.load(open(f))
    except Exception as e: print('bad',f,e); continue
    if d.get('runtimeError'): print('rterr',f,d['runtimeError']); continue
    c=d['categories']; a=d['audits']
    g[k].append(dict(P=c['performance']['score']*100,A=c['accessibility']['score']*100,BP=c['best-practices']['score']*100,SEO=c['seo']['score']*100,
      LCP=a['largest-contentful-paint']['numericValue']/1000,CLS=a['cumulative-layout-shift']['numericValue'],TBT=a['total-blocking-time']['numericValue'],FCP=a['first-contentful-paint']['numericValue']/1000,SI=a['speed-index']['numericValue']/1000))
print(f"{'config':22} n  P   A   BP  SEO  LCP s  CLS    TBT ms  FCP s   (P runs)")
for k,v in g.items():
    m={x:st.median([r[x] for r in v]) for x in v[0]}
    print(f"{k:22} {len(v)} {m['P']:3.0f} {m['A']:3.0f} {m['BP']:3.0f} {m['SEO']:3.0f}  {m['LCP']:5.2f} {m['CLS']:.3f}  {m['TBT']:6.0f}  {m['FCP']:5.2f}   {[round(r['P']) for r in v]}")
