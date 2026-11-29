from house_archive import *
from html.parser import HTMLParser
from tempfile import TemporaryDirectory
import hashlib
def verify():
 selected=['N000']+list(PAT);prime()
 with TemporaryDirectory(dir=H) as t:
  orig=opened(baseline);new=opened(H/'candidate.tmp')
  try:
   def read(h,n):
    dest=Path(t)/'entry';assert extract(h,n.encode(),str(dest),0),n;return dest.read_bytes()
   old=set(read(orig,'(listfile)').decode().splitlines());now=set(read(new,'(listfile)').decode().splitlines());assert old<=now
   edited={k for k in old if k in ('war3map.j','war3map.wct','war3map.w3u','war3map.imp','Forge\\N000.mdx','Forge\\N001.mdx','(listfile)','(attributes)')}
   for k in old-edited:assert read(orig,k)==read(new,k),k
   data=parse(read(new,'war3map.w3u'));ids={r:v for p,r,v in data[1]};assert len(ids)==len(data[1])
   for raw in selected:
    def val(r,tag):return next(f[4] for f in ids[r] if f[0]==tag)
    path=val(raw,'umdl');disk=(assets/(raw+'.mdx')).read_bytes();assert read(new,path)==disk
    src=dict(chunks(disk));assert len(src[b'SEQS'])%132==0 and src[b'SEQS'][17*132:17*132+17].startswith(b'Spell Special One')
    assert src[b'SEQS'][17*132+80:17*132+88]!=src[b'SEQS'][18*132+80:18*132+88]
    j=next(v['index'] for v in rows if v['raw']==raw);assert val('hL%02d'%j,'umdl')=='Cast\\'+raw+'.mdx'
    for n in range(0,len(src[b'TEXS']),268):
     name=src[b'TEXS'][n+4:n+264].split(b'\0')[0].decode()
     if name.startswith(('Forge\\','House\\')):assert name in now,name
    rig='sorceress' if raw=='N000' else PAT[raw][0];original=dict(chunks((C/'studio/references'/(rig+'.mdx')).read_bytes()));assert all(src[k]==original[k] for k in (b'PIVT',b'BPOS'))
    def bnames(buf):
     p=0;out=[]
     while p<len(buf):out.append(buf[p+4:p+96]);p+=u32(buf,p)+8
     assert p==len(buf);return out
    assert bnames(src[b'BONE'])==bnames(original[b'BONE']);assert len(list(entries(src[b'GEOS'])))==len(list(entries(original[b'GEOS'])))+(8 if raw in ('E000','E001','H000') else 4)
   assert val('sP03','umdl')==val('N001','umdl')
   j=read(new,'war3map.j');assert j==(H/'candidate.j').read_bytes();assert b'HouseEvidence' not in j and b'NazarickTests' not in j;script=j.decode();custom=enc(script[script.index('function NzSay '):script.index('function InitCustomTriggers ')].strip())+b'\0';assert read(new,'war3map.wct').endswith(custom)
   imp=read(new,'war3map.imp');names=[k[1:].decode() for k in imp[8:].split(b'\0') if k];assert len(names)==u32(imp,4);assert (now-old)<=set(names)
   abilities=parse(read(new,'war3map.w3a'),True);spells={raw:next((f[4] for f in mods if f[0]=='anam'),raw) for _,raw,mods in abilities[1]};folio={}
   for row in rows:
    if row['raw'] not in selected:continue
    fn=script.split('function CompanyArt'+str(row['index'])+' takes',1)[1].split('endfunction',1)[0];ids8=re.findall(r"if id=='(R[wv]..)' then",fn);assert len(ids8)==8
    for k in range(8):assert 'Cast\\'+row['raw']+'V'+str(k)+'.mdx' in now
    folio[row['raw']]=[spells[k] for k in ids8]
   (H/'folio.json').write_text(json.dumps(folio,ensure_ascii=False),encoding='utf8')
   print('Verified',len(old),'original archive paths;',len(now-old),'new paths; all models, materials, four detail meshes, skeleton nodes, spells and editor scripts.')
  finally:cl(orig);cl(new)
if __name__=='__main__':verify()

