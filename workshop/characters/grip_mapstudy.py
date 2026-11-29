from grip_schema import active,G,json
from mpq import opened,cl,extract
from tempfile import TemporaryDirectory
from pathlib import Path
import re,struct
def inspect():
    rows=[]
    with TemporaryDirectory(dir=G) as td:
        dst=Path(td)/'metadata'
        for path in sorted(active.parents[1].rglob('*')):
            if path.suffix.lower() not in ('.w3m','.w3x'):continue
            row={'file':str(path.relative_to(active.parents[1])),'bytes':path.stat().st_size};rows.append(row)
            try:h=opened(path)
            except AssertionError:row['readable']=False;continue
            def read(entry):
                return dst.read_bytes() if extract(h,entry.encode(),str(dst),0) else b''
            try:
                listing=read('(listfile)').lower().splitlines()
                imp=read('war3map.imp');imports=set()
                if len(imp)>=8:
                    row['declaredImports']=struct.unpack_from('<I',imp,4)[0]
                    imports={r[1:].lower() for r in imp[8:].split(bytes(1)) if r}
                paths=set(listing)|imports
                row['readable']=True
                row['namedModels']=len([s for s in paths if s.endswith((b'.mdx',b'.mdl'))])
                row['namedTextures']=len([s for s in paths if s.endswith((b'.blp',b'.dds',b'.tga'))])
                terr=read('war3map.w3e')
                if terr.startswith(b'W3E!'):
                    n=17+4*struct.unpack_from('<I',terr,13)[0]
                    n+=4+4*struct.unpack_from('<I',terr,n)[0]
                    row['terrainCells']=[v-1 for v in struct.unpack_from('<ii',terr,n)]
                j=read('war3map.j') or read('scripts\\war3map.j') or read('war3map.lua')
                if j:
                    row['nativeCalls']=[label for label,marker in {'Regions':'RegionAddRect','Camera changes':'SetCameraField','Quests':'CreateQuest','Dialogs':'DialogCreate','Chat orders':'TriggerRegisterPlayerChatEvent','Frame UI':'BlzCreateFrame','Timers':'TimerStart','Effects':'AddSpecialEffect'}.items() if marker.encode() in j]
            except (ValueError,struct.error) as e:row['metadataIssue']=str(e)
            finally:cl(h)
    (G/'local-map-study.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
    print(len(rows),'maps surveyed;',sum(r.get('readable',False) for r in rows),'readable archives')
    print([(r['file'],r['namedModels'],r.get('terrainCells')) for r in rows if 'namedModels' in r and any(k in r['file'].lower() for k in ('allstars2','tribute elite 2.3','loap '))][:12])
if __name__=='__main__':inspect()

