from exp_build import root, members, replace, changefn, opened, cl, extract, add, enc, i, z, compilej, q, jf, base, shutil, hashlib, re
from pathlib import Path
out=root/'council'
src=base.with_name('Overlord - The Field Companies.w3x')
title='Overlord - The Nazarick Commissions'
archive=out/(title+'.w3x')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='774fc60d3c2b1f5975974ccf4d585bc30755008c68cb653bb99f2ebbc6354530'
regions=[]
for line in (out/'chronicle.tsv').read_text(encoding='utf8').splitlines():
 v=line.split('|')
 if len(v)==7:
  regions.append((v,[]))
 else:
  assert len(v)==4 and int(v[0]) in range(1,7);regions[-1][1].append(v)
assert len(regions)==15 and all(len(ch)==3 for _,ch in regions)
warrants=[
 ('Tob 1 and Slane 2. The loss of a scripture and the encounter with Shalltear leave two sets of witnesses. Decide whom to protect first.','Give witnesses sanctuary','Seal the forest perimeter','Ainz shelters the witnesses. The chapels receive five stores and Tob sends a guide.','Ainz seals the perimeter. Four border auxiliaries report in while the scripture chapels protest.'),
 ('Re-Estize 2 and Nazarick 2. As Jaldabaoth draws attention to the capital, the royal roads fill with people seeking a safe door.','Fund the shelter lanes','Call a night cordon','The capital receives five stores for shelters. Nazarick assigns one household guard.','Four city auxiliaries join the cordon. The household welcomes the order and the royal clerks lodge an objection.'),
 ('Katze 2 and Arwintar 2. The armies prepare for their annual confrontation. Decide who controls the roads before the battle.','Open the civilian crossing','Call up the field banners','Five stores reach the border camps. An imperial auxiliary escorts civilians off the muster roads.','Four field auxiliaries answer the muster. Border settlements record a forced call-up and the imperial seat endorses it.')]
def seed(sites):
 lines=[]
 talents=[[1,9,16,28,31,37],[7,10,17,19,30,33,35],[2,12,18,24,25,26,27,43],[4,29,32,42],[5,6,13,14,21,22,23,39],[3,15,20,34,40,41],[8,11,36,38,44]]
 descriptions=['Bodyguard: protects travelers with a ward.','Field medicine: doubles field treatment.','Pathfinder: reads lookouts faster and reveals the route.','Drillmaster: trains faster and enlists an extra volunteer.','Interdiction: an escort guard fights harder; forced levies yield an extra auxiliary.','Quartermaster: convoy deliveries leave three extra stores.','Envoy: earns extra goodwill under a relief charter.']
 assert sorted(i for group in talents for i in group)==list(range(1,45))
 for n,group in enumerate(talents,1):
  lines.append(f'call SaveStr(udg_NzLedger,-11401,{n},{q(descriptions[n-1])})')
  for officer in group:lines.append(f'call SaveInteger(udg_NzLedger,-11400,{officer},{n})')
 for r,(head,chapters) in enumerate(regions):
  _,office,raw,friends,fear,yes,no=head; key=-11200-r;k=-11100-r
  for n,msg in [(43,yes),(44,no),(46,office)]:lines.append(f'call SaveStr(udg_NzLedger,{key},{n},{q(msg)})')
  lines.append(f"call SaveInteger(udg_NzLedger,{key},45,'{raw}')")
  for val,score in [(friends,2),(fear,-2)]:
   for j in map(int,val.split(',')):
    if j:lines.append(f"call SaveInteger(udg_NzLedger,{-11300-r},{j},{score})")
  for ch,(kind,name,brief,news) in enumerate(chapters):
   lines.append(f'call SaveInteger(udg_NzLedger,{key},{ch*10},{kind})')
   for j,v in enumerate([name,brief,news],1):lines.append(f'call SaveStr(udg_NzLedger,{key},{ch*10+j},{q(v)})')
  dx,dy=sites[r]
  lines+= [f"set post=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'nvil',NzRegionX({r})+({dx}.),NzRegionY({r})+({dy}.),235.)",f'call SaveUnitHandle(udg_NzLedger,{k},0,post)',f'call SaveInteger(udg_NzLedger,GetHandleId(post),-11002,{r+1})',f'call BlzSetUnitName(post,{q(office)})',"call SetUnitInvulnerable(post,true)","call UnitRemoveAbility(post,'Amov')"]
 for n,(brief,p1,p2,yes,no) in enumerate(warrants):
  for key,idx,msg in [(-11502,n,brief),(-11503,n*2,p1),(-11503,n*2+1,p2),(-11501,n*2,yes),(-11501,n*2+1,no)]:lines.append(f'call SaveStr(udg_NzLedger,{key},{idx},{q(msg)})')
 return jf('DCSeed','nothing','local unit post\n'+'\n'.join(lines)+'\nset post=null')
