from roster3 import members
from depthdata import root
import json
folder=root/'company'
kits=[]
for line in (folder/'kits.txt').read_text(encoding='utf8').splitlines():
 if not line or line.startswith('#'):continue
 raw,gear,color,school,*moves=line.split('|')
 moves=[s.split(';') for s in moves]
 assert raw==members[len(kits)]['raw'] and len(moves)==4
 kits.append(dict(raw=raw,gear=gear,color=color,school=school,moves=moves))
assert len(kits)==44
for row,line in zip(kits,(folder/'disciplines.txt').read_text(encoding='utf8').splitlines(),strict=True):
 raw,school,*moves=line.split('|')
 assert raw==row['raw'] and len(moves)==4
 row['discipline']=school
 row['moves'].extend([s.split(';') for s in moves])
(folder/'models.json').write_text(json.dumps([{k:v for k,v in row.items() if k!='moves'} for row in kits]))
def spellid(j,k):return ('Rv' if k<4 else 'Rw')+('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[j//9])+('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[(j%9)*4+k%4])
def icon(j,k):return 'ReplaceableTextures\\CommandButtons\\BTN'+spellid(j,k)+'.blp'
def op(token):
 name,*nums=token.split(':')
 a,b,d,e=(nums+['']*4)[:4]
 x='x';y='y'
 def area(rad,p,mode):return f'call NzArea(c,x,y,{rad},{p},{mode})'
 def move(who,xx,yy):return f'call CompanyMove({who},{xx},{yy})'
 def shield(w,p):return f'call CompanyWard({w},{p})'
 def repeat(n,line):return '\n'.join(line.replace('INDEX',str(i)) for i in range(int(n)))
 def fxqueue(w,rad,p,mode,delay):return f'call NzQueue(c,{w},x,y,{rad},{p},{mode},fx,1.,{delay})'
 def hp(w,v):return f'call SetWidgetLife({w},GetWidgetLife({w})+{v})'
 def pack(unit,count):return f"call NzFormation(GetOwningPlayer(c),'{unit}',{count},x,y,135.,28.)"
 # Every tooltip is built from the same parameters used in the live script.
 if name=='bodyguard':return 'if c!=u then\ncall SaveUnitHandle(udg_NzLedger,GetHandleId(u),-8120,c)\ncall SaveReal(udg_NzLedger,GetHandleId(u),-8121,NzClock()+9.)\nendif','For 9s within 720, Albedo takes 55% of damage that gets through the allied shield, down to her last life point.'
 if name=='packorder':return "set v=LoadUnitHandle(udg_NzLedger,ck,-8124)\nif GetWidgetLife(v)>.405 then\ncall IssueTargetOrder(v,\"attack\",u)\nendif",'Your active hunting Fenrir pursues this target.'
 if name=='hit':return f'call NzStrike(c,u,{a})',f'Deal {a} damage.'
 if name=='hitarea':return area(b,a,0),f'Deal {a} damage in radius {b}.'
 if name=='line':return f'call NzLine(c,x,y,{b},210.,{a},fx)',f'Send three strikes down a {b}-range line for {a} each.'
 if name=='barrier':return shield('u',a),f'Shield the ally for {a} damage for 8s.'
 if name=='selfward':return shield('c',a),f'Gain a {a}-point shield for 8s.'
 if name=='ward':return area(b,a,7),f'Shield allies in radius {b} for {a} each for 8s.'
 if name=='intercept' or name=='close':return move('c','x-72.*Cos(angle)','y-72.*Sin(angle)'),('Rush to the ally.' if name=='intercept' else 'Close to melee range.')
 if name=='leap':return move('c','x','y'),'Move to the chosen open ground.'
 if name=='stride':return f'set dist=RMinBJ({a},SquareRoot((x-ox)*(x-ox)+(y-oy)*(y-oy)))\n'+move('c','ox+dist*Cos(angle)','oy+dist*Sin(angle)')+'\nset x=GetUnitX(c)\nset y=GetUnitY(c)',f'Advance up to {a} toward the point. Subsequent effects center on arrival.'
 if name in ('pull','shove'):
  s='-' if name=='pull' else '+';return 'if not IsUnitType(u,UNIT_TYPE_STRUCTURE) then\n'+move('u',f'x{s}{a}*Cos(angle)',f'y{s}{a}*Sin(angle)')+'\nendif',f'{"Draw the foe closer by" if name=="pull" else "Push the foe away by"} {a}.'
 if name=='draw':return area(b,a,3),f'Pull foes within {b} halfway in and deal {a}.'
 if name=='tag':return f'call SaveReal(udg_NzLedger,ck,GetHandleId(u),NzClock()+{a})',f'Mark this target for {a}s.'
 if name=='marked':return f'if LoadReal(udg_NzLedger,ck,GetHandleId(u))>NzClock() then\ncall NzStrike(c,u,{b})\ncall RemoveSavedReal(udg_NzLedger,ck,GetHandleId(u))\nelse\ncall NzStrike(c,u,{a})\nendif',f'Deal {a} damage, or consume your mark for {b}.'
 if name in ('tagarea','taunt','kneel'):return f'call CompanyField(c,x,y,{b or a},{a},'+str({'tagarea':0,'taunt':1,'kneel':2}[name])+')',{'tagarea':f'Mark nearby foes within {b} for {a}s.','taunt':f'Provoke nearby troops within {a} into attacking you.','kneel':f'Compel ordinary enemies below level 8 within {b} to kneel for {a}s.'}[name]
 if name=='tauntone':return 'call IssueTargetOrder(u,"attack",c)','Challenge the target to attack you.'
 if name=='cripple':return f'call NzFreeze(u,{a})',f'Immobilize the target for {a}s.'
 if name in ('bind','chill'):return area(b,a,2),f'Immobilize foes within {b} for {a}s.'
 if name=='delay':return fxqueue('null',b,a,0,d),f'After {d}s, deal {a} within {b}.'
 if name in ('regen','burn'):return repeat(b,fxqueue('null',d,a,1 if name=='regen' else 0,'0.05+INDEX*1.0')),f'{"Heal allies" if name=="regen" else "Strike foes"} in radius {d} for {a}, {b} times at one-second intervals.'
 if name=='flurry':return repeat(b,fxqueue('u',0,a,0,'0.02+INDEX*.23')),f'Strike the same target {b} times for {a} per hit.'
 if name=='heal':return hp('u',a),f'Restore {a} life.'
 if name=='purge':return 'call UnitRemoveBuffs(u,false,true)','Clear removable negative buffs.'
 if name=='triage':return f'if GetWidgetLife(u)<BlzGetUnitMaxHP(u)*.4 then\n'+hp('u',b)+'\nelse\n'+hp('u',a)+'\nendif',f'Restore {a} life, or {b} below 40% health.'
 if name=='drain':return f'set val=GetWidgetLife(u)\ncall NzStrike(c,u,{a})\n'+hp('c','RMaxBJ(0.,val-GetWidgetLife(u))'),f'Drain up to {a} life from the target.'
 if name=='leech':return area(b,a,4),f'Deal {a} within {b} and recover 60% per enemy hit.'
 if name in ('chain','twinbolt'):return f'call NzFork(c,u,{a})'+(f'\nif GetWidgetLife(u)>.405 then\ncall NzFork(c,u,{a})\nendif' if name=='twinbolt' else ''),f'{"Two lightning chains, each" if name=="twinbolt" else "One lightning chain"} striking up to {a} foes. First hit deals 4600.'
 if name=='ring':return repeat(8,f'call NzQueue(c,null,x+{b}*Cos(INDEX*bj_PI/4.),y+{b}*Sin(INDEX*bj_PI/4.),180.,{a},0,fx,1.,.2+.11*INDEX)'),f'Eight firebursts encircle the point at radius {b} for {a} each.'
 if name=='inspect':return 'call NzSay(GetUnitName(u)+" | Life "+I2S(R2I(GetWidgetLife(u)))+" | Mana "+I2S(R2I(GetUnitState(u,UNIT_STATE_MANA))))','Read current life and mana.'
 if name=='sight':return f'call CourtTemp(c,0,{a},x,y)',f'Reveal a 1200-radius area for {a}s.'
 if name=='veil':return f"call UnitAddAbility(c,'Agho')\ncall CourtTemp(c,2,{a},ox,oy)",f'Become invisible for {a}s.'
 if name=='anchor':return 'call SaveReal(udg_NzLedger,ck,-8101,x)\ncall SaveReal(udg_NzLedger,ck,-8102,y)','Record a personal rally point.'
 if name=='recall':return 'if HaveSavedReal(udg_NzLedger,ck,-8101) then\n'+move('u','LoadReal(udg_NzLedger,ck,-8101)','LoadReal(udg_NzLedger,ck,-8102)')+'\nelse\n'+move('u','ox+90','oy')+'\nendif','Move the ally to your rally point, or to you if none is set.'
 if name in ('goblins','sentrygob','sentries','fiends','brood','hound','company'):
  if name=='company':return pack('nzDD',6)+'\n'+pack('nzDE',1),'Muster six goblin troops and a leader for 28s.'
  unit,who={'goblins':('nzDD','goblin infantry'),'sentrygob':('nzDD','goblin pickets'),'sentries':('hfoo','vault guards'),'fiends':('nzDC','infernal guards'),'brood':('ucs1','brood insects'),'hound':('NZ12','hunting Fenrir')}[name]
  if name=='hound':return "set v=NzRaise(GetOwningPlayer(c),'nzDF',x,y,28.)\ncall BlzSetUnitSkin(v,'NZ12')\ncall SaveUnitHandle(udg_NzLedger,ck,-8124,v)",'Call a hunting Fenrir for 28s.'
  return pack(unit,a),f'Call {a} {who} for 28s.'
 if name=='manaone':return f'call SetUnitState(u,UNIT_STATE_MANA,GetUnitState(u,UNIT_STATE_MANA)+{a})',f'Restore {a} mana.'
 if name=='mana':return f'call CompanyField(c,x,y,{b},{a},3)',f'Restore {a} mana to allies within {b}.'
 if name=='unsummon':return f'call UnitRemoveBuffs(u,true,false)\nif IsUnitType(u,UNIT_TYPE_SUMMONED) then\ncall NzStrike(c,u,{a})\nendif',f'Dispel positive buffs. Summoned targets take {a}.'
 if name=='stores':return f'set districtId=NzRegion(x,y)\nif districtId>=0 then\ncall SaveInteger(udg_NzLedger,50+districtId,31,IMinBJ(99,LoadInteger(udg_NzLedger,50+districtId,31)+{a}))\nendif',f'Add {a} stores to the local surface settlement (cap 99).'
 if name=='relief':return f'call NzOpinion(NzRegion(x,y),-{a})',f'Lower local surface alarm by {a}.'
 if name=='copy':return f'if CourtMember(GetUnitTypeId(u))>0 or u==gg_unit_U000_0163 then\nif LoadReal(udg_NzLedger,ck,633)<=NzClock() then\ncall SaveInteger(udg_NzLedger,ck,637,BlzGetUnitBaseDamage(c,0))\nendif\ncall BlzSetUnitSkin(c,BlzGetUnitSkin(u))\ncall BlzSetUnitBaseDamage(c,R2I(BlzGetUnitBaseDamage(u,0)*.8),0)\ncall CourtTemp(c,3,{a},x,y)\nendif',f'Copy a named companion or Ainz, taking their appearance and 80% base weapon power for {a}s.'
 if name=='double':return f"set v=NzRaise(GetOwningPlayer(c),'rvEC',x+100,y,{a})\ncall BlzSetUnitSkin(v,'E003')\ncall BlzSetUnitMaxHP(v,BlzGetUnitMaxHP(c))\ncall SetWidgetLife(v,GetWidgetLife(c))\ncall BlzSetUnitBaseDamage(v,BlzGetUnitBaseDamage(c,0),0)\ncall SetUnitVertexColor(v,202,221,255,205)",f'Create a physical double with your base weapon damage and current life for {a}s.'
 if name=='offering':return pack('rvOF',a),f'Summon {a} blood offerings for 28s. Feed the Lance consumes a nearby offering.'
 if name=='harvest':return f'if CompanyOffer(c) then\ncall NzStrike(c,u,{a})\n'+hp('c','3600')+'\nelse\ncall NzStrike(c,u,2400.)\nendif',f'Spend one nearby offering for {a} damage and 3600 healing, or strike for 2400 without one.'
 if name=='armdeath':return f'call SaveReal(udg_NzLedger,ck,-8103,NzClock()+{a})',f'If killed within {a}s, immobilize foes within 740 for 6s.'
 if name=='sacrifice':return f'call SaveReal(udg_NzLedger,ck,-8103,NzClock()+1.)\ncall KillUnit(c)',f'Sacrifice Victim. The death seal immobilizes enemies within {b} for {a}s.'
 raise ValueError(token)
def timing(j,k):
 return ([6,10,14,23] if k<4 else [8,12,16,25])[k%4]+(9 if j in (5,14,31) and k==3 else 0)
def reach(j,k,shape):
 return {'a':1100,'p':1400,'s':0,'t':(1800 if j in (10,11,35) else 760)}[shape]

