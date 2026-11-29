from plan import *
from facades import models
from streets import city,runtime,data as streetdata,geometry
import re
from collections import Counter
from scipy.spatial import cKDTree
candidate=work/'settlements.tmp'
raw=lambda n:'vS%02d'%models.index(n)
pattern=re.compile(r"set u=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'(tH\d\d)',([-\d.]+),([-\d.]+),([-\d.]+)\)")
def terrain():
 e=bytearray((inputs/'war3map.w3e').read_bytes());start=len(e)-481*481*7
 a=np.frombuffer(e,np.uint8,offset=start).reshape(481,481,7)
 yy,xx=np.mgrid[:481,:481];X=xx*128-30720;Y=yy*128-30720;before=a.copy()
 def paint(mask,tile):
  mask &= (a[:,:,4]&0xc0)==0
  a[:,:,4][mask]=(a[:,:,4][mask]&0xf0)|tile
 def line(x,y,p,q,width,tile):
  dx,dy=q[0]-p[0],q[1]-p[1];t=np.clip(((x-p[0])*dx+(y-p[1])*dy)/max(1,dx*dx+dy*dy),0,1)
  paint((x-p[0]-dx*t)**2+(y-p[1]-dy*t)**2<=width**2,tile)
 for r in city:
  cx,cy=centers[r];x=X-cx;y=Y-cy
  if r==0:
   for lo,hi,yl,yh in [(-1780,-980,600,1370),(-1420,-735,-1410,-995),(-550,230,855,1460)]:
    m=(x>lo)&(x<hi)&(y>yl)&(y<yh);paint(m,11);paint(m&(((x+.18*y)//140%2)==0),0)
   for p,q in [((-1480,-740),(0,0)),((0,0),(875,-720)),((0,0),(-733,1200)),((875,-720),(1500,-820))]:line(x,y,p,q,94,1)
  if r==1:
   dist=np.hypot(x,y)
   for rad in (950,1580,2250):paint(abs(dist-(rad-128))<68,6)
   for p,q in [((-2150,0),(2100,0)),((0,-2130),(0,2100)),((0,0),(-1450,1200)),((0,0),(990,860))]:line(x,y,p,q,107,6)
   paint(((x+1550)/510)**2+((y-1300)/420)**2<1,7)
   line(x,y,(-1950,1080),(-1190,1520),65,6)
  if r==6:
   line(x,y,(-1450,-1220),(-880,1260),151,6);line(x,y,(-1040,1050),(1440,180),143,8)
   paint((abs(x+950)<418)&(abs(y-1030)<284),8)
   for p,q in [((-1200,-850),(780,-1220)),((450,730),(860,-1290)),((800,-1250),(1840,0))]:line(x,y,p,q,99,1)
   paint(((x-1420)/440)**2+((y-190)/265)**2<1,6)
 from river import apply
 apply(e,a)
 changes=np.any(before!=a,axis=2)
 (out/'war3map.w3e').write_bytes(e);return int(changes.sum())
def build():
 assert livehash()==(work/'input.sha256').read_text()
 s=(inputs/'war3map.j').read_text(encoding='utf8');units=parse((inputs/'war3map.w3u').read_bytes());ud={v[1]:v for v in units[1]}
 b=bytearray((inputs/'war3mapUnits.doo').read_bytes());scene=[];backup=[];stats=Counter();ordinal=0
 # Preserve the native scenery unit template and its editor presence. Identification
 # uses both the FourCC and the original world coordinates.
 for model in models:
  key=raw(model);assert key not in ud
  row=(ud['tH00'][0],key,list(ud['tH00'][2]));patchrow(row,'unam',3,re.sub(r'(?<!^)([A-Z])',r' \1',model));patchrow(row,'umdl',3,'Townscape\\'+model+'.mdl');units[1].append(row)
 def replace(m):
  nonlocal ordinal
  j=ordinal;ordinal+=1;old=m[1];n=names[int(old[2:])];x,y=float(m[2]),float(m[3]);model=None
  key_text=m[0]
  delta=(round(x-centers[6][0]),round(y-centers[6][1]))
  fixes={('Alehouse',374,-1844):(222,-2122),('Storehouse',86,-1448):(118,-1304),('Quay',604,-1676):(605,-1358)}
  if (n,*delta) in fixes:
   matchpos=[q.start() for q in re.finditer(old.encode(),b) if q.start()+111<=len(b) and math.dist(struct.unpack_from('<ff',b,q.start()+8),(x,y))<.12]
   assert len(matchpos)==1,(n,delta)
   dx,dy=fixes[n,*delta];x=centers[6][0]+dx;y=centers[6][1]+dy
   struct.pack_into('<ff',b,matchpos[0]+8,x,y)
   key_text=key_text.replace(','+m[2]+','+m[3]+',',f',{x}.,{y}.,')
  scene.append((x,y,n))
  if math.hypot(x-centers[0][0],y-centers[0][1])<2500:
   model={'GardenWell':'CarneWell','Lookout':'WatchHut','Croft':'VillageHome','Steading':'HarvestBarn'}.get(n)
   if j==156:model='HerbHouse'
  elif math.hypot(x-centers[1][0],y-centers[1][1])<2850:
   model={'Guildhall':'AdventurersGuild','Crypt':'BurialChapel','RoyalGate':'RingGate','Apothecary':'ApothecaryShop','MarketStall':'MarketCloth'}.get(n)
  elif math.hypot(x-centers[6][0],y-centers[6][1])<2750:
   model={'Keep':'RoyalResidence','Palazzo':'RoyalGallery','Guildhall':'BlueRoseHouse','Cloister':'ReliefCloister','Storehouse':'CanalDepot','MarketStall':'MarketCloth'}.get(n)
  if not model:return key_text
  candidates=[k.start() for k in re.finditer(old.encode(),b) if k.start()+111<=len(b) and math.dist(struct.unpack_from('<ff',b,k.start()+8),(x,y))<.12]
  assert len(candidates)==1,(model,x,y,candidates);off=candidates[0];backup.append(bytes(b[off:off+111]));b[off:off+4]=raw(model).encode();stats[model]+=1
  factor=1.48 if model=='RoyalResidence' else 1.19 if model in ('AdventurersGuild','BlueRoseHouse','BurialChapel') else 1.
  if factor!=1.:
   origscale=struct.unpack_from('<fff',b,off+24);struct.pack_into('<fff',b,off+24,*[v*factor for v in origscale])
  return key_text.replace("'"+old+"'","'"+raw(model)+"'")
 s=pattern.sub(replace,s);assert ordinal==689
 for landmark,factor in [('RoyalResidence',1.48),('AdventurersGuild',1.19),('BlueRoseHouse',1.19),('BurialChapel',1.19)]:
  scpat=r"('"+raw(landmark)+r"',.*?\n[^\n]*\n\s*call SetUnitScale\(u,)([\d.]+),([\d.]+),([\d.]+)"
  s,nsc=re.subn(scpat,lambda m:m[1]+','.join(f'{float(v)*factor:.3f}' for v in m.groups()[1:]),s);assert nsc>0
 # New details stay out of streets, preplaced structures, and actor staging points.
 def detail(model,r,dx,dy,ang,scale,clear):
  x,y=centers[r];x+=dx;y+=dy
  if min(math.hypot(x-a,y-c) for a,c,_ in scene)<clear:return
  cellx,celly=(int(x)+30720)//32,(int(y)+30720)//32
  if path[celly,cellx]&2:return
  scene.append((x,y,model));extra.append((model,x,y,ang,scale))
 path=np.frombuffer((inputs/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920);extra=[]
 for j in range(5):
  for k in range(4):
   for cx,cy in [(-1750,545),(-1400,-1440),(-605,820)]:detail('BarleyBed',0,cx+114*j,cy+86*k,8,.91,62)
 for j in range(10):
  for side in (-1,1):detail('YewParterre',6,-965+(j-5)*85,1000+side*190,1,1.,74)
 for j in range(5):
  for k in range(4):detail('BurialRow',1,-1930+j*123,1510+k*81,22,1.,63)
 new=[];assert max(struct.unpack_from('<i',v,107)[0] for v in backup)<30000
 from river import fill_rings,bed,skin_code
 fill_rings(scene,detail)
 from frontage import plots
 plots(scene,extra,s,path)
 for bridge in (399,1167):extra.append(('CapitalBasinBridge',centers[6][0]+bridge,centers[6][1]+round(bed(bridge)),4,1.6))
 for j,(model,x,y,ang,sc) in enumerate(extra):
  v=bytearray(backup[0]);v[:4]=raw(model).encode();struct.pack_into('<7f',v,8,x,y,0.,math.radians(ang),sc,sc,sc);struct.pack_into('<i',v,107,41800+j)
  b.extend(v);new.extend([f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw(model)}',{x}.,{y}.,{ang}.)",f'call BlzSetUnitFacingEx(u,{ang}.)',f'call SetUnitScale(u,{sc},{sc},{sc})']);stats[model]+=1
 struct.pack_into('<I',b,12,struct.unpack_from('<I',b,12)[0]+len(extra));(out/'war3mapUnits.doo').write_bytes(b);(out/'war3map.w3u').write_bytes(pack(units))
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
 funcs=[]
 for j in range(0,len(new),60):funcs.append('function StreetDetail'+str(j)+' takes nothing returns nothing\nlocal unit u\n'+'\n'.join(new[j:j+60])+'\nset u=null\nendfunction\n')
 edit('function TownBlock0 takes',''.join(funcs)+'function TownBlock0 takes')
 edit('    call ExecuteFunc("TownBlock0")','\n'.join('    call ExecuteFunc("StreetDetail'+str(j)+'")' for j in range(0,len(new),60))+'\n    call ExecuteFunc("TownBlock0")')
 edit('function DCEnd takes',skin_code()+streetdata()+runtime+'\nfunction DCEnd takes')
 edit('    call RemoveSavedInteger(udg_NzLedger,-11000,i)\n','    call StreetDepart(r)\n    call RemoveSavedInteger(udg_NzLedger,-11000,i)\n')
 edit('    call SaveBoolean(udg_NzLedger,k,3,levy)\n    if','    call SaveBoolean(udg_NzLedger,k,3,levy)\n    call StreetArrive(r,i,levy)\n    if')
 edit('    set delta=delta+affinity\n    call SaveInteger(udg_NzLedger,50+r,31,stock)','    set delta=delta+affinity\n    call SaveInteger(udg_NzLedger,50+r,31,stock)\n    call StreetOutcome(r,levy)')
 edit('            set report=NzName(i)+" collected two stores','            call StreetOutcome(r,true)\n            set report=NzName(i)+" collected two stores')
 balance='        call SaveInteger(udg_NzLedger,50+r,31,IMinBJ(99,stock+IntegerTertiaryOp(talent==6,4,2)))'
 edit(balance,balance+'\n        call StreetOutcome(r,false)')
 edit('    if s=="-cmds" or s=="-commands" or s=="-help" then','''    if cmd=="-streets" or cmd=="-provisions" then
        if (n==1 or n==2 or n==7) and arg==I2S(n) and DCArg(s,2)=="" then
            if cmd=="-streets" then
                call StreetReport(n-1)
            else
                call StreetSupply(n-1)
            endif
        else
            call NzSay("Use "+cmd+" 1 for Carne, 2 for E-Rantel, or 7 for the royal capital.")
        endif
    elseif s=="-cmds" or s=="-commands" or s=="-help" then''')
 edit('    call AtlasSeed()','    call AtlasSeed()\n'+'\n'.join(f'    call ExecuteFunc("StreetSeed{r}")' for r in city)+'\n    call TimerStart(CreateTimer(),23.,true,function StreetRhythm)\n    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Three living settlements","Use -dispatch to send an officer. Type -streets 1 for Carne, 2 for E-Rantel or 7 for the royal capital. Aid opens the local counter. Bring Ainz near the commission office and use -provisions followed by the district number. A successful levy closes it again.","ReplaceableTextures\\\\\\\\CommandButtons\\\\\\\\BTNTownHall.blp")')
 from kingdom import extend
 from watch import integrate
 s=integrate(extend(s))
 s=s.replace('    call ExecuteFunc("StreetSeed0")','    call StreetWardrobe(0)\n    call StreetWardrobe(1)\n    call StreetWardrobe(6)\n    call ExecuteFunc("StreetSeed0")')
 jp=out/'war3map.j';jp.write_bytes(enc(s));compilej(jp)
 wc=(inputs/'war3map.wct').read_bytes();a=wc.index(b'function NzSay ');body=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+bytes(1);(out/'war3map.wct').write_bytes(wc[:a-4]+i(len(body))+body)
 tx=terrain();imports=(inputs/'war3map.imp').read_bytes();arts=list(art.glob('*'));paths=[str(p.relative_to(out)) for p in arts];assert not any(z(p) in imports for p in paths)
 (out/'war3map.imp').write_bytes(imports[:4]+i(struct.unpack_from('<I',imports,4)[0]+len(paths))+imports[8:]+b''.join(b'\r'+z(p) for p in paths))
 shutil.copyfile(active,candidate);h=opened(candidate,False)
 try:
  for p in out.rglob('*'):
   if p.is_file():assert add(h,str(p),str(p.relative_to(out)).encode(),0x80000200,2,2),p
 finally:cl(h)
 (work/'summary.json').write_text(json.dumps({'objects':stats,'newPlacements':len(extra),'terrain':tx}));print(stats,len(extra),tx)
if __name__=='__main__':build()

