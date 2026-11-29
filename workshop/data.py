from catalog import *
from objects import *
import re,math
def ini(name):
 out={}
 for ln in Path(name+'.ini').read_text(encoding='utf-8-sig').splitlines():
  if ln.startswith('['): row={};out[ln[1:-1]]=row
  elif '=' in ln:
   k,v=ln.split('=',1); row[k]=v.strip('"').replace('\\\\','\\')
 return out
U=ini('unit'); A=ini('ability')
def byname(name):return next(k for k,v in U.items() if v.get('name','').casefold()==name.casefold())
out=Path('mod');out.mkdir(exist_ok=True)
ut=parse(Path('base/war3map.w3u').read_bytes());at=[[],[]]
def edit(row,key,t,val,lev=0):
 mods=row[2]; mods[:]=[m for m in mods if (m[0],m[2])!=(key,lev)]
 mods.append((key,t,lev,0,val,row[0]))
def obj(parent,code,fields):
 assert parent in U,parent
 row=(parent,code,[]);ut[1].append(row)
 for k,v in fields.items():edit(row,k,{str:3,int:0,float:2}[type(v)],v)
 return row
def unit(code):return next(r for r in ut[1] if r[1]==code)
def dset(row,**kw):
 for k,v in kw.items():edit(row,k,{str:3,int:0,float:2}[type(v)],v)
def look(row,ref):
 u=U[ref]; dset(row,umdl=u['file']+'.mdl',uico=u['art'],usnd=u['unitsound'])
def icon(key):
 target='BTN'+key+'.blp'
 for coll in [A,U]:
  for row in coll.values():
   art=row.get('art','')
   if art.lower().endswith(target.lower()):return art
 return A[{'Devotion':'AHad','Avatar':'AHav','Infernal':'AUin','Brilliance':'AHab','Heal':'Ahea','Tornado':'ANto','Defend':'Adef','DarkSummoning':'AUdd','RaiseDead':'Arai','SummonWaterElemental':'AHwe','StoneForm':'Astn','HealingWave':'AOhw'}.get(key,'ANcl')]['art']
