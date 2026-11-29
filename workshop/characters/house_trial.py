from house_archive import *
p=H/'HouseholdTwins.j';s=p.read_text(encoding='utf8')
s=s.replace('    call SetUnitAnimationByIndex(u,18)','''    call CompanyCast(u,v,LoadInteger(udg_NzLedger,raw,1),GetUnitX(v),GetUnitY(v))
    call SetUnitAnimationByIndex(u,18)
elseif phase==26 then
    call HouseEvidence("frame",I2S(80+plate)+"_cast")
    call HouseEvidence("other"+id,I2S(GetUnitAbilityLevel(u,LoadInteger(udg_NzLedger,raw,1)))+" / "+I2S(IntegerTertiaryOp(LoadReal(udg_NzLedger,GetHandleId(u),LoadInteger(udg_NzLedger,raw,1))>NzClock(),1,0)))''')
s=s.replace('    if phase==0 then\n        call VaultEnter()','    if phase==0 then\n        call VaultEnter()')
# Initialize the actual character folio tables, which are normally loaded on selection.
s=s.replace('    call SaveUnitHandle(udg_NzLedger,-21802,1,u)','    call ExecuteFunc("CourtLoad"+I2S(2+n))\n    call SaveUnitHandle(udg_NzLedger,-21802,1,u)')
p.write_bytes(enc(s));compilej(p);h=opened(root/'NewWorldQA-HouseholdTwins.w3x',False)
try:assert add(h,str(p),b'war3map.j',0x80000200,2,2)
finally:cl(h)

