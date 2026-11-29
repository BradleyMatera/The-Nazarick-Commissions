from mpq import *
from tempfile import TemporaryDirectory
import csv,re,struct
where=src.parent.parent
out=root/'expedition'
out.mkdir(exist_ok=True)
rows=[]
with TemporaryDirectory() as t:
 tmp=Path(t)/'entry'
 for path in sorted(where.rglob('*')):
  if not path.is_file() or path.suffix.lower() not in {'.w3x','.w3m','.w3n'}:continue
  row={'Map':str(path.relative_to(where)),'Bytes':path.stat().st_size}
  try:
   h=opened(path)
   def read(name):
    return tmp.read_bytes() if extract(h,name.encode(),str(tmp),0) else b''
   terrain=read('war3map.w3e')
   if terrain[:4]==b'W3E!':
    off=13
    for _ in range(2):off+=4+4*struct.unpack_from('<I',terrain,off)[0]
    w,hg=struct.unpack_from('<ii',terrain,off)
    row['Tiles']=f'{w-1}x{hg-1}'
   script=next((d for n in ['war3map.j','scripts\\war3map.j','war3map.lua','scripts\\war3map.lua'] if (d:=read(n))),b'')
   row['Script bytes']=len(script)
   for col,regex in [('Rect calls',rb'\bRect\s*\('),('Enter region',rb'\bTriggerRegisterEnter(?:Region|RectSimple)\s*\('),('Timer starts',rb'\bTimerStart\s*\('),('Dialog buttons',rb'\bDialogAddButton(?:BJ)?\s*\('),('Unit animation',rb'\bSetUnitAnimation(?:ByIndex)?\s*\('),('Spell events',rb'EVENT_PLAYER_UNIT_SPELL_EFFECT'),('Tables',rb'\bInitHashtable\s*\('),('Reposition calls',rb'\b(?:SetUnitPosition(?:Loc)?|SetUnit[XY])\s*\('),('Spawn calls',rb'\b(?:CreateUnit(?:AtLoc)?|CreateNUnitsAtLoc)\s*\('),('Cleanup calls',rb'\b(?:RemoveUnit|DestroyTimer|DestroyGroup|DestroyEffect)\s*\(')]:
    row[col]=len(re.findall(regex,script)) if script else ''
   imp=read('war3map.imp')
   row['Declared imports']=struct.unpack_from('<I',imp,4)[0] if len(imp)>=8 else ''
   row['Unit data bytes']=len(read('war3map.w3u'));row['Ability data bytes']=len(read('war3map.w3a'))
   row['Read status']='Archive open' if script else 'Archive open, script unavailable'
   cl(h)
  except (AssertionError,struct.error,OSError) as e:row['Read status']='Limited: '+str(e)
  rows.append(row)
with (out/'Local map survey.csv').open('w',newline='',encoding='utf-8-sig') as f:
 writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));writer.writeheader();writer.writerows(rows)
for r in rows:
 if '\\Season' not in r['Map']:print(r['Map'],*[r.get(k,'?') for k in ('Tiles','Rect calls','Enter region','Timer starts','Dialog buttons','Declared imports','Read status')])
print(len(rows), 'inspected',sum(bool(r.get('Script bytes')) for r in rows),'scripts')
