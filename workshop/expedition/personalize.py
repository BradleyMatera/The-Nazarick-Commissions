from pathlib import Path
r=Path(__file__).resolve().parent;p=r/'jobs.j';s=p.read_text().replace('    call NzSay(GetUnitName(lead)+" takes the lead. "+MarchBrief(s))','    call NzSay(GetUnitName(lead)+" takes the lead. "+MarchBrief(s))\n    if HaveSavedString(udg_NzLedger,-9647,EntMember(lead)) then\n        call NzSay(LoadStr(udg_NzLedger,-9647,EntMember(lead)))\n    endif')
p.write_text(s)
p=r.parent/'exp_build.py';s=p.read_text().replace(' seed=[]',' seed=[]\n for line in (out/"dispatches.txt").read_text(encoding="utf8").splitlines():\n  index,dispatch=line.split("|",1);seed.append(f"call SaveStr(udg_NzLedger,-9647,{index},{q(dispatch)})")')
p.write_text(s)
p=r/'marks.j';s=p.read_text().replace('    return GetOwningPlayer(c)==Player(5) and LoadBoolean(udg_NzLedger,-9060,CourtMember(GetUnitTypeId(c)))','    local integer i=CourtMember(GetUnitTypeId(c))\n    return i>0 and c==LoadUnitHandle(udg_NzLedger,4,i) and GetOwningPlayer(c)==Player(5) and LoadBoolean(udg_NzLedger,-9060,i)')
p.write_text(s)
p=r.parent/'exp_report.py';s=p.read_text().replace('In a district below, type','Use <code>-atlas</code> to travel to a district below. Type').replace('These tests exercise the starting folio under a particular condition.','These tests exercise the starting folio under a particular condition. The last column gives the original assignment text that appears when this companion leads an operation.').replace('<th>First spell</th></tr>','<th>First spell</th><th>At the post</th></tr>').replace(' for j in range(19,45):',' notes=dict(line.split("|",1) for line in (out/"dispatches.txt").read_text(encoding="utf8").splitlines())\n for j in range(19,45):').replace('["moves"][idx][0])}</td></tr>', '["moves"][idx][0])}</td><td>{escape(notes[str(j)])}</td></tr>')
p.write_text(s)

