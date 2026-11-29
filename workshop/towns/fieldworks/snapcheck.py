from base_fw import *
p=base/'accept_fw.py';s=p.read_text(encoding='utf8')
old="   assert int(id_)==int.from_bytes(f'vQ0{k}'.encode(),'big') and math.dist((x,y),pos)<9,(k,st,id_,x,y,pos)"
new="""   # The engine may center a native building on a 128-unit foundation cell. Check
   # the exact nearest cell as well as the requested coordinates and the saved walk map.
   nearest=tuple(round(v/128)*128 for v in pos)
   ground=np.frombuffer((start/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920)
   assert int(id_)==int.from_bytes(f'vQ0{k}'.encode(),'big') and (math.dist((x,y),pos)<1 or (x,y)==nearest) and not (ground[int((y+30720)//32),int((x+30720)//32)]&2),(k,st,id_,x,y,pos)"""
assert old in s;p.write_text(s.replace(old,new),encoding='utf8')

