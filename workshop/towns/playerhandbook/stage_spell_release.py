from spell_presentation import *
def repack(path, updates):
    tmp=path.with_suffix('.next')
    with ZipFile(path) as src,ZipFile(tmp,'w',8,compresslevel=4) as dst:
        for entry in src.infolist():
            if entry.filename in updates:
                dst.write(updates.pop(entry.filename),entry.filename)
            else:
                with src.open(entry) as inp,dst.open(entry,'w') as target:shutil.copyfileobj(inp,target,1024*1024)
        for name,file in updates.items():dst.write(file,name)
    os.replace(tmp,path)
def main():
    assert digest(active)==digest(audit/'map.pending')
    before=audit/'inventory-before.json'
    if not before.exists():shutil.copyfile(audit/'inventory.json',before)
    shutil.copyfile(active,dist/asset)
    changed={p.relative_to(out).as_posix():p for p in out.rglob('*') if p.is_file()}
    repack(dist/'World-Editor-Sources.zip',dict(changed))
    sources=repo/'workshop/towns/playerhandbook'
    for name in ('spell_artwork.py','spell_effects.cjs','spell_presentation.py','audit_spell_art.py','check_visual_assets.py','spell_card_art.py','proof_spell_batch.py','assemble_wiki.py'):
        shutil.copyfile(work/name,sources/name)
    shutil.copytree(work/'spell-library',sources/'spell-library',dirs_exist_ok=True)
    for name in ('war3map.j','war3map.w3a'):
        shutil.copyfile(out/name,work/name)
    shutil.copyfile(out/'war3map.j',repo/'map/war3map.j')
    inputs={'towns/playerhandbook/war3map.j':out/'war3map.j','towns/playerhandbook/war3map.w3a':out/'war3map.w3a','towns/playerhandbook/wiki-units.w3u':out/'war3map.w3u'}
    for p in artdir.glob('*.png'):inputs['towns/playerhandbook/visual-audit/paintings/'+p.name]=p
    repack(dist/'Authoring-Art-and-Inputs.zip',inputs)
    page=site/'index.html';html=page.read_text(encoding='utf8').replace('1.07 GB','973 MB');page.write_text(html,encoding='utf8')
if __name__=='__main__':main()

