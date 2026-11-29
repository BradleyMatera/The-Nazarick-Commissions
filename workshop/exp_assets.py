from exp_build import *
import subprocess,json
def models():
 (out/'input-models').mkdir(exist_ok=True);(out/'Court').mkdir(exist_ok=True)
 specs=[];h=opened(src)
 for j,m in enumerate(members,1):
  raw=m['raw'];p=out/'input-models'/(raw+'.mdx')
  assert extract(h,('Court\\'+raw+'.mdx').encode(),str(p),0)
  style='muster'
  if j in [15,16,20,22,23,25,26,27,39]:style='prowl'
  elif j in [7,10,17,19,30,33,35]:style='tend'
  elif j in [2,11,12,28,34,43]:style='scout'
  elif j in [8,18,21,24,36,38,44]:style='inspect'
  elif j in [9,13,40,41]:style='serve'
  specs.append(dict(raw=raw,idx=j,style=style))
 assert cl(h);(out/'motion.json').write_text(json.dumps(specs),encoding='utf8')
 subprocess.run(['node',str(root/'exp_motion.cjs')],cwd=root,check=True)
def pack():
 h=opened(arc,False)
 for m in members:
  n=m['raw']+'.mdx';assert add(h,str(out/'Court'/n),('Court\\'+n).encode(),0x80000200,2,2)
 assert cl(h)
if __name__=='__main__':models();pack()
