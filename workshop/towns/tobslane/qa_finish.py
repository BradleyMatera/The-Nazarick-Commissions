from project_fs import *
p=here/'trial_fs.py';s=p.read_text()
s=s.replace('call DCRemoteOrder("-send 33 "+I2S(r+1)+" aid")','call DCRemoteOrder("-send 7 "+I2S(r+1)+" aid")').replace('            call DCRemoteOrder("-recall 33")','            call DCRemoteOrder("-recall 7")')
prefix=r'''local integer uid=330
local integer j
local unit u
local string line
loop
    exitwhen uid>335
    set j=0
    set line=""
    loop
        exitwhen j==2
        set u=LoadUnitHandle(udg_NzLedger,-23100-uid,j)
        set line=line+I2S(BlzGetUnitSkin(u))+"|"
        set j=j+1
    endloop
    call FSLog("skins"+I2S(uid),line)
    set uid=uid+1
endloop
call FSLog("rulers",R2S(GetUnitX(gg_unit_Orex_0006))+"|"+R2S(GetUnitY(gg_unit_Orex_0006))+"|"+R2S(GetUnitX(gg_unit_Odrt_0016))+"|"+R2S(GetUnitY(gg_unit_Odrt_0016)))
set u=null
'''
s=s.replace('function FSStart takes nothing returns nothing\n','function FSStart takes nothing returns nothing\n'+prefix);p.write_text(s)
p=here/'accept_fs.py';s=p.read_text().replace("else 'ForestScripture01'","else 'ForestScriptureWatch'")
s=s.replace(' distances=[]',""" for j,row in enumerate(roles):
  assert [int(v) for v in val('skins'+str(330+j)).strip('|').split('|')]==[int.from_bytes(k.encode(),'big') for k in row[2:]],(j,val('skins'+str(330+j)))
 heroes=json.loads((here/'layout.json').read_text())['heroes'];x,y,a,b=map(float,val('rulers').split('|'))
 assert math.dist((x,y),heroes['Orex'])<320 and math.dist((a,b),heroes['Odrt'])<320,(x,y,a,b,heroes)
 distances=[]""")
p.write_text(s)
p=here/'audit_fs.py';s=p.read_text().replace(" for n,size,step in", """ dd=bytearray((inp/'war3map.doo').read_bytes())
 for ptr in layout['trees']:
  assert dd[ptr:ptr+4]==b'LTlt' and reg(*struct.unpack_from('<ff',dd,ptr+8))==2
  sx,sy,sz=struct.unpack_from('<fff',dd,ptr+24);struct.pack_into('<fff',dd,ptr+24,sx*.62,sy*.62,sz*.47)
 assert bytes(dd)==(out/'war3map.doo').read_bytes()
 for n,size,step in""");p.write_text(s)

