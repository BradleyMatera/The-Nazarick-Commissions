from land import raw
def code():
 tables={4:{'hpea':'tU11','nvil':'NZ15','nvlw':'NZ16','nmrm':'NZ17','nmmu':'NZ14','nmrl':'tU11'},5:{'htow':'ImperialRegistry','hkee':'TriumphalGallery','hcas':'ArchiveCourt','halt':'EaglePillar','hbar':'KnightCasern','hlum':'GarrisonStores','hbla':'GarrisonStores','hwtw':'SignalColumn','hgtw':'SignalColumn','hctw':'SignalColumn','hhou':'CopperMarket','hpea':'wC01'}}
 out=[]
 for r,table in tables.items():
  lines=[f'function LCOutfit{r} takes nothing returns nothing','local group g=CreateGroup()','local unit u','local integer id',f'call GroupEnumUnitsInRange(g,NzRegionX({r}),NzRegionY({r}),2800.,null)','loop','set u=FirstOfGroup(g)','exitwhen u==null','call GroupRemoveUnit(g,u)','set id=GetUnitTypeId(u)','if BlzGetUnitSkin(u)==id and GetOwningPlayer(u)!=Player(5) then']
  for j,(old,new) in enumerate(table.items()):
   skin=raw(new) if len(new)!=4 else new
   lines += [('if' if j==0 else 'elseif')+f" id=='{old}' then",f"call BlzSetUnitSkin(u,'{skin}')"]
   if r==5 and len(new)!=4:lines+=['call SetUnitScale(u,1.12,1.12,1.12)']
  lines+=['endif','endif','endloop','call DestroyGroup(g)','call DestroyTimer(GetExpiredTimer())','set u=null','set g=null','endfunction']
  out.append('\n'.join(lines)+'\n')
 return ''.join(out)

