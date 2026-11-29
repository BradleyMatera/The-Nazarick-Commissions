from pathlib import Path
root=Path(__file__).resolve().parent.parent
p=root/'council_sites.py';s=p.read_text().replace('clearance,2900)-dist*.27','clearance,2900)-dist*.27+55*math.cos(math.radians(a-[60,165,135,270,45,225,225,30,315,70,65,120,140,210,300][r]))');p.write_text(s)
p=root/'charter_build.py';s=p.read_text().replace('def seed():','def seed(sites):')
s=s.replace('  lines+= [f"set post=CreateUnit','  dx,dy=sites[r]\n  lines+= [f"set post=CreateUnit').replace('NzRegionX({r})-240.,NzRegionY({r})+360.','NzRegionX({r})+({dx}.),NzRegionY({r})+({dy}.)')
s=s.replace('def modify(s):','def modify(s,sites):').replace("+seed()+'function NzChat", "+seed(sites)+'function NzChat")
s=s.replace(" s=modify(inputs['war3map.j'].decode().replace('\\r',''));"," from council_sites import arrange,tracks\n original=inputs['war3map.j'].decode().replace('\\r','');sites=arrange(original,inputs['war3map.wpm']);s=modify(original,sites);").replace("'war3map.wts','war3map.w3u']:","'war3map.wts','war3map.w3u','war3map.w3e','war3map.wpm']:")
s=s.replace(" assert inputs['war3map.w3u'].count"," edits['war3map.w3e']=tracks(original,sites,inputs['war3map.w3e'])\n assert inputs['war3map.w3u'].count")
p.write_text(s)
p=root/'council'/'menu.j';s=p.read_text().replace('call NzButton(d,"Read district dispatch",7165)','call NzButton(d,"Read district dispatch",7165)\n        call NzButton(d,"Locate field office on minimap",7166)').replace('action<=7165 then','action<=7166 then').replace('        elseif action==7164 and','        elseif action==7166 then\n            call MarchPin(LoadUnitHandle(udg_NzLedger,DCKey(r),0))\n        elseif action==7164 and')
p.write_text(s)

