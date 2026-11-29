from province_game import *
from house_patterns import maid_troop
G=C/'atelier/grips';G.mkdir(exist_ok=True);models=G/'models';models.mkdir(exist_ok=True)
def specs():
 household={'N000':('sorceress','ginnungagap'), 'N001':('arthas','fourblade'),'E000':('kid','whip'),'E001':('kid','druidstaff'),'E003':('sylvanas','bloodlance'),'EM01':('sorceress','clericmace'),'EM02':('jaina','stormrod'),'EM03':('archer','rifle'),'EM04':('sorceress','vial'),'NZ04':('acolyte','shears'),'NZ05':('sorceress','staff'),'NZ06':('penguin','baton'),'NZ07':('acolyte','instrument'),'NZ22':('woman','basket'),'E005':('woman','twin'),'U000':('lich','sevenstaff')}
 exclude={'bells','tail','fang','tongue','heavyarm','trail','jewel','crown','fists','mask','sack','antler','tendril','claw'}
 elemental={'E006','nzDA','nzD7'}
 total=dict(household)
 total.update({'EM00':('jaina','gauntlet'),'EM05':('jaina','insectshield'),'NZ03':('jaina','paperseal')})
 for raw,(rig,_,gear,*_) in profiles.items():
  if gear not in exclude and raw not in elemental:total[raw]=(rig,gear)
 return total
roster=specs()
def weapons(raw,gear):
 if gear=='gauntlet':return [('R',gear),('L',gear)]
 if gear=='insectshield':return [('L',gear)]
 if raw=='NZMM':return [('R','momon'),('L','momon')]
 if raw=='nzD1':return [('R','greatsword'),('L','towershield')]
 if raw=='N001':return [('R','scimitar'),('L','longkatana')]
 if gear=='twin':return [('R','stiletto' if raw=='nzB2' else 'shortsword'),('L','stiletto' if raw=='nzB2' else 'shortsword')]
 if gear in ('shield','buckler'):return [('R','sword'),('L',gear)]
 if gear=='seal':return [('L','scroll'),('R','seal')]
 if raw=='tU17':gear='kilineiram'
 if raw=='nzB8':gear='trident'
 if raw=='sE29':gear='flameblade'
 if raw=='sE30':gear='scepter'
 return [('L' if gear in ('bow','book','scroll','herbs','grain','flowers') else 'R',gear)]
def base_path(raw):
 if raw=='N000':return 'Forge\\N000.mdx'
 if raw=='U000':return 'Court\\U000.mdx'
 return 'House\\'+raw+'.mdx'

