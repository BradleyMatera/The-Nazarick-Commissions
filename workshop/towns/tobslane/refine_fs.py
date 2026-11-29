from project_fs import *
def edit(file,reps):
 p=here/file;s=p.read_text(encoding='utf8')
 for a,b in reps:
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
edit('life_fs.py', [("'sE21','tU01'","'sE17','sE25'"),("'tU02','wC01'","'wC14','wC06'"),("'tU22','hmpr'","'sE28','tU22'"),(" change('function StreetCity takes',''.join(definitions)+code+",''' # Preserve the existing commission actors, object types, owners and click handlers while fitting the old native buildings to these streets.
 for r,theme in [(2,['RefugeKitchen','StoneDrums','MossKnoll']),(8,['PilgrimHospice','GateChapel','VotiveTower'])]:
  name='FSOutfit'+str(r)
  a=['local group g=CreateGroup()','local unit u','local integer id',f'call GroupEnumUnitsInRange(g,NzRegionX({r}),NzRegionY({r}),2500.,null)','loop','set u=FirstOfGroup(g)','exitwhen u==null','call GroupRemoveUnit(g,u)','set id=GetUnitTypeId(u)','if BlzGetUnitSkin(u)==id and GetOwningPlayer(u)!=Player(5) then']
  lookup=[('hhou htow hkee hcas hbar hlum hbla otto ogre ostr owtw oalt orbr etol emow eaom eshy edob nfoh nmoo nfnp nfsp nfrt nefm nmer ngme ntav nmrk nvlk nmh0 nmh1',theme[0]),('harm halt hgra hvlt hshy hwtw hgtw hctw nfoa nfnt nfta ntt1 ntt2 ntt3 ntt4 nntg nmgv',theme[1]),('hars hhat hwtw nwad nwat eate hrat ndfl nfrm hvsh ujrd',theme[2])]
  used=set()
  for j,(ids,model) in enumerate(lookup):
   keys=[key for key in ids.split() if key not in used];used.update(keys)
   a+= [('if ' if j==0 else 'elseif ')+' or '.join("id=='"+key+"'" for key in keys)+' then',f"call BlzSetUnitSkin(u,'{raw(model)}')"]
  a+= ['endif','endif','endloop','call DestroyGroup(g)','call DestroyTimer(GetExpiredTimer())','set u=null','set g=null'];definitions.append(fn(name,a))
 change('function StreetCity takes',''.join(definitions)+code+'''),("+'\\n    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,\"Tob", "+'\\n    call TimerStart(CreateTimer(),2.15,false,function FSOutfit2)\\n    call TimerStart(CreateTimer(),2.25,false,function FSOutfit8)\\n    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,\"Tob")])
edit('models_fs.py',[('if canopy:rock(u,v,h-12*s,42*s,33*s,7+j%2*6)', '''if canopy:
    # Flatten overlapping leaf sprays and give the outer canopy an irregular, serrated silhouette.
    for k in range(10):
     a=k*tau/10+.35*j;lx=u+cos(a)*24*s;ly=v+sin(a)*24*s;lz=h+(k%3*4-3)*s
     hue=7 if (j+k)%3 else 13
     pts=[(lx+24*s*cos(a+q*tau/8)*(1 if q%2 else .84),ly+19*s*sin(a+q*tau/8),lz+(2 if q%2 else -3)*s) for q in range(8)]
     for q in range(8):m.face([pts[q-1],pts[q],(lx-2*s,ly+2*s,lz+10*s)],hue)
     for q in range(3):
      tip=a+q*.63;mx=lx+18*s*cos(tip);my=ly+16*s*sin(tip)
      m.face([(mx-5*s,my,lz+1*s),(mx+8*s*cos(tip),my+9*s*sin(tip),lz-6*s),(mx+4*s,my+3*s,lz+3*s)],hue)'''),('B(0,40,0,99,5,58,15)','''B(0,40,0,111,8,69,15)
   for side in (-1,1):
    for j in range(4):
     x=side*(47+j*9);beam((x,15,70-j*8),(side*(36+j*11),-17,49-j*9),3.5,0)
    beam((side*81,-5,3),(side*44,25,40),7,2)
   for j in range(5):beam((-39+j*15,-30,1),(-47+j*19,27,5),2.1,11)''')])
edit('land_fs.py',[('  if r==2:\n   shade=', '  paint(((x/2380)**2+(y/1940)**2<1)&((a[:,:,4]&15)==15),4 if r==2 else 5)\n  if r==2:\n   shade='),(" # Give substantial structures",''' # Shorten only the foreground trees obscuring the hollow and the goblin approach. Their roots and collision stay at their original coordinates.
 dd=bytearray((inp/'war3map.doo').read_bytes());treechanges=[]
 for ptr in range(16,len(dd)-8,50):
  x,y=struct.unpack_from('<ff',dd,ptr+8)
  if dd[ptr:ptr+4]!=b'LTlt':continue
  dx=x-centers[2][0];dy=y-centers[2][1]
  if ((dx+1520)/340)**2+((dy+910)/245)**2<1 or ((dx+1220)/220)**2+((dy-1060)/240)**2<1:
   sc=struct.unpack_from('<fff',dd,ptr+24);struct.pack_into('<fff',dd,ptr+24,sc[0]*.62,sc[1]*.62,sc[2]*.47);treechanges.append(ptr)
 assert treechanges;(out/'war3map.doo').write_bytes(dd)
 # Give substantial structures'''),('tiles=tiles,heroes=heroes','tiles=tiles,heroes=heroes,trees=treechanges')])

