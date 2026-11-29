from pathlib import Path
def change(name,pairs):
 p=Path(name);s=p.read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s,(name,a[:90]);s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
change('company_design.py',[
 ('assert len(kits)==44','''assert len(kits)==44
for row,line in zip(kits,(folder/'disciplines.txt').read_text(encoding='utf8').splitlines(),strict=True):
 raw,school,*moves=line.split('|')
 assert raw==row['raw'] and len(moves)==4
 row['discipline']=school
 row['moves'].extend([s.split(';') for s in moves])'''),
 ("return 'Rv'+","return ('Rv' if k<4 else 'Rw')+"),('(j%9)*4+k]','(j%9)*4+k%4]'),
 ("return [6,10,14,23][k]+","return ([6,10,14,23] if k<4 else [8,12,16,25])[k%4]+")
])
change('company_build.py',[
 ("character folio with B.","character folio with B."),("eleven pages","twelve pages"),("('ahky',3,'QWER'[k],0,0),('abpx',0,k,0,0)","('ahky',3,'QWER'[k%4],0,0),('abpx',0,k%4,0,0)"),
 ("+'QWER'[k]+", "+'QWER'[k%4]+"),('orderlist[shape][k]','orderlist[shape][k%4]'),("+kit['school']+'|r'", "+(kit['school'] if k<4 else kit['discipline'])+'|r'"),
 (";s=s.replace(section,mod)",""";mod=mod.replace('endfunction',f"    call SaveStr(udg_NzLedger,'{raw}',111,{q(kit['discipline'])})"+chr(10)+''.join(f"    call SaveInteger(udg_NzLedger,'{raw}',{44+k},'{spellid(j,k+4)}')"+chr(10) for k in range(4))+'endfunction');s=s.replace(section,mod)"""),
 ("and id<='RvZZ'", "and id<='RwZZ'"),("page>=11 then","page>=12 then"),("a<1011","a<1012"),
 ('call NzButton(d,"Personal arts",1010)\\\\n','call NzButton(d,"Personal arts",1010)\\\\n') if False else ('call NzButton(d,"Personal arts",1010)\\n','call NzButton(d,LoadStr(udg_NzLedger,raw,111),1011)\\n    call NzButton(d,"Personal arts",1010)\\n'),
 ("four-action kit.","four-action kit and an advanced discipline."),("B opens twelve pages including Personal arts.","B opens twelve pages including a second personal discipline and Personal arts.")
])
change('company_mesh.cjs',[('for(let k=0;k<4;k++){\n let start=10000','for(let k=0;k<8;k++){\n let start=10000'),("'Spell Alternate'][k]","'Spell Alternate','Spell First','Spell Second','Spell Third','Spell Fourth'][k]"),('-.52,0]][k]','-.52,0]][k%4]')])
change('company_paint.py',[('for n in range(k+1):','if k>=4:p.arc((9,8,181,181),200,284,fill=color,width=5)\n   for n in range(k%4+1):')])
change('company_guide.py',[
 ("row[2]=[[kit['school'],page]]+row[2]","row[2]=[[kit['school'],page[:4]],[kit['discipline'],page[4:]]]+row[2]"),
 ("The opening school is the new signature set, and the Personal arts button opens the previous personal set. Each companion has eleven pages.","The opening school is the signature set. The named second discipline on the folio menu contains four more individual actions. Personal arts opens the previous personal set. Each companion has twelve pages."),
 ("Each companion has seven pages of signature techniques, personal arts and field duties, plus","Each companion has eight pages of signature techniques, personal arts and field duties, plus"),
 ("176 command icons with disabled variants","352 command icons with disabled variants"),
 (";names=' · '.join(escape(m[0]) for m in kit['moves'])",";names=escape(kit['school'])+' — '+' · '.join(escape(m[0]) for m in kit['moves'][:4])+'</p><p>'+escape(kit['discipline'])+' — '+' · '.join(escape(m[0]) for m in kit['moves'][4:])")
])

