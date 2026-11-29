from pathlib import Path
C=Path(__file__).parent;p=C/'nativeforge.py';s=p.read_text();old="rgbtex(Image.fromarray(np.uint8(np.stack((np.full_like(x,238),np.choose(cell,[123,163,78,85]),np.choose(cell,[20,10,99,217])),2))),F/'SurfaceO.dds')";new="orm=Image.fromarray(np.uint8(np.stack((np.full_like(x,238),np.choose(cell,[123,163,78,85]),np.choose(cell,[20,10,99,217])),2))).convert('RGBA');orm.putalpha(0);rgbtex(orm,F/'SurfaceO.dds')";assert old in s;p.write_text(s.replace(old,new))
p=C/'vault_game.j';s=p.read_text().replace('call VaultSet(78,0)','call VaultSet(78,0)')
# A unit made in the room cannot walk past its boundary and become a free deployment.
s+='''
function VaultBoundaryLeft takes nothing returns nothing
    local unit u=GetLeavingUnit()
    if LoadBoolean(udg_NzLedger,GetHandleId(u),-14500) and LoadInteger(udg_NzLedger,GetHandleId(u),-14507)==1 and GetWidgetLife(u)>.405 then
        call SetUnitPosition(u,-27392.,-27392.)
        call IssueImmediateOrder(u,"stop")
    endif
    if u==gg_unit_U000_0163 then
        call VaultClose()
    endif
    set u=null
endfunction
'''
s=s.replace('call SaveInteger(udg_NzLedger,-14503,slot,dest)','call SaveInteger(udg_NzLedger,-14503,slot,dest)\n        call SaveInteger(udg_NzLedger,GetHandleId(u),-14507,IntegerTertiaryOp(dest==0,1,2))');s=s.replace('call RemoveUnit(u)','call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),-14507)\n            call RemoveUnit(u)')
p.write_text(s)
p=C/'vault_compile.py';s=p.read_text().replace("'call TriggerAddAction(t,function VaultGateCheck)','set t=CreateTrigger()'","'call TriggerAddAction(t,function VaultGateCheck)','set t=CreateTrigger()','call TriggerRegisterLeaveRectSimple(t,Rect(-29212.,-28742.,-25572.,-26042.))','call TriggerAddAction(t,function VaultBoundaryLeft)','set t=CreateTrigger()'")
p.write_text(s)

