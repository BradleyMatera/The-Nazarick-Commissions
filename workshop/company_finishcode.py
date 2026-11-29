from pathlib import Path
p=Path('company_build.py');s=p.read_text()
a=s.index('  if j==26:')
s=s[:a]+'''  # Normal attack orders match the character as well as the signature page.
  ranged={1:(720,1.38,'pierce','Abilities\\\\\\\\Weapons\\\\\\\\Arrow\\\\\\\\ArrowMissile.mdl'),2:(520,1.85,'magic','Abilities\\\\\\\\Weapons\\\\\\\\KeeperGroveMissile\\\\\\\\KeeperGroveMissile.mdl'),10:(720,1.45,'magic','Abilities\\\\\\\\Weapons\\\\\\\\FarseerMissile\\\\\\\\FarseerMissile.mdl'),11:(1150,2.20,'pierce',''),13:(560,1.28,'pierce','Abilities\\\\\\\\Weapons\\\\\\\\CryptFiendMissile\\\\\\\\CryptFiendMissile.mdl'),35:(620,1.80,'magic','Abilities\\\\\\\\Weapons\\\\\\\\FireBallMissile\\\\\\\\FireBallMissile.mdl')}
  melee={0:(175,1.82),3:(220,1.36),4:(170,1.56),5:(220,1.36),6:(115,.98),8:(120,1.1),9:(150,1.56),12:(110,1.39),15:(245,2.70),24:(200,1.54),25:(140,1.2),26:(145,1.45),27:(160,1.66),28:(150,1.25),30:(160,1.57),36:(170,1.20),41:(165,1.4)}
  if j in melee or j in ranged:
   rr,speed=(melee.get(j) or ranged[j])[:2]
   for field,ty,val in [('ua1r',0,rr),('ua1c',2,speed),('ua1w',3,('missile' if ranged[j][3] else 'instant') if j in ranged else 'normal'),('ua1m',3,ranged[j][3] if j in ranged else ''),('uacq',2,float(max(470,rr+55)))]:patchrow(row,field,ty,val)
   if j in ranged:
    patchrow(row,'ua1t',3,ranged[j][2]);patchrow(row,'ua1z',0,1450)
  if j in [19,33,34,39,40,43]:patchrow(row,'uaen',0,0)
''' + s[a:]
s=s.replace("objects();s=script();","objects();s=augment(script());")
a=s.index('def build():')
s=s[:a]+'''def augment(s):
 # Preserve the barrier and Ainz's existing defenses; interception only applies to damage that passes them.
 old='    local real shield\\\\n    if d>0 and u==gg_unit_U000_0163 then'
 assert old in s
 s=s.replace(old,'    local real shield\\\\n    local unit bodyguard=LoadUnitHandle(udg_NzLedger,k,-8120)\\\\n    local real share\\\\n    if d>0 and u==gg_unit_U000_0163 then')
 at='    if d!=GetEventDamage() then'
 assert s.count(at)==1
 s=s.replace(at,'    if d>0 and bodyguard!=null and bodyguard!=u and GetWidgetLife(bodyguard)>.405 and LoadReal(udg_NzLedger,k,-8121)>NzClock() and IsUnitInRange(u,bodyguard,720.) then\\\\n        set share=RMinBJ(d*.55,RMaxBJ(0.,GetWidgetLife(bodyguard)-1.))\\\\n        call SetWidgetLife(bodyguard,GetWidgetLife(bodyguard)-share)\\\\n        set d=d-share\\\\n    endif\\\\n    set bodyguard=null\\\\n'+at)
 return s

''' +s[a:]
p.write_text(s)
p=Path('company_design.py');s=p.read_text();a=s.index(" if name=='hit':");s=s[:a]+''' if name=='bodyguard':return 'if c!=u then\\\\ncall SaveUnitHandle(udg_NzLedger,GetHandleId(u),-8120,c)\\\\ncall SaveReal(udg_NzLedger,GetHandleId(u),-8121,NzClock()+9.)\\\\nendif','For 9s within 720, Albedo takes 55% of damage that gets through the ally’s shield, down to her last life point.'
 if name=='packorder':return "set v=LoadUnitHandle(udg_NzLedger,ck,-8124)\\\\nif GetWidgetLife(v)>.405 then\\\\ncall IssueTargetOrder(v,\\\\"attack\\\\",u)\\\\nendif",'Your active hunting Fenrir pursues this target.'
''' +s[a:]
s=s.replace("call BlzSetUnitSkin(v,'NZ12')","call BlzSetUnitSkin(v,'NZ12')\\\\ncall SaveUnitHandle(udg_NzLedger,ck,-8124,v)")
p.write_text(s)
p=Path('company/kits.txt');s=p.read_text().replace('intercept barrier:6200','intercept barrier:6200 bodyguard').replace('pull:300 tag:12','pull:300 tag:12 packorder');p.write_text(s)
# Give test fixtures an additional tick when a simulation event interrupted an order, and record any unhandled command.
p=Path('company_qa.py');s=p.read_text()
key='set i=0\\nloop\\nexitwhen i>=4'
replace="""if stage>=2 and stage<=5 then
set sk=0
set i=0
loop
exitwhen i>=4
if not LoadBoolean(udg_NzLedger,-8404,(batch*4+i)*4+stage-2) then
set sk=sk+1
endif
set i=i+1
endloop
if sk>0 and LoadInteger(udg_NzLedger,-8407,tick)<3 then
call SaveInteger(udg_NzLedger,-8407,tick,1+LoadInteger(udg_NzLedger,-8407,tick))
call SaveInteger(udg_NzLedger,-8400,0,tick)
set stage=stage-1
endif
endif
set i=0
loop
exitwhen i>=4"""
s=s.replace(key,replace);p.write_text(s)

