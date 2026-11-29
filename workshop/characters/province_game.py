from province_cast import *
import province_arts as arts
from province_command import response
from province_camera import gallery_frame
from nativeforge import chunks as model_chunks
from tempfile import TemporaryDirectory
seed=H/'candidate.tmp';candidate=P/'publish.tmp';manifest=P/'entries.json'
def readfiles():
 assert digest(seed)==(H/'installed.sha256').read_text().strip() and digest(active) in {digest(seed),((P/'installed.sha256').read_text().strip() if (P/'installed.sha256').exists() else '')}
 h=opened(seed)
 try:
  for n in ('war3map.w3a','war3map.w3u','war3map.j','war3map.imp','war3map.wct','(listfile)'):
   assert extract(h,n.encode(),str(P/('old-'+n)),0),n
 finally:cl(h)
def getval(byrow,key,default=''):return next((f[4] for f in byrow[2] if f[0]==key),default)
def scale(raw):
 rig,style=profiles[raw][:2]
 if raw in reserve:return {'nzD8':2.05,'nzB8':1.65,'nzB9':1.16,'nzD6':1.3,'nzD1':1.26,'Dw00':1.35,'Dw01':1.35,'Dw02':1.35,'nzD7':.76,'E006':.92,'rvOF':.8,'rvEC':1.05}.get(raw,1.07)
 if style=='goblin':return .84 if raw in ('NZ31','sE24') else .79
 return {'NZ11':1.12,'NZ12':.95,'NZ13':.67,'NZ14':1.28,'NZ15':1.22,'NZ16':1.12,'NZ17':1.25,'NZ20':.95,'tU18':.78,'tU39':1.18,'tU40':.87,'sE16':.90}.get(raw,{'rider':.78,'hydra':.82,'murloc':1.06,'lich':.88,'ogre':.96,'angel':.94,'guard':.96,'paladin':.94,'archer':.97}.get(rig,1.))
def creature_physics(by):
 # These creatures inherited a flying mount's height and a one-second windup.
 for raw,move in [('sE16','amph'),('nzD5','foot')]:
  patchrow(by[raw],'umvt',3,move)
  patchrow(by[raw],'umvh',2,0.)
  patchrow(by[raw],'umvf',2,0.)
 for raw in ('sE16','nzD5','nzB9'):
  patchrow(by[raw],'umvr',2,.58)
  patchrow(by[raw],'ucpt',2,.32)
  patchrow(by[raw],'ucbs',2,.39)
 patchrow(by['nzB9'],'umvh',2,60.)
 patchrow(by['nzB9'],'umvf',2,25.)

def verb(raw):
 gear=profiles[raw][2];return {'antler':('Lift antlers','Lower the crown'),'scepter':('Lift the scepter','Signal the order'),'mask':('Present the mask','Point the advance'),'sword':('Rising cut','Recover to guard'),'greatsword':('Cleaving stroke','Set the guard'),'fists':('Forward strike','Raise the guard'),'rapier':('Lunging thrust','Withdraw the point'),'jewel':('Display the jewel','Conceal the jewel'),'reed':('Raise the reeds','Bless the water'),'fang':('Snap forward','Guard the flank'),'mace':('Descending blow','Brace the haft'),'shield':('Brace the shield','Shield counter'),'lance':('Level the lance','Recover the point'),'axe':('Hooking cut','Recover the axe'),'book':('Consult the ledger','Present the record'),'sack':('Take the load','Set the load down'),'grain':('Gather the harvest','Bundle the stalks'),'herbs':('Gather a sprig','Prepare a poultice'),'orb':('Focus the orb','Release the spell'),'bow':('Draw and loose','Cover the trail'),'spear':('Spear thrust','Guard the flank'),'twin':('Crossing cut','Reverse blades'),'hammer':('Overhead blow','Brace for impact'),'seal':('Raise the seal','Issue the writ'),'scroll':('Unroll the message','Deliver the order'),'staff':('Staff invocation','Channel and release'),'trail':('Indicate the trail','Signal the party')}.get(gear,('First gesture','Second gesture'))
