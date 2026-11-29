from pathlib import Path
p=Path('company_qa.py');s=p.read_text(encoding='utf8')
s=s.replace('for slot in range(4):','for slot in range(8):').replace('orderlist[row[\'moves\'][slot][1]][slot]','orderlist[row[\'moves\'][slot][1]][slot%4]')
s=s.replace('local integer stage','local integer page\nlocal boolean accepted\nlocal integer stage',1)
s=s.replace('set batch=tick/6','set batch=tick/6\nset page=batch/11').replace('if batch>=11 then','if batch>=22 then').replace('/176. Failures ','/352. Failures ')
s=s.replace('set j=batch*4+i','set j=ModuloInteger(batch,11)*4+i')
s=s.replace('call CourtEquip(c,0)\nelseif stage<=4 then','call CourtEquip(c,11*page)\nelseif stage<=4 then')
for a in ['stage==2 and j==0','stage==3 and j==5','stage==3 and j==29','stage==4 and j==10','j==14 and GetWidgetLife','j==10 and LoadReal']:
 s=s.replace(a,'page==0 and '+a)
s=s.replace('if not LoadBoolean(udg_NzLedger,-8404,j*4+sk) then','if not LoadBoolean(udg_NzLedger,-8404,j*8+page*4+sk) then')
s=s.replace('+"/11 batches.', ' +"/22 batches.').replace('I2S(j)+"/"+I2S(sk)','I2S(j)+"/"+I2S(page*4+sk)')
s=s.replace('for k in range(4))','for k in range(8))').replace("f' stage=={k+1} then","f' stage+page*4=={k+1} then")
s=s.replace('for k in range(4):\n  key','for k in range(8):\n  key').replace('j*4+k','j*8+k')
s=s.replace('call IssueImmediateOrder(c,ord)','set accepted=IssueImmediateOrder(c,ord)').replace('call IssueTargetOrder(c,ord,','set accepted=IssueTargetOrder(c,ord,').replace('call IssuePointOrder(c,ord,','set accepted=IssuePointOrder(c,ord,')
anchor='set i=0\nloop\nexitwhen i>=4'
assert anchor in s
s=s.replace(anchor,'''if stage>=2 and stage<=5 then
set sk=0
set i=0
loop
exitwhen i>=4
if not LoadBoolean(udg_NzLedger,-8404,(ModuloInteger(batch,11)*4+i)*8+page*4+stage-2) then
set sk=sk+1
endif
set i=i+1
endloop
if sk>0 and LoadInteger(udg_NzLedger,-8407,tick)<2 then
call SaveInteger(udg_NzLedger,-8407,tick,1+LoadInteger(udg_NzLedger,-8407,tick))
call SaveInteger(udg_NzLedger,-8400,0,tick)
set stage=stage-1
endif
endif
'''+anchor,1)
s=s.replace('set c=LoadUnitHandle(udg_NzLedger,-8401,i)\nset target=', 'set c=LoadUnitHandle(udg_NzLedger,-8401,i)\nset target=',1)
s=s.replace('if stage==2 and j==0','if stage==2 and j==0') # keep effect assertions on the opening page
s=s.replace('SLOTS\nif GetUnitAbilityLevel','SLOTS\nif not LoadBoolean(udg_NzLedger,-8404,j*8+page*4+stage-1) then\nif GetUnitAbilityLevel')
s=s.replace('set accepted=IssuePointOrder(c,ord,x+100.,y-95.)\nendif\nelse','set accepted=IssuePointOrder(c,ord,x+100.,y-95.)\nendif\nif not accepted then\ncall CQlog("rejected",I2S(j)+"/"+I2S(page*4+stage-1)+" "+ord+" unit "+I2S(GetUnitTypeId(c))+" hp "+R2S(GetWidgetLife(c)))\nendif\nendif\nelse')
# Tick via an independent timer and give each order time to reach the effect event.
s=s.replace('1.55,true,function CQrun','1.65,true,function CQrun')
p.write_text(s,encoding='utf8')

