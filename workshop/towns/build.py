from common import *
from acts import acts,cast
from episodes import episodes,targets,witness,supports,choices
from courtlib import record
from copy import deepcopy
import io
from collections import defaultdict
sig='dab3ef2f3543392bce98d554488a507f7e3e9181666b1a6331245d91544453da'
modes=['strike','shot','volley','six','fan','slow','heal','mana','ward','field','reveal','guard','supply']
icons=['BTNThoriumMelee','BTNImprovedBows','BTNMagicMissile','BTNCriticalStrike','BTNWarStomp','BTNEntanglingRoots','BTNHeal','BTNReplenishMana','BTNDivineIntervention','BTNDefend','BTNFarSight','BTNCallToArms','BTNSupplyOn']
fx=[r'Abilities\Spells\Other\Stampede\StampedeMissileDeath.mdl',r'Abilities\Weapons\Arrow\ArrowMissile.mdl',r'Abilities\Weapons\FaerieDragonMissile\FaerieDragonMissile.mdl',r'Abilities\Spells\Other\Stampede\StampedeMissileDeath.mdl',r'Abilities\Spells\Orc\WarStomp\WarStompCaster.mdl',r'Abilities\Spells\NightElf\EntanglingRoots\EntanglingRootsTarget.mdl',r'Abilities\Spells\Human\Heal\HealTarget.mdl',r'Abilities\Spells\Items\AIma\AImaTarget.mdl',r'Abilities\Spells\Human\DivineShield\DivineShieldTarget.mdl',r'Abilities\Spells\Human\Defend\DefendCaster.mdl',r'Abilities\Spells\Human\Flare\FlareCaster.mdl',r'Abilities\Spells\Human\Resurrect\ResurrectTarget.mdl',r'Abilities\Spells\Items\ResourceItems\ResourceEffectTarget.mdl']
tips=['strikes one nearby enemy','shoots a hostile target','fires three timed missiles','delivers six timed strikes','hits enemies in a 395-radius area','slows an enemy for four seconds','restores health to a wounded ally','restores mana to a depleted ally','wards an ally for eight seconds','wards the caster and a nearby ally','reveals the neighborhood for sixteen seconds','calls a guard for eighteen seconds','adds stores to this district']
def raw(j):return 'tU%02d'%j
def spell(j,k):
 ix=(j-1)*2+k
 return ('tA%02d'%ix) if ix<100 else ('tD%02d'%(ix-100))
override={2:'ohun',3:'Hjai',4:'hcth',5:'hsor',6:'edot',7:'nhea',9:'Harf',10:'hhes',12:'Hpal',13:'hkni',14:'Hjai',15:'hhes',16:'hcth',17:'Hvwd',18:'Usyl',19:'Hmkg',20:'Hjai'}
def objects():
 units=parse(base('war3map.w3u'));abilities=parse(base('war3map.w3a'),True)
 defaults=record(str(root/'unit'))
 template=next(m for p,r,m in abilities[1] if r=='Az01')
 facades=['Apothecary','RoyalGate','Sepulchre','Guildhall','HallOfRoots','ReedHall','ReedHall','Academy','ImperialStand','Keep','Storehouse','BlackBasilica','Storehouse']
 for row in units[1]:
  if row[1].startswith('LN') and row[1][2:].isdigit():
   patchrow(row,'umdl',3,'Townscape\\\\'+facades[int(row[1][2:])]+'.mdl')
 for j,(r,n,parent,job,*arts) in enumerate(people,1):
  vis=override.get(j,parent);assert vis in defaults,(j,vis)
  row=('hfoo',raw(j),[]);units[1].append(row)
  for k,t,v in [('unam',3,n),('utip',3,n),('utub',3,job),('umdl',3,defaults[vis]['file']+'.mdl'),('uico',3,defaults[vis].get('art',r'ReplaceableTextures\CommandButtons\BTNFootman.blp')),('uabi',3,','.join(spell(j,k) for k in range(2))),('uhpm',0,6400+j*65),('umpm',0,1250),('umpi',0,1250),('umvs',0,245),('uacq',1,0.),('ucol',1,20.),('usca',1,.92 if j in (5,14,20) else 1.),('ufoo',0,0),('uaen',0,0)]:patchrow(row,k,t,v)
  for k,(name,mode,power,cd) in enumerate(arts):
   a=('ANcl',spell(j,k),deepcopy(template));abilities[1].append(a);m=modes.index(mode)
   for key,t,value,lvl in [('anam',3,name,0),('atp1',3,name,1),('aub1',3,n+' '+tips[m]+'. Power '+str(power)+'. Cooldown '+str(cd)+' seconds.',1),('aart',3,'ReplaceableTextures\\CommandButtons\\'+icons[m]+'.blp',0),('Ncl6',3,['roar','thunderclap'][k],1),('acdn',2,float(cd),1),('amcs',0,0,1),('abpx',0,k,0),('ahky',3,'QW'[k],0)]:patchrow(a,key,t,value,lvl)
 from native import buildings
 buildings(units)
 save('war3map.w3u',pack(units));save('war3map.w3a',pack(abilities,True))
