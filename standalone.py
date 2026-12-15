"""Build single-file copies of index.html (site) with every image inlined.
usage: python3 standalone.py OUT.html [SLIDES_LINK]"""
import os,sys,glob,json,base64
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'index.html'),encoding='utf-8').read()
b64=lambda p:base64.b64encode(open(os.path.join(D,p),'rb').read()).decode()
s=s.replace('src="photo-cut.webp"','src="data:image/webp;base64,'+b64('photo-cut.webp')+'"')
IMG={os.path.relpath(p,D).replace(os.sep,'/'):'data:image/jpeg;base64,'+b64(os.path.relpath(p,D)) for p in sorted(glob.glob(os.path.join(D,'img','**','*.jpg'),recursive=True))}
a="const img=(nn,i)=>`img/${String(nn).padStart(2,'0')}/${ORD[nn]?ORD[nn][i-1]:i}.jpg`;"
assert a in s
s=s.replace(a,'const IMG='+json.dumps(IMG)+";\nconst img=(nn,i)=>IMG[`img/${String(nn).padStart(2,'0')}/${ORD[nn]?ORD[nn][i-1]:i}.jpg`];")
r='<img src="img/roles/${k}.jpg"'
assert r in s
s=s.replace(r,'<img src="${IMG[`img/roles/${k}.jpg`]}"')
if len(sys.argv)>2: s=s.replace('href="slides.html"','href="'+sys.argv[2]+'"')
open(sys.argv[1],'w',encoding='utf-8').write(s)
print(len(IMG),'images',len(s)//1024,'KB')
