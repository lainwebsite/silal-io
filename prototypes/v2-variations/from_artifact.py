"""Artifact relative-link HTML -> public/full-site absolute-link HTML (reverse of prototypes/v2-variations/to_artifact.py)."""
import re, sys, os, urllib.parse, importlib.util
REPO=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
def folder_map(base):
    m={}
    for root,dirs,files in os.walk(base):
        rel=os.path.relpath(root,base)
        if rel=='.': continue
        m[re.sub(r'[ ()\u202f]','_',rel)]=rel
    return m
PH=folder_map(REPO+'/public/photos'); V1=folder_map(REPO+'/public/V1/hq') if os.path.isdir(REPO+'/public/V1/hq') else {}
def unph(prefix,path,fm):
    d,_,fn=path.rpartition('/')
    real=fm.get(d,d)
    fn_real=fn
    full=os.path.join(REPO,'public',prefix.strip('/'),real)
    if os.path.isdir(full) and fn not in os.listdir(full):
        for x in os.listdir(full):
            if re.sub(r'[ ()\u202f]','_',x)==fn: fn_real=x
    return prefix+urllib.parse.quote(real+'/'+fn_real)
def rev(h):
    q=r'(["\'(,\s])'
    h=re.sub(q+r'photos/([^"\')\s,]+)',lambda m:m.group(1)+unph('/photos/',m.group(2),PH),h)
    h=re.sub(q+r'v1/hq/([^"\')\s,]+)',lambda m:m.group(1)+unph('/V1/hq/',m.group(2),V1),h)
    h=re.sub(q+r'ivp/(img|brand)/',r'\1/innovation-venture-platforms/\2/',h)
    h=re.sub(q+r'nh2/img/',r'\1/new-homepage-v2/img/',h)
    h=re.sub(q+r'(brand|img|logos)/',r'\1/full-site/\2/',h)
    h=re.sub(r'(["\'])index\.html(?=["\'#])',r'\1/full-site',h)
    h=re.sub(r'(["\'])([a-z0-9-]+)\.html(?=["#?\'])',r'\1/full-site/\2',h)
    h=h.replace("'innovation-venture-platforms/dummy-logos/","'/innovation-venture-platforms/dummy-logos/")  # JS data paths (Accelerator logos)
    return h
if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2]
    open(dst,'w').write(rev(open(src).read()))