def citydata():
 zones=json.loads((D/'zones.json').read_text());rgn=defaultdict(list);counts=defaultdict(int);lines=[];setup=[];locs=[];paths=np.frombuffer((stage/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920)
 def free(x,y):
  i,j=int((x+30720)//32),int((y+30720)//32)
  return bool(np.all((paths[j-2:j+3,i-2:i+3]&2)==0))
 def spot(x,y):
  for rad in [0,64,125,190,260,340,420,500]:
   for a in range(0,360,30):
    xx,yy=shift((x,y),rad,0,a)
    if free(xx,yy):return xx,yy
  raise ValueError((x,y))
 def write(block,kind,b,k,value):
  val=q(value) if kind=='Str' else value
  block.append(f'call Save{kind}(udg_NzLedger,{b},{k},{val})')
 for zix,(r,n,x,y,angle) in enumerate(zones):
  rgn[r].append(zix);b=-12200-zix;pt=spot(x,y);dest=spot(*shift(pt,510,0,angle));locs.append((pt,dest))
  for k,v in [(0,pt[0]),(1,pt[1]),(3,dest[0]),(4,dest[1])]:write(lines,'Real',b,k,str(v)+'.')
  write(lines,'Str',b,2,n);write(lines,'Integer',b,5,r)
  jobs=['Field hand','Guild runner','Trail scout','Camp quartermaster','Reed fisher','Academy courier','Market porter','Burial gardener','Chapel scribe','Salt porter','Pack handler','Council courier','Cattle keeper','Granary porter','Herb gatherer']
  workers=['hpea','nvil','earc','hfoo','nmrm','hpea','nvlw','uaco','hmpr','hpea','hrif','nvil','hpea','opeo','edry']
  setup+=[f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{workers[r]}',{dest[0]}.,{dest[1]}.,180.)",f'call BlzSetUnitName(u,{q(jobs[r]+" | "+n)})',f'call SaveUnitHandle(udg_NzLedger,{b},60,u)',f'call SaveInteger(udg_NzLedger,GetHandleId(u),-12801,{zix+1})']
 for r,ids in rgn.items():
  write(lines,'Integer',-12045,r,len(ids));write(lines,'Integer',-12046,r,ids[0])
 for j,(r,n,parent,job,*arts) in enumerate(people,1):
  seq=counts[r];counts[r]+=1;zone=rgn[r][seq%len(quarters[r])];pt,dest=locs[zone]
  pos=spot(pt[0]+(seq%3-1)*108,pt[1]-85);b=-12100-j
  write(lines,'Integer',b,0,r);write(lines,'Str',b,1,n);write(lines,'Str',b,9,job)
  for k,(name,mode,power,cd) in enumerate(arts):
   m=modes.index(mode)
   for field,value in [(2+k,m),(4+k,power),(6+k,cd),(10+k,"'"+spell(j,k)+"'")]:write(lines,'Integer',b,field,value)
   write(lines,'Str',b,12+k,name);write(lines,'Str',b,14+k,fx[m])
  for k,v in zip(range(32,36),[*pos,*dest]):write(lines,'Real',b,k,str(v)+'.')
  ref=hero_refs.get(j)
  if ref is None:
   setup.append(f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw(j)}',{pos[0]}.,{pos[1]}.,245.)")
  elif isinstance(ref,str):
   setup.append('set u='+ref)
  else:
   ty,xx,yy=ref;setup.append(f"set u=TownOriginal('{ty}',{xx:.1f},{yy:.1f})")
  if ref:
   setup += [f"call BlzSetUnitSkin(u,'{raw(j)}')",f'call BlzSetUnitName(u,{q(n)})',f'call BlzSetHeroProperName(u,{q(n)})',f'call SetUnitPosition(u,{pos[0]}.,{pos[1]}.)']
  setup += [f'call SaveUnitHandle(udg_NzLedger,-12000,{j},u)',f'call SaveInteger(udg_NzLedger,GetHandleId(u),-12000,{j})',f"call UnitAddAbility(u,'{spell(j,0)}')",f"call UnitAddAbility(u,'{spell(j,1)}')"]
  if not ref:setup.append('call SetUnitInvulnerable(u,true)')
  color={9:(222,212,170),10:(159,175,240),14:(210,200,234),16:(237,232,225),17:(126,172,232),18:(180,68,79),19:(172,108,96),20:(240,203,130)}.get(j)
  if color:setup.append('call SetUnitVertexColor(u,'+','.join(map(str,color))+',255)')
 write(lines,'Integer',-12045,16,len(people))
 localzone=[2,0,1,1,0,1,3,2,1,0,0,0]
 for ep,(season,r,n,mode,friend,foe,brief,ending) in enumerate(episodes,1):
  b=-12500-ep
  for k,v in [(0,n),(4,friend),(6,foe),(8,brief),(9,ending),(10,choices[ep-1][0]),(11,choices[ep-1][1])]:write(lines,'Str',b,k,v)
  for k,v in [(1,{'escort':0,'battle':1,'duel':2}[mode]),(2,rgn[r][localzone[ep-1]]),(3,"'"+witness[ep-1]+"'"),(5,"'"+targets[ep-1]+"'"),(7,"'"+supports[ep-1]+"'")]:write(lines,'Integer',b,k,v)
  write(lines,'Integer',b,19,r)
  rawcast,who=cast[ep];write(lines,'Integer',b,22,"'"+rawcast+"'");write(lines,'Str',b,23,who)
  if ep in acts:
   raw1,name1,raw2,name2,msg=acts[ep]
   write(lines,'Integer',b,14,"'"+raw1+"'");write(lines,'Str',b,15,name1);write(lines,'Integer',b,16,"'"+raw2+"'" if raw2 else 0);write(lines,'Str',b,17,name2);write(lines,'Str',b,18,msg)
 old=base('war3map.j').decode();legacy=sorted(set(re.findall(r'TriggerRegisterPlayerChatEvent\([^\n]*?Player\(5\),\s*"(-[^"]+)"',old)) - {'-'})
 guides=['-anime or -guide: season selector. -episode N: enter 1-12. -objective: orders. -next: continue. -replay: repeat the last encounter. -resetanime or -reset: reset options.','-cities: neighborhoods, resident skills and practice. -visit N: travel to district 1-15. -atlas: older regional gates. -sites: nearby services. -talk: approach a speaker.','-ainz: select or revive Ainz. -nazarick: game menu. -book or -book N: switch spell folios. -summon: companions. -army: raise forces. -muster: recall available officers. -rise: call an undead legion.','-dispatch or -commissions: field office. -send OFFICER DISTRICT aid or levy. -assignments: active officers. -recall OFFICER. -rally DISTRICT. -councils: regional decisions.','-escort and -standdown: formation. -standing: reputation. -posts or -orders: local operations. -operation and -withdraw: mission status. -tomb, -floor, -work, -return, -seals: floor activities. -world and -aid: district actions.', ' / '.join(legacy)]
 for j,msg in enumerate(guides,1):write(lines,'Str',-12050,j,msg)
 (D/'commands.json').write_text(json.dumps(guides))
 # Split map initialization into functions to keep JASS's operation budget predictable.
 out=''
 names=[]
 for j in range(0,len(lines),115):
  name='AtlasData'+str(j);names.append(name);out+=jf(name,'nothing','\n'.join(lines[j:j+115]))
 out+=jf('AtlasSeed','nothing','local unit u\nlocal trigger t=CreateTrigger()\n'+'\n'.join('call ExecuteFunc("'+v+'")' for v in names)+'\n'+'\n'.join(setup)+'\ncall TriggerRegisterPlayerUnitEvent(t,Player(PLAYER_NEUTRAL_PASSIVE),EVENT_PLAYER_UNIT_SPELL_EFFECT,null)\ncall TriggerAddAction(t,function TownCast)\nset t=CreateTrigger()\ncall TriggerRegisterPlayerUnitEvent(t,Player(5),EVENT_PLAYER_UNIT_DAMAGING,null)\ncall TriggerAddAction(t,function SagaWitnessDamage)\ncall TimerStart(CreateTimer(),.55,true,function SagaPulse)\ncall CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Play seasons one to three","Type -cmds for all commands. -anime opens the playable chronicle. -cities lists quarters, residents and abilities. -reset opens replay and reset choices.","ReplaceableTextures\\\\CommandButtons\\\\BTNBookOfTheDead.blp")\ncall NzSay("Type -cmds for commands, -anime for story, or -cities to visit a neighborhood.")\ncall TimerStart(CreateTimer(),2.,true,function AtlasStreets)\nset u=null\nset t=null')
 return out
def jass():
 s=base('war3map.j').decode().replace('\r','')
 s=s.replace('function CreateNeutralPassive takes',(D/'block.j').read_text()+'function CreateNeutralPassive takes')
 start=s.index('function CreateNeutralPassive takes');at=s.index('endfunction',start)
 s=s[:at]+(D/'blockcalls.j').read_text()+s[at:]
 s=s.replace('        call DialogSetMessage(d,"Nazarick command")','        call DialogSetMessage(d,"Nazarick command")\\n        call NzButton(d,"Commands and playable seasons",8000)'.replace('\\n','\n'))
 old=s[s.index('    call CreateUnit(p,hall,x-930'):s.index('    loop\n        exitwhen n>=5',s.index('    call CreateUnit(p,hall,x-930'))]
 assert old in s;s=s.replace(old,'    // Regional architecture is placed in the native doodad layer.\n')
 systems=(D/'streetlife.j').read_text()+'\n'+(D/'city.j').read_text()+'\n'+(D/'chronicle.j').read_text()
 systems=systems.replace('function SagaPulse takes',(D/'stages.j').read_text()+'\nfunction SagaPulse takes')
 systems=systems.replace('function SagaPulse takes',(D/'encounters.j').read_text()+'\nfunction SagaPulse takes').replace('    set guest=LoadUnitHandle(udg_NzLedger,-12401,0)\n    if GetWidgetLife','    call SagaCounter(ep)\n    set guest=LoadUnitHandle(udg_NzLedger,-12401,0)\n    if GetWidgetLife').replace('exitwhen j>4\n        if GetWidgetLife','exitwhen j>8\n        if j!=6 and GetWidgetLife')
 s=s.replace('function NzChat takes',systems+'\n'+(D/'controls.j').read_text()+'\n'+citydata()+'function NzChat takes')
 s=s.replace('    if s=="-assignments"','    if AtlasChat(s) then\n        return\n    elseif s=="-assignments"').replace('    if a>=7000 and a<=7199 then','    if a>=8000 and a<=8999 then\n        call SaveInteger(udg_NzLedger,-12048,1,a)\n        call ExecuteFunc("AtlasDispatchClick")\n    elseif a>=7000 and a<=7199 then')
 s=s.replace('    if LoadInteger(udg_NzLedger,GetHandleId(u),-11002)>0 then','''    if LoadInteger(udg_NzLedger,GetHandleId(u),-12000)>0 then
        call AtlasMenu(8700+LoadInteger(udg_NzLedger,GetHandleId(u),-12000))
    elseif LoadInteger(udg_NzLedger,GetHandleId(u),-12801)>0 then
        call NzSay(GetUnitName(u)+" | "+EnvTerms(LoadInteger(udg_NzLedger,-12199-LoadInteger(udg_NzLedger,GetHandleId(u),-12801),5))+SagaWitness(LoadInteger(udg_NzLedger,-12199-LoadInteger(udg_NzLedger,GetHandleId(u),-12801),5)))
    elseif LoadInteger(udg_NzLedger,GetHandleId(u),-12410)>0 then
        call NzSay(GetUnitName(u)+" | This episode ruling remains active until you change it or reset the chronicle.")
    elseif LoadInteger(udg_NzLedger,GetHandleId(u),-11002)>0 then''')
 s=s.replace('call DialogSetMessage(d,"Court of Nazarick")','call DialogSetMessage(d,"Court of Nazarick")')
 s=s.replace('    call DCSeed()\n','    call DCSeed()\n    call AtlasSeed()\n')
 s=s.replace('28032.+GetCameraMargin(CAMERA_MARGIN_BOTTOM)','29952.+GetCameraMargin(CAMERA_MARGIN_BOTTOM)').replace('29696.-GetCameraMargin(CAMERA_MARGIN_TOP)','29952.-GetCameraMargin(CAMERA_MARGIN_TOP)')
 s=s.replace('27904.+GetCameraMargin(CAMERA_MARGIN_LEFT)','29952.+GetCameraMargin(CAMERA_MARGIN_LEFT)').replace('27904.-GetCameraMargin(CAMERA_MARGIN_RIGHT)','29952.-GetCameraMargin(CAMERA_MARGIN_RIGHT)')
 save('war3map.j',enc(s));compilej(stage/'war3map.j')
 w=base('war3map.wct');p=w.index(b'function NzSay');custom=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+b'\0';assert len(w)==p+struct.unpack_from('<I',w,p-4)[0]
 save('war3map.wct',w[:p-4]+i(len(custom))+custom)
def build():
 from landscape import build as terrain
 from cartography import finish
 terrain();finish();objects();jass()
 im=Image.open(D/'materials.png').convert('RGB');save(r'Townscape\Masonry.blp',blp(im.resize((1024,1024),Image.Resampling.LANCZOS)))
 for p in (D/'art').glob('*.mdx'):save('Townscape\\'+p.name,p.read_bytes())
 assets=sorted(str(p.relative_to(stage)) for p in (stage/'Townscape').iterdir())
 imp=base('war3map.imp');save('war3map.imp',imp[:4]+i(struct.unpack_from('<I',imp,4)[0]+len(assets))+imp[8:]+b''.join(b'\r'+z(p) for p in assets))
 temp=D/'install.tmp';baseline=root/'council'/active.name;assert digest(baseline)==sig
 shutil.copyfile(baseline,temp);h=opened(temp,False)
 for p in stage.rglob('*'):
  if p.is_file():assert add(h,str(p),str(p.relative_to(stage)).encode(),0x80000200,2,2),p
 assert cl(h)
 print('Built',temp, temp.stat().st_size)
if __name__=='__main__':build()