def modify(s,sites):
 for a,b in [('Dwarven holds','Highland pass settlements'),('Dwarven forge','Mountain ironworks'),('Dwarven guilds','Highland pass keepers'),('Runecraft','Mountain haulage')]:s=s.replace('"'+a+'"','"'+b+'"')
 s=changefn(s,'NzRecall','    if mass then','''    if LoadInteger(udg_NzLedger,-11000,i)>0 then
        if mass then
            return
        endif
        call SaveInteger(udg_NzLedger,-11001,0,i)
        call ExecuteFunc("DCInterrupt")
    endif
    if mass then''')
 s=changefn(s,'NzGate','if u!=c and GetOwningPlayer','if u!=c and LoadInteger(udg_NzLedger,GetHandleId(u),-11190)==0 and GetOwningPlayer')
 s=changefn(s,'EntCompany','if active and u!=null','if active and LoadInteger(udg_NzLedger,-11000,i)==0 and u!=null')
 s=changefn(s,'EntOrders','    if i==0 then','    if i==0 or LoadInteger(udg_NzLedger,-11000,i)>0 then')
 s=changefn(s,'EntThink','    if not LoadBoolean(udg_NzLedger,-9060,i) or GetOwningPlayer','''    local boolean remote=LoadInteger(udg_NzLedger,-11000,i)>0
    if remote then
        set king=c
    endif
    if (not remote and not LoadBoolean(udg_NzLedger,-9060,i)) or GetOwningPlayer''')
 s=changefn(s,'EntThreat','and IsUnitInRange(u,gg_unit_U000_0163,1500.)','and (LoadInteger(udg_NzLedger,GetHandleId(c),-11190)>0 or IsUnitInRange(u,gg_unit_U000_0163,1500.))')
 s=changefn(s,'EnvSeen','and IsUnitInRange(u,gg_unit_U000_0163,1450.)','and (LoadInteger(udg_NzLedger,GetHandleId(u),-11190)>0 or IsUnitInRange(u,gg_unit_U000_0163,1450.))')
 s=changefn(s,'NzClick','    if a>=2400','    if a>=7000 and a<=7199 then\n        call SaveInteger(udg_NzLedger,-11001,1,a)\n        call ExecuteFunc("DCClick")\n    elseif a>=2400')
 s=replace(s,'function NzChat takes',(out/'systems.j').read_text(encoding='utf8')+'\n\n'+(out/'orders.j').read_text(encoding='utf8')+'\n\n'+(out/'menu.j').read_text(encoding='utf8')+'\n\n'+seed(sites)+'function NzChat takes')
 s=changefn(s,'NzChat','    if s=="-posts"','    if s=="-assignments" or DCArg(s,0)=="-send" or DCArg(s,0)=="-recall" or DCArg(s,0)=="-rally" then\n        call DCRemoteOrder(s)\n    elseif s=="-dispatch" or s=="-commissions" then\n        call DCBoard(7000)\n    elseif s=="-councils" then\n        call DCBoard(7180)\n    elseif s=="-posts"')
 s=changefn(s,'WorldAudience','    if LoadInteger','    if LoadInteger(udg_NzLedger,GetHandleId(u),-11002)>0 then\n        call DCBoard(7009+LoadInteger(udg_NzLedger,GetHandleId(u),-11002))\n    elseif LoadInteger')
 s=changefn(s,'InitTrig_Nazarick','    call MarchRoles()',r'''    call MarchRoles()
    call DCSeed()
    call TimerStart(CreateTimer(),12.,true,function DCAftermath)
    call TimerStart(CreateTimer(),.40,true,function DCPulse)
    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"The Nazarick commissions","Type -dispatch anywhere. Choose a district, officer and mandate. The officer gates out, uses their equipped skills and serves through three chapters while Ainz stays under your control. Use the district board for reports, recall and rally. -muster preserves assignments. -councils opens decisions from the first three seasons.","ReplaceableTextures\\CommandButtons\\BTNScrollOfTownPortal.blp")''')
 return s
def build():
 a=opened(src);scratch=out/'extract.tmp';inputs={}
 for n in ['war3map.j','war3map.wct','war3map.wts','war3map.w3u','war3map.w3e','war3map.wpm']:
  assert extract(a,n.encode(),str(scratch),0);inputs[n]=scratch.read_bytes()
 assert cl(a)
 from council_sites import arrange
 from council_ground import tracks
 original=inputs['war3map.j'].decode().replace('\r','');sites=arrange(original,inputs['war3map.wpm']);s=modify(original,sites);wct=inputs['war3map.wct'];pos=wct.index(b'function NzSay')
 custom=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+b'\0'
 edits={'war3map.j':enc(s),'war3map.wct':wct[:pos-4]+i(len(custom))+custom,'war3map.wts':inputs['war3map.wts'].replace(b'Overlord - The Field Companies',title.encode())}
 edits['war3map.w3e']=tracks(original,sites,inputs['war3map.w3e'])
 assert inputs['war3map.w3u'].count(b'Dwarven forge')==2
 edits['war3map.w3u']=inputs['war3map.w3u'].replace(b'Dwarven forge',b'Mountain ironworks')
 from company_build import parse
 assert len(parse(edits['war3map.w3u'])[1])==len(parse(inputs['war3map.w3u'])[1])
 for n,data in edits.items():(out/n).write_bytes(data)
 compilej(out/'war3map.j');shutil.copyfile(src,archive);a=opened(archive,False)
 for n in edits:assert add(a,str(out/n),n.encode(),0x80000200,2,2)
 assert cl(a);b=bytearray(archive.read_bytes());end=b.index(0,8)+1;head=z(title)+b[end:end+8];b[8:512]=head+bytes(504-len(head));archive.write_bytes(b)
 a=opened(archive)
 for n,data in edits.items():assert extract(a,n.encode(),str(scratch),0) and scratch.read_bytes()==data
 assert cl(a)
if __name__=='__main__':build()