def buildscript(script,records):
 script=script.replace('call TriggerRegisterPlayerUnitEvent(t,Player(PLAYER_NEUTRAL_PASSIVE),EVENT_PLAYER_UNIT_SPELL_EFFECT,null)\n    call TriggerAddAction(t,function TownCast)','call TriggerRegisterAnyUnitEventBJ(t,EVENT_PLAYER_UNIT_SPELL_EFFECT)\n    call TriggerAddAction(t,function TownCast)')
 fn=r'''function ProvinceMotion takes integer pos,integer slot,unit u returns nothing
    local integer entry=LoadInteger(udg_NzLedger,-21701,pos)
    local integer kind=LoadInteger(udg_NzLedger,-22401,pos)
    local integer id=LoadInteger(udg_NzLedger,-21702,pos)
    local integer skill
    local string caption
    local string fx=""
    if kind==0 then
        if not HaveSavedInteger(udg_NzLedger,GetUnitTypeId(u),0) then
            call ExecuteFunc("CourtLoad"+I2S(id))
        endif
        set skill=LoadInteger(udg_NzLedger,GetUnitTypeId(u),slot)
        set fx=LoadStr(udg_NzLedger,-21705,pos)+I2S(slot)+".mdx"
    elseif kind==1 then
        set skill=LoadInteger(udg_NzLedger,-12100-id,10+slot)
        set fx=LoadStr(udg_NzLedger,-12100-id,14+slot)
    else
        set skill=LoadInteger(udg_NzLedger,-22410-slot,pos)
    endif
    if skill!=0 and HaveSavedInteger(udg_NzLedger,skill,-22425) then
        set fx=LoadStr(udg_NzLedger,skill,-22426)
    endif
    if skill!=0 then
        set caption=GetObjectName(skill)
    else
        set caption=LoadStr(udg_NzLedger,-22403-slot,pos)
    endif
    call SetUnitAnimationByIndex(u,17+slot)
    call BlzFrameSetText(VaultFrame(76),LoadStr(udg_NzLedger,-14600-entry,1)+"  |cffebd4a1"+caption+"|r")
    if fx!="" then
        call NzFx(fx,GetUnitX(u)+78.,GetUnitY(u),.72)
    endif
endfunction
function ProvinceSpell takes nothing returns nothing
    local unit u=GetTriggerUnit()
    local integer pos=LoadInteger(udg_NzLedger,-22400,GetUnitTypeId(u))
    local integer kind=LoadInteger(udg_NzLedger,-22401,pos)
    if pos>0 and kind==3 and HaveSavedInteger(udg_NzLedger,GetSpellAbilityId(),-22425) then
        call ProvinceImpact(u,GetSpellAbilityId(),GetSpellTargetX(),GetSpellTargetY())
    elseif pos>0 and kind==3 then
        call SetUnitAnimationByIndex(u,17+IntegerTertiaryOp(GetSpellAbilityId()==LoadInteger(udg_NzLedger,-22411,pos),1,0))
        call QueueUnitAnimation(u,"stand")
    endif
    set u=null
endfunction
function ProvinceGreeting takes unit u returns nothing
    local integer pos=LoadInteger(udg_NzLedger,-22400,BlzGetUnitSkin(u))
    if pos>0 and LoadInteger(udg_NzLedger,-22401,pos)==2 and GetUnitCurrentOrder(u)==0 then
        call SetUnitAnimationByIndex(u,17+ModuloInteger(LoadInteger(udg_NzLedger,GetHandleId(u),-22405),2))
        call SaveInteger(udg_NzLedger,GetHandleId(u),-22405,1+LoadInteger(udg_NzLedger,GetHandleId(u),-22405))
        call QueueUnitAnimation(u,"stand")
    endif
endfunction
'''
 script=script.replace('function HouseBar takes',arts.runtime+response+fn+'function HouseBar takes',1)
 a=script.index('            call SetUnitAnimationByIndex(u,k-54)');b=script.index('        endif\n    elseif k==73',a)
 script=script[:a]+'            call ProvinceMotion(pos,k-71,u)\n'+script[b:]
 script=script.replace('pos-1+26+IntegerTertiaryOp(k==65,-1,1),26','pos-1+TOTAL+IntegerTertiaryOp(k==65,-1,1),TOTAL').replace('TOTAL',str(len(records)+26))
 script=script.replace('        if officer!=null and GetUnitTypeId(officer)==raw then','        if LoadInteger(udg_NzLedger,-22401,pos)==1 then\n            set officer=LoadUnitHandle(udg_NzLedger,-12000,LoadInteger(udg_NzLedger,-21702,pos))\n        endif\n        if officer!=null and GetUnitTypeId(officer)==raw then')
 script=script.replace('    call SetCameraPosition(x,y)\n    call HouseBar(true)','    if pos>26 then\n        call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,I2R(LoadInteger(udg_NzLedger,-22435,pos)),0.)\n        call SetCameraField(CAMERA_FIELD_ZOFFSET,I2R(LoadInteger(udg_NzLedger,-22436,pos)),0.)\n    endif\n    call SetCameraPosition(x,y)\n    call HouseBar(true)')
 script=script.replace('    call HouseBar(true)','    call HouseBar(true)\n    call BlzFrameSetEnable(VaultFrame(74),LoadInteger(udg_NzLedger,-22401,pos)<=1)\n    call BlzFrameSetText(VaultFrame(74),VaultChoice(LoadInteger(udg_NzLedger,-22401,pos)==1,"Fit resident","Fit officer"))')
 script=script.replace('if officer!=null and GetUnitTypeId(officer)==raw then','if officer!=null and (GetUnitTypeId(officer)==raw or LoadInteger(udg_NzLedger,-22401,pos)==1) then')
 script=script.replace('Summon this officer to the court before fitting a campaign appearance.','This character must be present in the world to change their appearance.')
 script=script.replace('Open the household model gallery','Open the model gallery')
 quest='    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"New World models and actions","In the Sovereign Sanctum, open the Reliquary and select Model gallery. Rotate a specimen and rehearse its two actions. Fit resident changes a district actor in the world. Royals, troop formations and encounter actors have Q and W actions: select a point to aim. Click an idle worker in town to see their trade gesture. The Commission Field Guide shows the roster in play.","ReplaceableTextures\\\\CommandButtons\\\\BTNSelectHeroOn.blp")'
 script=script.replace('    call VaultLayout()',quest+'\n    call VaultLayout()',1)
 script=script.replace('    elseif LoadInteger(udg_NzLedger,GetHandleId(u),-12801)>0 then','    elseif LoadInteger(udg_NzLedger,GetHandleId(u),-12801)>0 then\n        call ProvinceGreeting(u)')
 # Register in short separate calls; the engine sets an operation budget per execution.
 chunks=[];ls=[]
 for num,(raw,rec) in enumerate(records.items(),27):
  kind={'court':0,'city':1,'worker':2,'creature':2}.get(group(raw),3);entry=next(j+1 for j,v in enumerate(catalog) if v['raw']==raw);idx=index[raw]['index']+(1 if kind==0 else 0) if raw in index else 0
  for bank,k,val in [(-21701,num,entry),(-21702,num,idx),(-21703,num,"'"+rec['old']+"'"),(-21704,entry,num),(-22400,"'"+raw+"'",num),(-22401,num,kind)]:
   ls.append(f'    call SaveInteger(udg_NzLedger,{bank},{k},{val})')
  if kind==0:ls.append(f'    call SaveStr(udg_NzLedger,-21705,{num},'+q('Cast\\'+raw+'V')+')')
  if kind>=2:
   for j,txt in enumerate(verb(raw)):
    ls.append(f'    call SaveStr(udg_NzLedger,{-22403-j},{num},'+q(txt)+')')
   for j,sk in enumerate(rec['ability'][:2]):ls.append(f"    call SaveInteger(udg_NzLedger,{-22410-j},{num},'{sk}')")
  dist,lift=gallery_frame(raw,profiles[raw],scale(raw),assets,db,model_chunks,entries,part,np)
  ls.extend([f'    call SaveInteger(udg_NzLedger,-22435,{num},{dist})',f'    call SaveInteger(udg_NzLedger,-22436,{num},{lift})'])
  ls.extend(arts.register(raw,num))
  if (num-26)%12==0:chunks.append(ls);ls=[]
 if ls:chunks.append(ls)
 reg=''.join(jf('ProvinceRegister'+str(j),'nothing','\n'.join(v)) for j,v in enumerate(chunks))
 reg+=jf('ProvinceRegister','nothing','local trigger t=CreateTrigger()\ncall TriggerRegisterAnyUnitEventBJ(t,EVENT_PLAYER_UNIT_SPELL_EFFECT)\ncall TriggerAddAction(t,function ProvinceSpell)\nset t=CreateTrigger()\ncall TriggerRegisterAnyUnitEventBJ(t,EVENT_PLAYER_UNIT_ATTACKED)\ncall TriggerAddAction(t,function ProvinceBattleOrder)\n'+'\n'.join(f'call ExecuteFunc("ProvinceRegister{j}")' for j in range(len(chunks)))+'\nset t=null')
 return script.replace('function VaultInit takes',reg+'function VaultInit takes').replace('    call VaultLayout()','    call ProvinceRegister()\n    call VaultLayout()')
