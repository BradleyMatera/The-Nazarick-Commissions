"""Build matching release archives alongside the current public release."""
from officer_film_art import *
from stage_spell_release import repack
release=folder/'release';release.mkdir(exist_ok=True)
support=(
 'officer_signatures.py','officer_signatures.cjs','officer_film_art.py','officer_cast_staging.py',
 'officer_named_magic.py','officer_practice_room.py','film_weapon_fit.py','officer_hand_actions.py','officer_native_glow.py','officer_evidence.py','officer_film_lessons.py','officer_film_posters.py','officer_film_comparisons.py','film_motion_sheets.py','film_grip_strips.py','film_coverage.py','release_preflight.py','verify_officer_publication.py',
 'stage_officer_review.py','film_officers.py','film_capture.py','film_review.py','film_frames.py',
 'encode_officer_films.py','check_officer_grips.py','officer_film_guide.py','assemble_wiki.py','sync_wiki_release.py',
 'test_officer_film_guide.cjs','officer_asset_check.py','film_launch.ps1','film_repeat_take.ps1','film_public_smoke.ps1','officer_release_stage.py')
def editor():
    p=release/'World-Editor-Sources.zip';shutil.copyfile(dist/p.name,p)
    changes={f.relative_to(patchdir).as_posix():f for f in patchdir.rglob('*') if f.is_file()}
    repack(p,dict(changes))
    with ZipFile(p) as z:
        assert z.testzip() is None
        for n,f in changes.items():assert z.read(n)==f.read_bytes(),n
    print('Verified identical editor resources',len(changes),flush=True)
def sources():
    p=release/'Authoring-Art-and-Inputs.zip';shutil.copyfile(dist/p.name,p)
    files={'towns/playerhandbook/'+n:work/n for n in support}
    files.update({'towns/playerhandbook/war3map.j':patchdir/'war3map.j','characters/grip_support.py':root/'characters/grip_support.py','towns/playerhandbook/officer-film/verified-casts.json':folder/'verified-casts.json','towns/playerhandbook/Officer cast review.md':repo/'workshop/towns/playerhandbook/Officer cast review.md','towns/playerhandbook/officer-film/grips.json':folder/'grips.json','towns/playerhandbook/officer-film/guide-media/chapters.json':folder/'guide-media/chapters.json'})
    repack(p,dict(files))
    with ZipFile(p) as z:
        assert z.testzip() is None
        for n,f in files.items():assert z.read(n)==f.read_bytes(),n
def local_install():
    assert digest(folder/'reviewed.pending')==(folder/'checked.sha').read_text()
    assert digest(active)==digest(dist/asset)
    with ZipFile(release/'World-Editor-Sources.zip') as z:assert z.read('war3map.j')==(patchdir/'war3map.j').read_bytes()
    target=active.with_suffix('.pending');shutil.copyfile(folder/'reviewed.pending',target);os.replace(target,active)
    # Replace files by rename to avoid modifying a previous release through a hard link.
    temp=dist/(asset+'.next');shutil.copyfile(active,temp);os.replace(temp,dist/asset)
    for n in ('World-Editor-Sources.zip','Authoring-Art-and-Inputs.zip'):os.replace(release/n,dist/n)
    for f in patchdir.rglob('*'):
        if f.is_file():
            n=f.relative_to(patchdir).as_posix();put(n,f.read_bytes());write(n,f.read_bytes())
    for dest in (repo/'map/war3map.j',work/'war3map.j'):shutil.copyfile(patchdir/'war3map.j',dest)
    for n in support:shutil.copyfile(work/n,repo/'workshop/towns/playerhandbook'/n)
    shutil.copyfile(root/'characters/grip_support.py',repo/'workshop/characters/grip_support.py')
    d=repo/'workshop/towns/playerhandbook/officer-film';(d/'guide-media').mkdir(parents=True,exist_ok=True)
    shutil.copyfile(folder/'verified-casts.json',d/'verified-casts.json');shutil.copyfile(folder/'grips.json',d/'grips.json');shutil.copyfile(folder/'guide-media/chapters.json',d/'guide-media/chapters.json')
    p=site/'index.html';s=p.read_text(encoding='utf8')
    assert '994 MB' in s
    p.write_text(s.replace('994 MB',f'{round(active.stat().st_size/1e6):,} MB'),encoding='utf8')
if __name__=='__main__':
    import sys
    {'editor':editor,'sources':sources,'install':local_install}[sys.argv[1]]()
