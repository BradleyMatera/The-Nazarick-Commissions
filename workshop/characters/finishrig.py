from build import *
s=(C/'studio.cjs').read_text()
s=s.replace("head=B(/^hd_anim_bind_jnt$|^bone_head$/i)","head=B(/^hd_anim_bind_jnt$|^bone_head$/i,B(/(?:left_head|bear_head|head)_bind_jnt|bone_head_left/i))")
s=s.replace("H=clamp((hp[2]-cp[2])*.38,5,15)","H=clamp((hp[2]-cp[2])*.45,6.5,19)")
s=s.replace("if(human&&/hair|helmet|tiara|beard|eyebrow/.test(g.Name))continue;","if(human&&/hair|helmet|tiara|beard|eyebrow/.test(g.Name))continue;\n  if(d.raw==='N001'&&/hair|weapon/.test(g.Name))continue;")
s=s.replace("if((d.raw==='N001')&&z>hp[2]+H*.45&&Math.abs(y-hp[1])<31)continue;","if(d.raw==='N001'&&z>hp[2]-H*.85)continue;")
s=s.replace("hp[0]+(x+.55)*h","hp[0]+(x+.85)*h").replace("mat('Wardrobe\\\\F'+name+'.dds')","mat('Wardrobe\\\\F'+name+'.blp')")
(C/'studio.cjs').write_text(s)
s=(C/'identity.cjs').read_text()
s=s.replace('if(coc){for(let side',"""if(coc){
   let p=[hp[0]+3,0,hp[2]],sz=ht;
   ball(head,3,p,[sz*.109,sz*.118,sz*.108]);
   for(let sg of [-1,1]){
    ball(head,4,a(p,sz*.082,sg*sz*.062,sz*.013),[sz*.038,sz*.048,sz*.022]);
    chain(head,4,[a(p,4,sg*4,9),a(p,1,sg*8,16),a(p,-4,sg*10,29)],[2.8,2.1,.29]);
    chain(head,7,[a(p,9,sg*10,-3),a(p,16,sg*13,-7),a(p,24,sg*6,-2)],[4.1,2.9,.25]);
    for(let k=0;k<5;k++){let zz=cp[2]-k*7;ball(chest,k%2?3:4,[cp[0]+14,sg*(11-k),zz],[11,14-k*.7,5.3]);}
   }
   for(let k=0;k<5;k++){let v=a(cp,-11,0,10-k*8);chain(chest,4,[v,a(v,-6,0,2),a(v,-14,0,8)],[4.1,2.7,.18]);}
  } 
 if(d.raw==='NZ05'){let h=hi;ball(head,1,a(hp,h*.8,0,h*.12),[h*.82,h*.61,h*.41]);ball(head,0,a(hp,h*1.52,0,h*.24),[h*.21,h*.34,h*.17]);for(let sg of [-1,1])chain(head,2,[a(hp,0,sg*h*.62,h),a(hp,-h*.2,sg*h*.92,h*.4),a(hp,-h*.38,sg*h*.86,-h*.41)],[h*.39,h*.36,h*.08]);}
 if(d.raw==='NZ11'){let sn=a(hp,31,0,-8);for(let sg of [-1,1]){ball(head,6,a(sn,3,sg*2.5,-5),[2.7,2.2,6.8]);for(let k=0;k<4;k++)chain(head,6,[a(sn,0,sg*5,-k),a(sn,0,sg*18,k-4),a(sn,-3,sg*(28+k*2),k*2-5)],[.55,.36,.08]);}let t=a(cp,-54,0,-17);chain(pelvis,7,[t,a(t,-21,0,5),a(t,-37,6,19),a(t,-46,13,32),a(t,-54,18,29)],[7,6,4,2,.3]);}
 if(d.raw==='NZ07'){for(let k=-3;k<=3;k++){let t=k/3,p=a(hp,7,t*4,1);chain(head,4,[p,a(p,5,t*2,-4),a(p,7,t*3,-9),a(p,4,t*5,-14)],[2,1.8,1.2,.21]);}}
 if(coc){for(let side""")
(C/'identity.cjs').write_text(s)
for p in (C/'studio/art').glob('F*.dds'):
 im=Image.open(p).convert('RGB')
 (p.with_suffix('.blp')).write_bytes(blp(im))
p=C/'packstudio.py';s=p.read_text().replace("if p.suffix=='.dds':","if p.suffix in ('.dds','.blp') and not (p.name.startswith('F') and p.suffix=='.dds'):");p.write_text(s)

