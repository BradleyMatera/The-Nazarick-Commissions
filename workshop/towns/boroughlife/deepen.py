from realm import *
def edit(n,a,b):
 p=work/n;s=p.read_text(encoding='utf8');assert s.count(a)==1,(n,a);p.write_text(s.replace(a,b),encoding='utf8')
edit('runtime.j','boolean force','boolean renew')
edit('runtime.j','if force or','if renew or')
edit('runtime.j','takes integer region returns','takes integer district returns')
edit('runtime.j',',2)==region and',',2)==district and')
edit('runtime.j','    return st\nendfunction','''    if st==3 and LoadInteger(udg_NzLedger,b,34)>=2 then
        return 2
    elseif st==2 and LoadInteger(udg_NzLedger,b,34)>=3 then
        return 1
    endif
    return st
endfunction''')
edit('runtime.j','    elseif st==2 then\n        if role','    elseif st==2 or st==5 then\n        if role')
edit('runtime.j','        call SaveInteger(udg_NzLedger,b,84+j,stop)','        call SaveBoolean(udg_NzLedger,b,90+j,false)\n        call SaveInteger(udg_NzLedger,b,84+j,stop)')
edit('runtime.j','    if i==0 then\n        set i=','    if i==0 and LoadBoolean(udg_NzLedger,b,19) then\n        set i=')
edit('runtime.j','    if renew or','''    if LoadReal(udg_NzLedger,-25050,LoadInteger(udg_NzLedger,b,18))>NzClock() then
        if st==0 then
            set st=5
        elseif st==1 then
            set st=2
        endif
    endif
    if renew or''')
edit('runtime.j','    if st==0 then\n        return g+', '''    if st==5 then
        return "A levy bell has reached "+g+". The watch checks travellers and sends a clerk to the gate."
    elseif st==0 then
        return g+''')
edit('runtime.j','    local integer stock\n    local unit u','    local integer stock\n    local integer j\n    local integer dest\n    local unit u')
edit('runtime.j','                if st==4 and stock>0 then','''                if st==4 and round==1 then
                    call SaveReal(udg_NzLedger,-25050,LoadInteger(udg_NzLedger,b,18),NzClock()+90.)
                elseif st!=4 and round==1 then
                    call RemoveSavedReal(udg_NzLedger,-25050,LoadInteger(udg_NzLedger,b,18))
                endif
                if st==4 and stock>0 then''')
edit('runtime.j','        call BLRefresh(n,false)\n        set n=n+5','''        if BLPhase()==2 and LoadInteger(udg_NzLedger,b,33)==1 and LoadInteger(udg_NzLedger,b,31)<=2 then
            call SaveInteger(udg_NzLedger,b,35,IMinBJ(8,LoadInteger(udg_NzLedger,b,35)+1))
        endif
        call BLRefresh(n,false)
        set j=0
        loop
            exitwhen j>=3
            set u=LoadUnitHandle(udg_NzLedger,b,80+j)
            set dest=LoadInteger(udg_NzLedger,b,84+j)
            if not LoadBoolean(udg_NzLedger,b,90+j) and IsUnitInRangeXY(u,LoadReal(udg_NzLedger,b,100+dest),LoadReal(udg_NzLedger,b,110+dest),105.) then
                if j==1 and dest==3 then
                    call SetUnitAnimation(u,"attack")
                elseif j==2 and dest==2 then
                    call SetUnitAnimation(u,"stand talk")
                else
                    call SetUnitAnimation(u,"stand")
                endif
                call QueueUnitAnimation(u,"stand")
                call SaveBoolean(udg_NzLedger,b,90+j,true)
            endif
            set j=j+1
        endloop
        set n=n+5''')
edit('build.py','  for j,v in enumerate([name,gate', '''  realmgroup=([6,5,6,6,7,8,9,6,6,6,6,6,6,6,10,10,10,10,5,9,9,9,9,9,14,60,11,12,61,62,63,64,65,66,14,67,68,69,70,71,72,73,74,75,76,2,4,3,13,14])[n-1]
  sets.append(f'call SaveInteger(udg_NzLedger,{b},18,{realmgroup})')
  sets.append(f'call SaveBoolean(udg_NzLedger,{b},19,{str(realmgroup<60).lower()})')
  for j,v in enumerate([name,gate''')
# Give each street its own bends, roof line and market width, with those same points used for AI movement.
edit('land.py','  found=None','''  spread=.87+.075*(n%5)
  curve=(n%7-3)*13
  def district(z):
   v=z.astype(float).copy();v[:,0]*=spread;v[:,0]+=curve*np.clip((v[:,1]+360)/500,0,1);v[:,1]*=.94+.035*(n%4)
   return v
  found=None''')
edit('land.py','(z@mat+[cx,cy])','(district(z)@mat+[cx,cy])')