def package():
 readfiles();data=parse((P/'old-war3map.w3u').read_bytes());by={row[1]:row for row in data[1]};oldnames=set((P/'old-(listfile)').read_text().splitlines());seen={v.lower() for v in oldnames};updates={};records={}
 abil=parse((P/'old-war3map.w3a').read_bytes(),True);arts.objects(abil,by);apath=P/'war3map.w3a';apath.write_bytes(pack(abil,True));updates[apath.name]=apath
 for j,raw in enumerate(profiles):
  row=by[raw];previous=getval(row,'umdl')
  old='p%03d'%j;assert old not in by
  skin=(row[0],old,[]);data[1].append(skin)
  if previous:patchrow(skin,'umdl',3,previous)
  patchrow(skin,'unam',3,'Earlier appearance | '+name(raw));oldscale=getval(row,'usca',None)
  if oldscale is not None:patchrow(skin,'usca',1,oldscale)
  mdx=assets/(raw+'.mdx');model='House\\'+mdx.name;patchrow(row,'umdl',3,model);patchrow(row,'usca',1,scale(raw))
  for key in ('uclr','uclg','uclb'):patchrow(row,key,0,255)
  records[raw]={'old':old,'before':previous,'ability':[a for a in getval(row,'uabi').split(',') if len(a)==4 and a not in ('Aloc','AInv')]}
  updates[model]=mdx
  tx=dict(chunks(mdx.read_bytes()))[b'TEXS']
  for off in range(0,len(tx),268):
   path=tx[off+4:off+264].split(bytes(1))[0].decode()
   if path.startswith('House\\') and path.lower() not in seen:
    file=assets/path.split('\\')[1];assert file.is_file(),file;updates[path]=file
 for dest,src in [('nzB5','NZ15'),('nzB7','tU09'),('E004','tU42'),('GSer','tU02')]:
  if dest in by:
   patchrow(by[dest],'umdl',3,'House\\'+src+'.mdx');patchrow(by[dest],'usca',1,scale(src))
 creature_physics(by)
 units=P/'war3map.w3u';units.write_bytes(pack(data));jpath=P/'war3map.j';script=buildscript((P/'old-war3map.j').read_text(encoding='utf8'),records);jpath.write_bytes(enc(script));compilej(jpath)
 wct=(P/'old-war3map.wct').read_bytes();a=wct.index(b'function NzSay ');custom=enc(script[script.index('function NzSay '):script.index('function InitCustomTriggers ')].strip())+bytes(1);wpath=P/'war3map.wct';wpath.write_bytes(wct[:a-4]+i(len(custom))+custom)
 imp=(P/'old-war3map.imp').read_bytes();new=sorted(n for n in updates if n.lower() not in seen);ipath=P/'war3map.imp';ipath.write_bytes(imp[:4]+i(u32(imp,4)+len(new))+imp[8:]+b''.join(b'\r'+z(n) for n in new))
 manifest.write_text(json.dumps(records));updates.update({p.name:p for p in (jpath,wpath,ipath,units)})
 shutil.copyfile(seed,candidate);h=opened(candidate,False)
 try:
  from mpq import fn,c_void_p,c_uint,get_last_error
  assert fn('SFileSetMaxFileCount',c_void_p,c_uint)(h,8192),get_last_error()
  for k,file in updates.items():assert add(h,str(file),k.encode(),0x80000200,2,2),k
 finally:cl(h)
 (P/'changed.json').write_text(json.dumps({k:str(p) for k,p in updates.items()}));print('Packaged',len(records),'characters',len(updates),'files',candidate.stat().st_size)
if __name__=='__main__':package()

