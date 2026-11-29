from pathlib import Path
p=Path(__file__).with_name('house_gallery.py');s=p.read_text()
s=s.replace('            call SetUnitAnimationByIndex(u,k-54)','''            call SetUnitAnimationByIndex(u,k-54)
            set raw=GetUnitTypeId(u)
            if not HaveSavedInteger(udg_NzLedger,raw,0) then
                call ExecuteFunc("CourtLoad"+I2S(LoadInteger(udg_NzLedger,-21702,pos)))
            endif
            call BlzFrameSetText(VaultFrame(76),LoadStr(udg_NzLedger,-14600-entry,1)+"  |cffebd4a1"+GetObjectName(LoadInteger(udg_NzLedger,raw,k-71))+"|r")
            call NzFx(LoadStr(udg_NzLedger,-21705,pos)+I2S(k-71)+".mdx",GetUnitX(u)+78.,GetUnitY(u),.72)''')
s=s.replace('  stores.extend([f', """  stores.append('    call SaveStr(udg_NzLedger,-21705,'+str(n)+','+q('Cast\\\\'+raw+'V')+')')
  stores.extend([f""".replace("q('Cast\\'+raw","q('Cast\\\\'+raw"))
p.write_text(s)
p=p.with_name('house_guide.py');s=p.read_text().replace('to rehearse movements.','to rehearse movements. Each cast button shows the personal spell name and plays its visual effect alongside the specimen.');p.write_text(s)

