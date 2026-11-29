from pathlib import Path
p=Path(__file__).parent
f=p/'materials.py';s=f.read_text();extra="""extra=Image.open(C/'Supporting faces.png').convert('RGB')
tiles={4:0,5:1,6:2,7:3,13:4,15:5,29:6,30:7,31:8,36:9,37:10,38:11,62:12,63:13,61:14,64:15}
for row in rows:
 if row['group']=='court' or row['index'] not in tiles:continue
 j=tiles[row['index']];w,h=extra.size;im=extra.crop((j%4*w//4,j//4*h//4,(j%4+1)*w//4,(j//4+1)*h//4))
 row['face']=16+j
 (art/(row['raw']+'Face.blp')).write_bytes(blp(im.resize((256,256))))
 for disabled in (False,True):
  loc=out/'ReplaceableTextures'/('CommandButtonsDisabled' if disabled else 'CommandButtons');file=loc/(('DIS' if disabled else '')+'BTNCast'+row['raw']+'.blp')
  port=im.resize((64,64));file.write_bytes(blp(port.point(lambda v:int(v*.42)) if disabled else port))
(C/'cast.json').write_text(json.dumps(rows,indent=1),encoding='utf8')
"""
if 'extra=Image.open' not in s:f.write_text(s+'\n'+extra)
f=p/'court.cjs';s=f.read_text().replace(' return s\n',""" if(j===0){let h=[12,-26,99];for(let side of [-1,1]){let e=[18+side*6,-26+side*18,103],tail=[10,-26+side*9,92];s.face([h,e,add(e,[3,side*4,9]),tail],3,7);rod(3,5,h,e,1.4,.6)}}
 if(j===3){for(let d of [-1,1]){let upper=arms(d),lower=d<0?10:11;
  chain(lower,3,[[-8,d*20,67],[-12,d*37,47],[5,d*49,39]],[5,4.3,3]);
  blade(lower,6,[5,d*49,39],[24,d*76,62],3.1);
  blade(upper,7,[11,d*38,55],[17,d*65,99],4);
  for(let k=0;k<3;k++){let p=[1,d*10,16+k*8];plume(d<0?1:2,4,p,add(p,[-5,d*6,12]),3.8)}
 }}
 if(j===5){let p=[8,-27,58];chain(3,4,[p,add(p,[3,-5,27]),add(p,[7,-8,60]),add(p,[11,-11,91])],[2.,6.1,4.3,.15]);}
 return s
""")
f.write_text(s)
f=p/'sculpt.cjs';s=f.read_text();start=s.index(';/* cut away front');end=s.index('\n }',start);s=s[:start]+";}"+s[end:]
anchor=" if(i===62)"
extra=""" if(i===9){for(let d of [-1,1]){for(let k=0;k<3;k++){let a=armside(d);ball(a,7,[0,d*(19+k*1.8),80-k*2.2],[9-k,6,3]);}ribbon(0,5,[[9,d*12,75],[13,d*4,68],[10,d*8,58]],[.8,1,.45])}}
 if(i===10){rod(0,0,[-4,12,53],[-13,29,16],2.8,2.1);rod(0,5,[-4,12,53],[-3,11,57],3.3,3.1);}
 if(i===17){for(let k=0;k<5;k++){let a=k*1.256;ball(0,5,[14,6+2.2*Math.cos(a),76+2.2*Math.sin(a)],[1.5,1.7,1.6])}blade(3,0,[9,-23,51],[38,-47,120],5.2);}
 if(i===18){for(let d of [-1,1]){ribbon(5,3,[[8,d*5,113],[11,d*12,106],[9,d*14,96],[4,d*13,84]],[2.8,2.7,2.5,2.4],[1,0,0]);}}
 if(i===19){let h=[15,-25,83];for(let d of [-1,1]){rod(3,7,h,add(h,[d*13,0,0]),5.9,7.9,8);rod(3,5,add(h,[d*10,0,0]),add(h,[d*11,0,0]),8.2,8.2,8);}}
 if(i===29||i===30){for(let d of [-1,1])ribbon(0,0,[[8,d*14,78],[14,d*4,71],[10,-d*8,58]],[1.8,1.8,1.1]);}
"""
s=s.replace(anchor,extra.replace('armside(d)','d<0?3:4')+anchor);f.write_text(s)
f=p/'build.py';s=f.read_text();a="  if v['group']!='court':patchrow";s=s.replace(a,"""  if v['group']=='city':
   ix=v['index'];scale={1:.93,2:.83,3:.89,5:.87,9:1.10,11:1.08,14:.84,16:.94,18:.75,19:1.12,20:.95,29:.89,30:.89,39:1.33,40:1.25}.get(ix,.82 if ix>=47 else 1.)
   patchrow(row,'usca',1,scale)
"""+a);f.write_text(s)

