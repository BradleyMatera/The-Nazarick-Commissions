from build import *
from tempfile import TemporaryDirectory
def verify():
 with TemporaryDirectory() as t:
  a,b=Path(t)/'x',Path(t)/'y';h=opened(target);o=opened(basefile)
  try:
   assert extract(h,b'(listfile)',str(a),0) and extract(o,b'(listfile)',str(b),0)
   dest=set(x.lower() for x in a.read_text().splitlines());orig=set(x.lower() for x in b.read_text().splitlines())
   changes={str(x.relative_to(out)).lower():x for x in out.rglob('*') if x.is_file()}
   assert dest==orig|set(changes)
   for key in sorted(dest-{'(attributes)','(listfile)'}):
    assert extract(h,key.encode(),str(a),0),key
    if key in changes:assert a.read_bytes()==changes[key].read_bytes(),key
    else:assert extract(o,key.encode(),str(b),0) and a.read_bytes()==b.read_bytes(),key
   for model in (out/'Cast').glob('*.mdx'):
    data=model.read_bytes();offset=4;parts={}
    while offset<len(data):
     title,sz=struct.unpack_from('<4sI',data,offset);offset+=8;parts[title]=data[offset:offset+sz];offset+=sz
    assert offset==len(data) and b'SEQS' in parts and b'GEOS' in parts
    texs=parts[b'TEXS'];assert len(texs)%268==0
    for off in range(0,len(texs),268):
     tex=texs[off+4:off+264].split(b'\x00')[0].decode().lower()
     if tex:assert tex in dest,(model.name,tex)
    if re.fullmatch(r'(?:[A-Z]\w{3}|tU\d\d|nzB\d)',model.stem):assert b'Spell Special One' in parts[b'SEQS'] and b'Spell Special Two' in parts[b'SEQS']
   j=(out/'war3map.j').read_text(encoding='utf8');assert 'FigureShow' not in j and 'FigureArts' not in j
   for row in rows:
    k=row['raw'];assert f'Cast\\{k}.mdx'.lower() in dest
    if row['group']=='scene':continue
    for slot in range(8 if row['group']=='court' else 2):assert q(f'Cast\\{k}V{slot}.mdx') in j
   assert len(list((out/'Cast').glob('*.mdx')))==595
  finally:cl(h);cl(o)
 print('Round trip verified for',len(dest),'archive members, 123 rigs and 472 mapped effects. All model materials resolve inside the map.')
if __name__=='__main__':verify()

