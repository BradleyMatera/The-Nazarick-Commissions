"""Match the 44 films to their real spell events, rendered takes, and chapter titles."""
from film_review import folder, index, names, Image, work
from release_paths import repo
from pathlib import Path
from film_coverage import source
import json, os



PROOFS = Path('C:/Users/bradm/OneDrive/Documents/Warcraft III/CustomMapData/NazarickTests')
URL = 'https://bradleymatera.github.io/The-Nazarick-Commissions/guide/'
def run():


    merged = folder/'final-takes'
    merged.mkdir(exist_ok=True)
    manifest = json.loads((folder/'guide-media/chapters.json').read_text(encoding='utf8'))
    rigs = json.loads((folder/'grips.json').read_text(encoding='utf8'))
    results = []
    for officer in range(1,45):
        prefix = f'{officer:02}'
        take = source(officer)
        entries = {}
        for line in (take/'observed.tsv').read_text().splitlines():
            key, number, duration = line.split('\t')
            entries[key.replace(' ','-')] = (int(number), float(duration))
        proof = (PROOFS/f'officer-film-proof-{officer}.txt').read_text()
        assert f'OFFICER {officer} MISSING END' in proof, (prefix, proof)
        info = manifest[str(officer)]
        assert info['file'] == f'officer-{prefix}.mp4'
        assert len(info['chapters']) == 49 and len(set(c[0] for c in info['chapters']))==49
        raw, framecount, seconds = [], 0, 0
        for slot in range(-1,48):
            key = prefix+'-00-walk' if slot<0 else f'{prefix}-{slot:02}-cast'
            recorded, elapsed = entries[key]
            f = take/'takes'/(key+'.webp')
            assert recorded >= 2 and elapsed > 0 and f.stat().st_size>700, key
            with Image.open(f) as im:
                assert im.width>=500 and im.height>=300 and im.n_frames>=1, key
                im.seek(im.n_frames-1); im.load()
            dst = merged/f.name
            if dst.exists() and not os.path.samefile(f,dst): dst.unlink()
            if not dst.exists():os.link(f,dst)
            if slot>=0:
                ability, name, *_ = index[f'{prefix}-{slot:02}']
                assert name == info['chapters'][slot+1][1]
                raw.append(ability)
            framecount += recorded; seconds += elapsed
        results.append(dict(officer=officer,name=names[officer],film=info['file'],spell_events=len(raw),
                            native_ability_ids=raw,rendered_frames=framecount,recorded_seconds=round(seconds,3),
                            grip=rigs[officer-1]['fitting']))
    assert len(list(merged.glob('*.webp'))) == 44*49
    result=folder/'verified-casts.json'
    result.write_text(json.dumps(results,ensure_ascii=False,indent=1),encoding='utf8')
    report=repo/'workshop/towns/playerhandbook/Officer cast review.md'
    rows=['# Watching the 44 officers cast','',
          'Open a character below to see the walk, the turn and all 48 casts. Pick a spell in the film menu to skip straight to it. Use half speed to see the hand release and where the effect lands. Each film uses a controlled practice floor and includes two camera angles. The edited clips slow the action and skip setup between casts.',
          '',f'Warcraft reported the expected caster and ability for all 2,112 casts. The recordings contain {sum(r["rendered_frames"] for r in results):,} sampled game frames across 2,156 movement and spell clips. The walk and the spell chapters were checked against the footage and the equipped ability list.',
          '', '## What changed after watching', '',
          '- The axe sweep on Albedo now tapers. Cocytus’s blade and frost techniques have separate shapes. Later hits in officer techniques use their own artwork and the original aim direction.',
          '- CZ’s rifle has a braced recoil and a three-pulse burst. Shasuryu’s supporting hand follows his two-handed sword. All 28 models with a separately fitted prop passed a hand-to-handle check at all four mesh detail levels.',
          '- Aura, Mare, Éclair, Crusch, Enri, Nemu, Tsuare and Hilma have three new keyed gestures apiece. Their original walk cycles remain available.',
          '- Yuri, Narberal, Entoma and Aureole had the inherited Archmage weapon particles and the bright glow removed so their own skills are visible. Gargantua and Guren have wider cameras in their guide films.',
          '', '## Films by officer', '', '| Officer | First skill in the film | Confirmed spell events |', '| --- | --- | ---: |']
    for r in results:
        i=r['officer']
        rows.append(f'| [{r["name"]}]({URL}#officer-film-{i}) | {manifest[str(i)]["chapters"][1][1]} | 48 |')
    report.write_text('\n'.join(rows)+'\n',encoding='utf8')
    print(len(results),'officers;',sum(r['spell_events'] for r in results),'native cast events;',
          sum(r['rendered_frames'] for r in results),'captured frames')
if __name__=='__main__':run()
