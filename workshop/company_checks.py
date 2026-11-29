from company_build import *
import json,re
from urllib.parse import unquote
def verify():
 archive=folder/'Court of Nazarick.w3x'
 h=opened(archive);p=folder/'audit-entry'
 assert extract(h,b'(listfile)',str(p),0);files=p.read_text().splitlines();names={n.lower() for n in files}
 assert extract(h,b'war3map.imp',str(p),0)
 imp=p.read_bytes();records=imp[8:].split(b'\0')[:-1];assert len(records)==int.from_bytes(imp[4:8],'little')
 for rec in records:
  if rec[1:].lower().startswith((b'retinue\\',b'court\\',b'replaceabletextures\\')):assert rec[1:].decode().lower() in names,rec
 assert extract(h,b'war3map.w3a',str(p),0);a={r[1]:{v[0]:v[4] for v in r[2]} for r in parse(p.read_bytes(),True)[1]}
 assert extract(h,b'war3map.w3u',str(p),0);u={r[1]:{v[0]:v[4] for v in r[2]} for r in parse(p.read_bytes())[1]}
 assert extract(h,b'war3map.j',str(p),0);script=p.read_text(encoding='utf8')
 assert 'CQrun' not in script and 'CVrun' not in script
 assert extract(h,b'war3map.wct',str(p),0);wct=p.read_bytes();assert enc(script[script.index('function NzSay '):script.index('function InitCustomTriggers ')].strip())+b'\0' in wct
 assert cl(h);definitions=set()
 guide=(folder/'Court of Nazarick Field Guide.html').read_text(encoding='utf8')
 data=json.loads(guide.split('const roster=',1)[1].split(';const sel=',1)[0])
 for j,kit in enumerate(kits):
  raw=kit['raw'];row=u[raw];assert row['umdl'].lower() in names and row['uico'].lower() in names
  for k,(name,shape,ops) in enumerate(kit['moves']):
   id=spellid(j,k);obj=a[id];assert id not in definitions;definitions.add(id)
   assert obj['Ncl2']=={'p':2,'s':0,'a':1,'t':1}[shape] and obj['Ncl6']==orderlist[shape][k%4]
   assert obj['anam']==name and obj['ahky']=='QWER'[k%4] and obj['aub1'].startswith(desc(ops))
   assert obj['aart'].lower() in names and obj['aart'].replace('CommandButtons\\BTN','CommandButtonsDisabled\\DISBTN').lower() in names
   assert (id in row['uabi'].split(','))==(k<4)
   assert data[j+1][2][k//4][1][k%4][:2]==[name,desc(ops)]
   assert f"'{raw}',{k if k<4 else 40+k},'{id}'" in script,id
 assert len(definitions)==352
 print(f'{len(files)} files, {sum(n.endswith(".mdx") for n in names)} MDX, {sum(n.endswith(".blp") for n in names)} BLP; 352 command definitions, orders, icons, guide descriptions, GUI custom script and 44 default loadouts match.')
 # A real DOM smoke test switches the same controls used in the installed offline field guide.
 probe=guide.replace('</html>',"""<script>const selector=document.querySelector('#people');selector.value=11;selector.dispatchEvent(new Event('change'));let a=document.querySelectorAll('.power').length;let imgs=document.querySelectorAll('.skillart').length;const searchBox=document.querySelector('#search');searchBox.value='Tongue Snare';searchBox.dispatchEvent(new Event('input'));document.title='verified-'+[selector.length,a,imgs,document.querySelectorAll('.power').length,document.querySelector('.power strong')?.textContent].join('-');</script></html>""")
 (folder/'guide-probe.html').write_text(probe,encoding='utf8')
if __name__=='__main__':verify()

