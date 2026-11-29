from source import *
from io import BytesIO
from PIL import Image
import base64,collections
def readscore(text):
 words=re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?",text)
 ends=len(re.findall(r'[.!?](?:\s|$)',text)) or 1
 def syl(word):
  w=word.lower()
  v=len(re.findall('[aeiouy]+',w))-int(w.endswith('e') and not w.endswith(('le','ye')) and len(w)>3)
  return max(1,v)
 return round(.39*len(words)/ends+11.8*sum(map(syl,words))/max(1,len(words))-15.59,1)
def check():
 path=work/'finished.html';d=BS(path.read_text(encoding='utf8'),'lxml')
 ids=[x['id'] for x in d.select('[id]')]
 assert len(ids)==len(set(ids))
 assert all(a['href'][1:] in set(ids) for a in d.select('a[href^="#"]'))
 imgs=[]
 for v in d.select('img'):
  assert v.get('alt') is not None and v['src'].startswith('data:image/'),str(v)[:60]
  im=Image.open(BytesIO(base64.b64decode(v['src'].partition(',')[2])))
  im.verify();imgs.append(v)
 guides=[d.select_one('#'+k) for k in ('start','screen-walk','controls','lore','magic','court','towns','districts','field','trade','tomb','sanctum','story','help')]
 paras=[v.get_text(' ',strip=True) for g in guides for v in g.select('p,li') if not v.find_parent('details') and len(v.get_text(strip=True))>65]
 assert len(d.select('.spell'))==2172 and len(d.select('#anime-wiki details[id^=arc-]'))==12
 assert len(d.select('#towns details[id^=town-]'))==50 and len(d.select('#officers details[id^=officer-]'))==44
 assert len(d.select('#story details[id^=episode-]'))==12
 title=[v for v in d.select('.chapter')];print('chapters',len(title),'images',len(imgs),'skills',len(d.select('.spell')),'core paragraphs',len(paras),'estimated grade',readscore(' '.join(paras)))
 print('By topic',[(g['id'],readscore(' '.join(p.get_text(' ',strip=True) for p in g.select('p,li') if not p.find_parent('details') and len(p.get_text(strip=True))>65))) for g in guides])
 print('Fields',path.stat().st_size)
if __name__=='__main__':check()

