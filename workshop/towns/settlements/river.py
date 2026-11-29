from plan import *
def bed(x):
 return -1680.+.072*(x-700.)
def pool(x,y):
 # The two causeways remain level from bank to bank, including their approaches.
 return ((x>-390)&(x<270)|(x>527)&(x<1035)|(x>1297)&(x<1925))&(np.abs(y-bed(x))<183)
def apply(e,a):
 sy,sx=np.mgrid[:481,:481];X=sx*128-30720;Y=sy*128-30720
 cx,cy=centers[0];x=X-cx;y=Y-cy
 grass=(abs(x)<2050)&(abs(y)<1650)&((a[:,:,4]&15)==15)&((a[:,:,4]&0xc0)==0)
 a[:,:,4][grass]=np.where((np.sin(x[grass]/345)+np.cos(y[grass]/280))<-.70,5,4)
 cx,cy=centers[6];x=X-cx;y=Y-cy
 plaza=((abs(x+970)<540)&(abs(y-1320)<320))|((abs(x+970)<184)&(y>560)&(y<=1050))
 dry=(a[:,:,4]&0xc0)==0;plaza&=dry
 a[:,:,4][plaza]=(a[:,:,4][plaza]&0xf0)|8
 rise=np.clip(1-((x+970)/880.)**2-((y-1310)/620.)**2,0,1)*182*dry
 height=(a[:,:,0].astype(int)+256*a[:,:,1].astype(int)+rise).astype(int)
 a[:,:,0]=height%256;a[:,:,1]=height//256
 wet=pool(x,y);bank=(x>-480)&(x<1990)&(abs(y-bed(x))<280)&~wet
 a[:,:,4][bank]=(a[:,:,4][bank]&0xf0)|6
 val=np.where(abs(y-bed(x))<114,7480,7610)
 a[:,:,0][wet]=val[wet]%256;a[:,:,1][wet]=val[wet]//256
 a[:,:,2][wet]=239;a[:,:,3][wet]=32;a[:,:,4][wet]=64+14
 a[:,:,6][wet]=(a[:,:,6][wet]&0xf0)|2
 wp=bytearray((inputs/'war3map.wpm').read_bytes());p=np.frombuffer(wp,np.uint8,offset=16).reshape(1920,1920)
 yy,xx=np.mgrid[:1920,:1920];wx=xx*32+16-30720-cx;wy=yy*32+16-30720-cy
 old=p.copy();interior=pool(wx,wy)
 p[interior]|=2|8
 from frontage import masks
 cross,footprints=masks()
 p[cross]&=253
 p[footprints]|=2|8
 (out/'war3map.wpm').write_bytes(wp)
 return int(wet.sum())
def fill_rings(scene,add):
 cx,cy=centers[1]
 for radius in (950,1580,2250):
  count=round(2*math.pi*radius/215)
  for k in range(count):
   ang=math.tau*k/count;x,y=radius*math.cos(ang),radius*math.sin(ang)
   if min(abs(x),abs(y))<220:continue
   if any(math.hypot(x+cx-px,y+cy-py)<162 for px,py,_ in scene):continue
   add('WallArch',1,round(x),round(y),round(math.degrees(ang)+90),1.06,118)
def skin_code():
 # Only the original district units change appearance. Raw IDs, orders, owner, food,
 # attacks, production and named heroes continue through the original systems.
 skins={0:{'hhou':'VillageHome','htow':'VillageHall','ogru':'nzDD','orai':'sE23','og rk'.replace(' ',''):'sE21','nvil':'wC00','nvlw':'wC14'},1:{'hhou':'ApothecaryShop','htow':'GuildOffice','halt':'RingGate','eate':'BurialChapel','nvil':'wC01','nvlw':'wC07'},6:{'htow':'RoyalGallery','hhou':'ReliefCloister','hbar':'CanalDepot'}}
 from facades import models
 code='function StreetWardrobe takes integer r returns nothing\nlocal group g=CreateGroup()\nlocal unit u\nlocal integer id\ncall GroupEnumUnitsInRange(g,NzRegionX(r),NzRegionY(r),2450.,null)\nloop\nexitwhen FirstOfGroup(g)==null\nset u=FirstOfGroup(g)\ncall GroupRemoveUnit(g,u)\nset id=GetUnitTypeId(u)\n'
 for k,(r,types) in enumerate(skins.items()):
  code+=('if' if not k else 'elseif')+f' r=={r} then\n'
  for j,(old,n) in enumerate(types.items()):
   skin='vS%02d'%models.index(n) if n in models else n
   code+=('if' if not j else 'elseif')+f" id=='{old}' and BlzGetUnitSkin(u)==id then\ncall BlzSetUnitSkin(u,'{skin}')\n"
   # Collision and base structure food stay on the original unit.
   if old=='ogru' or old=='ogrk':code+='call SetUnitScale(u,.83,.83,.83)\n'
  code+='endif\n'
 return code+'endif\nendloop\ncall DestroyGroup(g)\nset g=null\nset u=null\nendfunction\n'

