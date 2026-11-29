"""Retire the inherited Archmage emitters while preserving all transform nodes."""
from check_officer_grips import gb
from officer_film_art import *

MODELS = ('EM00', 'EM02', 'EM05', 'NZ03')
DONOR = {b'HeroArchMageAttack', b'HeroArchMageSpell', b'HeroArchMageWeapon', b'Hero_Glow'}

def transform_node(record):
    size = struct.unpack_from('<I', record, 4)[0]
    node = bytearray(record[4:4+size])
    # Generic helper retains the original pivot, object ID, parent, and animation.
    # The two emitter-specific flags do not belong to a transform-only object.
    flags = struct.unpack_from('<I', node, 92)[0]
    struct.pack_into('<I', node, 92, flags & 0xff)
    return bytes(node)

def build():
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        for raw in MODELS:
            path = f'House/{raw}.mdx'
            chunks = dict(gb.chunks(z.read(path)))
            records, seen, helpers = [], set(), []
            for record in gb.entries(chunks[b'CORN']):
                name = record[8:88].split(b'\0')[0]
                if name in DONOR:
                    seen.add(name)
                    helpers.append(transform_node(record))
                    continue
                records.append(record)
            assert seen == DONOR
            if records:
                chunks[b'CORN'] = b''.join(records)
            else:
                del chunks[b'CORN']
            chunks[b'HELP'] = chunks.get(b'HELP',b'') + b''.join(helpers)
            writefile(path,b'MDLX'+b''.join(k+struct.pack('<I',len(v))+v for k,v in chunks.items()))
            print(raw, 'retired the donor weapon and hero-glow emitters', flush=True)
if __name__ == '__main__':
    build()
