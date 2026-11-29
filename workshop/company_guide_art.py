from company_guide import *
import struct
def button(path):
 b=(outdir/path).read_bytes();w,h=struct.unpack_from('<II',b,12);pal=np.frombuffer(b[156:1180],np.uint8).reshape(256,4)[:,[2,1,0]];pixels=np.frombuffer(b,np.uint8,count=w*h,offset=struct.unpack_from('<I',b,28)[0]).reshape(h,w);return embed(Image.fromarray(pal[pixels]))
def finish():
 main();p=folder/'Court of Nazarick Field Guide.html';s=p.read_text(encoding='utf8');a=s.index('const roster=')+len('const roster=');b=s.index(';const sel=',a);rows=json.loads(s[a:b])
 for j,kit in enumerate(kits):
  for k in range(8):rows[j+1][2][k//4][1][k%4].append(button(icon(j,k)))
 s=s[:a]+json.dumps(rows,ensure_ascii=False).replace('</','<\\/')+s[b:]
 s=s.replace('[k,[spell,desc,cd,range]]','[k,[spell,desc,cd,range,buttonImage]]').replace("let tile=el('div','','power');tile.append","let tile=el('div','','power');if(buttonImage){let img=el('img');img.src=buttonImage;img.alt='';img.className='skillart';tile.append(img)}tile.append")
 s=s.replace('</style>','.skillart{height:48px;width:48px;float:right;margin:0 0 .4rem .6rem;border-radius:5px}.figure{width:110px;height:110px;float:right;object-fit:contain;background:#202c29;border-radius:7px;margin:0 0 7px 12px}.regions details[open]{display:flow-root}</style>',1)
 unitdata={r[1]:{v[0]:v[4] for v in r[2]} for r in parse((outdir/'war3map.w3u').read_bytes())[1]}
 for j,kit in enumerate(kits):
  head=f'<small>{escape(kit["school"])}</small></summary>'
  unit=Image.frombytes('RGBA',(250,250),(folder/'portraits'/(kit['raw']+'.rgba')).read_bytes());unit.thumbnail((145,145),Image.Resampling.LANCZOS)
  assert s.count(head)==1
  obj=unitdata[kit['raw']];weapon=''
  if obj.get('uaen')==0:weapon='<p>This household member acts through service orders and has no ordinary weapon attack.</p>'
  elif all(field in obj for field in ['ua1w','ua1r','ua1c']):weapon=f'<p>Ordinary attack range {obj["ua1r"]}. Base weapon recovery {obj["ua1c"]:.2f}s.</p>'
  s=s.replace(head,head+'<img class="figure" alt="Model render" src="'+embed(unit)+'">'+weapon)
 pointers={3:('The frozen lake and the lizardman campaign','https://overlord-anime.com/_season2/story/?ep=4'),5:('The duel with Ainz','https://overlord-anime.com/_season1/story.html?st=13'),10:('The battle in the cemetery','https://overlord-anime.com/_season1/story.html?st=8'),13:('The capital battle','https://overlord-anime.com/_season2/story/?ep=12'),15:('Gargantua at the lake','https://overlord-anime.com/_season2/story/?ep=4'),21:('Intruders in the Tomb','https://overlord-anime.com/_season2/story/?ep=21'),31:('Carne and its goblin army','https://overlord-anime.com/_season2/story/?ep=25'),26:('The Dark Warrior, volume two','https://yenpress.com/series/overlord')}
 for j,(label,url) in pointers.items():
  head='<small>'+escape(kits[j]['school'])+'</small></summary>';start=s.index(head);end=s.index('</details>',start)
  s=s[:end]+'<p><a href="'+url+'">'+label+'</a></p>'+s[end:]
 artnote='<details id="portrait-materials"><summary>Portrait materials and art direction</summary><p>The eight supplementary portraits were painted with the built-in ImageGen tool and converted into Warcraft textures. <a href="Court%20portrait%20materials.png">Open the source atlas</a>.</p><p>'+escape((folder/'portrait-production.txt').read_text(encoding='utf8'))+'</p></details>'
 s=s.replace('</footer>',artnote+'</footer>',1)
 p.write_text(s,encoding='utf8')
 return p,rows
if __name__=='__main__':
 p,rows=finish()
 assert len(rows)==45 and all(sum(len(page[1]) for page in row[2])==48 for row in rows[1:]) and sum(len(page[1]) for page in rows[0][2])==60
 print(p,p.stat().st_size,'bytes; 60 Ainz entries, 44 x 48 companion preparations, 352 illustrated new actions')

