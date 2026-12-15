import re,base64,io,sys,json
from PIL import Image
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'slides.html')).read()
refs=sorted(set(re.findall(r'(?:src="|img/roles/\$\{k\}\.jpg)',src)))
paths=set(re.findall(r'src="((?:img/[^"]+)|photo-cut\.webp)"',src))
paths={p for p in paths if '${' not in p}
paths|={f'img/roles/{k}.jpg' for k in 'lead design sup check coord data'.split()}
M={}
for p in sorted(paths):
    fp=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),p)
    if p.endswith('.webp'):
        M[p]='data:image/webp;base64,'+base64.b64encode(open(fp,'rb').read()).decode();continue
    im=Image.open(fp).convert('RGB');im.thumbnail((1400,1400))
    b=io.BytesIO();im.save(b,'JPEG',quality=80,optimize=True)
    M[p]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
# replace static src and role template
out=src.replace('href="index.html"','href="'+(sys.argv[2] if len(sys.argv)>2 else "index.html")+'"')
for p,d in M.items(): out=out.replace(f'src="{p}"',f'src="{d}"')
out=out.replace('<script>\nconst $=','<script>window.IMG='+json.dumps({k:v for k,v in M.items() if k.startswith('img/roles')})+';</script>\n<script>\nconst $=',1)
out=out.replace('<figure class="ph"><img src="img/roles/${k}.jpg" alt=""></figure>','<figure class="ph"><img src="${IMG[\'img/roles/\'+k+\'.jpg\']}" alt=""></figure>')
assert 'src="img/' not in out
open(sys.argv[1],'w').write(out);print(len(paths),len(out)//1024,'KB')
