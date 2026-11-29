from pathlib import Path
p=Path(__file__).parent
f=p/'systems.j';s=f.read_text()
s=s.replace('set news=news+" "+LoadStr(udg_NzLedger,key,44)','set news=NzName(i)+" enforced the levy during "+DCLabel(r,1)+". "+LoadStr(udg_NzLedger,key,44)')
j=s.index('function DCReserves')
s=s[:j]+'''function DCReserveReady takes unit u returns boolean
    return GetWidgetLife(u)>.405 and GetOwningPlayer(u)==Player(5)
endfunction

'''+s[j:]
s=s.replace('if GetWidgetLife(LoadUnitHandle(udg_NzLedger,DCKey(r),j))>.405 then','if DCReserveReady(LoadUnitHandle(udg_NzLedger,DCKey(r),j)) then')
s=s.replace('        if GetWidgetLife(LoadUnitHandle(udg_NzLedger,k,j))<=.405 then','''        set u=LoadUnitHandle(udg_NzLedger,k,j)
        if not DCReserveReady(u) then
            if u!=null then
                call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),-11190)
            endif''')
s=s.replace('            call SaveBoolean(udg_NzLedger,GetHandleId(u),-11191,true)\n','')
s=s.replace('if GetWidgetLife(u)>.405 then\n            call SetUnitPosition(u,GetUnitX(king)+160.', 'if DCReserveReady(u) then\n            call SetUnitPosition(u,GetUnitX(king)+160.')
s=s.replace('            call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),-11190)\n            call RemoveSavedBoolean(udg_NzLedger,GetHandleId(u),-11191)\n            set n=n+1\n        endif','''            set n=n+1
        endif
        if u!=null then
            call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),-11190)
        endif''')
f2=p/'standing.j';old=f2.read_text().strip();assert old in s
new=old.replace('    local boolean levy=', '''    local integer talent=LoadInteger(udg_NzLedger,-11400,i)
    local integer trust=LoadInteger(udg_NzLedger,-11300-r,i)
    local boolean levy=''')
new=new.replace('set j=IMinBJ(2,6-DCReserves(r))','set j=IMinBJ(IntegerTertiaryOp(talent==4 or talent==5,3,2),6-DCReserves(r))')
new=new.replace('call EnvCredit(r,-3,report)','call EnvCredit(r,trust-3,report)').replace('call NzOpinion(r,3)','call NzOpinion(r,3-trust)')
new=new.replace('call SetWidgetLife(u,GetWidgetLife(u)+650.)','''call SetWidgetLife(u,GetWidgetLife(u)+I2R(IntegerTertiaryOp(talent==2,950,650)))
                if talent==1 then
                    call CompanyWard(u,1200.)
                endif''')
new=new.replace('set report=NzName(i)+" opened the relief stores and treated "+I2S(j)+" patients."','''set report=NzName(i)+" opened the relief stores. Patients treated: "+I2S(j)+"."
        if talent==3 then
            call CourtTemp(c,0,20.,GetUnitX(post),GetUnitY(post))
        endif
        set trust=trust+IntegerTertiaryOp(talent==7,4,2)''')
new=new.replace('IMinBJ(99,stock+2)','IMinBJ(99,stock+IntegerTertiaryOp(talent==6,4,2))').replace('call EnvCredit(r,2,report)','call EnvCredit(r,trust,report)').replace('call NzOpinion(r,-2)','call NzOpinion(r,-trust)')
f2.write_text(new+'\n');f.write_text(s.replace(old,new))
f=p.parent/'commission_guide.py';s=f.read_text();s=s.replace('Recruitment spends two stores for up to two auxiliaries','Field medics heal up to 950 life, bodyguards ward the patients they treat, scouts reveal the office’s perimeter, and quartermasters add four stores. Envoys earn extra trust. Recruitment spends two stores for up to two auxiliaries (three with drill or interdiction training)');f.write_text(s)
f=p.parent/'commission_roster_test.py';s=f.read_text().replace('from charter_build import *','from charter_build import *\nfrom company_design import spellid\nimport sys\ntag=sys.argv[1]');s=s.replace("{m['pages'][0][1][0]}","{spellid(i-1,0)}").replace('s=replace(s,\'function main takes\',fn+',"""fn=fn.replace('commandE_',tag+'_')
s=replace(s,'function main takes',fn+""").replace("root/'NewWorldQA-commandE.w3x'","root/f'NewWorldQA-{tag}.w3x'");f.write_text(s)