def spell(code,title,ic,target,cd,desc,slot,order,key,reach=1200):
 row=('ANcl',code,[]); at[1].append(row)
 for k,v in dict(anam=title,aher=0,alev=1,arac='other',areq='',achd=0,aart=icon(ic),abpx=slot%4,abpy=slot//4,ahky=key,aani='spell',acat='',atat='',aeat='').items():edit(row,k,0 if isinstance(v,int) else 3,v)
 for k,t,v in [('Ncl1',1,0.),('Ncl2',0,target),('Ncl3',0,1),('Ncl4',1,0.),('Ncl5',0,0),('Ncl6',3,order),('aran',1,float(reach)),('acdn',1,float(cd)),('amcs',0,0),('atar',3,'air,ground,friend,enemy,neutral,self,organic,mechanical,hero,nonhero,vulnerable,invulnerable'),('atp1',3,title+' ['+key+']'),('aub1',3,desc+'|n|n|cffffcc00'+str(cd)+' sec cooldown|r')]:edit(row,k,t,v,1)
orders=[
'acidbomb','howlofterror','doom','roar',
'shockwave','thunderbolt','chainlightning','rainoffire',
'flamestrike','blizzard','silence','inferno',
'thunderclap','blink','massteleport','clusterrockets',
'summonfactory','ward','flamestrike','fanofknives',
'acidbomb','forkedlightning','carrionswarm','monsoon',
'avatar','divineshield','immolation','faeriefire',
'healingwave','summonfactory','breathoffrost','farsight',
'windwalk','metamorphosis','entanglingroots','drain',
'volcano','stomp','taunt','purge']
assert len(orders)==40 and all(len(set(orders[j:j+4]))==4 for j in range(0,40,4))


codes=[]; cool={}
for b,(label,spells) in enumerate(books):
 for j,(n,ic,t,c,d) in enumerate(spells):
  code=f'Az{b}{j}';codes.append(code);cool[code]=c
  spell(code,n,ic,t,c,d,8+j,orders[4*b+j],'QWER'[j],30000 if n in ('Gate','Greater Teleportation') else 1900)
spell('AzBK','Open Grimoire','SpellBook',0,0,'Choose a grimoire page. Your prepared spells occupy Q, W, E and R.',6,'berserk','B')
spell('AzGT','Call Nazarick','DarkSummoning',0,0,'Recall a named ally, open an army gate or muster the entire court.',7,'starfall','V')
hero=unit('U000'); dset(hero,uhab='',uabi='AInv,AzBK,AzGT',uhpm=150000,uhpr=400.,umpm=50000,umpr=120.,ua1b=3800,ua1r=850,ua1c=1.25,ucpt=.25,ucbs=.35,usca=1.48)
castmodels=['Ewar','earc','Edem','Ucrl','Utic','Uvng','Hpal','Npbm']
# Agile huntress, staff wielder, armored sentinel, demon, vampire, martial artist and shapeshifter.
castmodels[2]='edot';castmodels[5]='Nbrn';castmodels[7]='nfod'
for j,(code,n,ic,t,c,d) in enumerate(guard):
 r=unit(code); sc=f'Ag0{j}';spell(sc,n,ic,t,c,d,7,['fanofknives','acidbomb','flamestrike'][t],'F')
 look(r,castmodels[j]);dset(r,uabi='AInv,'+sc,ucpt=.27,ucbs=.4,utub=d)
 if code=='E000':
  dset(r,ua1w='missile',ua1r=650,ua1m=U['earc']['missileart_1'],ua1z=1100,ua1g='air,ground,structure,ward,debris,item')
 if code=='N001':dset(r,uclr=135,uclg=205,uclb=255)
 if code=='E003':dset(r,uclr=255,uclg=160,uclb=184)
for j,(n,ref,ic,sig,si) in enumerate(maids):
 sc=f'Am0{j}'
 dt=[(0,'Shatter nearby foes in melee range.'),(2,'Restore life to allies in a 480-radius circle.'),(1,'Two successive lightning hits strike one enemy.'),(1,'Hit one distant enemy for 4,800 damage.'),(1,'Corrode a target with three delayed hits.'),(2,'Release three insect guardians at the chosen point.')][j]
 spell(sc,sig,si,dt[0],7,dt[1],7,['fanofknives','acidbomb','flamestrike'][dt[0]],'F',1600)
 r=obj('Ewrd',f'EM0{j}',dict(unam='Pleiades Battle Maid',upro=n,upru=1,uhab='ANcr,AHds,AEtq,AEsv',uabi='AInv,'+sc,uhpm=5200,ua1b=180,ucpt=.26,utub=dt[1]))
 look(r,ref)
 if j in (1,2,3,5):dset(r,ua1w='missile',ua1r=650,ua1m=U[ref]['missileart_1'],ua1z=1200)
def nonhero(raw,parent,name,hp,dam,ab,description):
 assert all(a in A for a in ab.split(',') if a),(raw,ab)
 r=obj(parent,raw,dict(unam=name,utip=name,utub=description,uhpm=hp,ua1b=dam,uhpr=8.,uabi=ab,ufoo=0,usca=1.10,ubdg=0))
 return r
for raw,name,ref,ic,role,ab in extras:nonhero(raw,ref,name,7600 if raw!='NZ02' else 45000,360 if raw!='NZ02' else 1850,ab,role)
for raw,name,ref,ic,hp,dam,ab in troops+foes:
 r=nonhero(raw,ref,name,hp,dam,ab,name+' | '+ ('Encounter leader' if raw.startswith('nzB') else 'Nazarick legion'))
 if raw in ('nzD8','nzB8'):dset(r,usca=2.35 if raw=='nzD8' else 1.65)
 if raw in ('nzD1','nzD8','nzD7','nzD9','nzB8'):
  look(r,{'nzD1':'Udea','nzD8':byname('Ancient of War') if False else 'efon','nzD7':'uskm','nzD9':'hgry','nzB8':'hgry'}[raw])
 if raw=='nzD8':dset(r,uclr=82,uclg=48,uclb=70,ua1r=190)
 if raw=='nzD7':dset(r,ua1w='missile',ua1r=720,ua1m=U['Uktl']['missileart_1'],ua1z=950)
 if raw in ('nzB8','nzD9'):dset(r,uclr=255,uclg=235,uclb=158)
 if raw=='nzB4':dset(r,upro='Shalltear Bloodfallen',upru=1)
assert len({row[1] for row in ut[1]})==len(ut[1])
for ext,tables,lv in [('w3u',ut,False),('w3a',at,True)]:
 data=pack(tables,lv);assert pack(parse(data,lv),lv)==data;(out/('war3map.'+ext)).write_bytes(data)






