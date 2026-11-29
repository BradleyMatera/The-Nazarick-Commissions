from house_contact import *
from html import escape
from pathlib import Path
from base64 import b64encode
from house_archive import guide,digest
from io import BytesIO
import re
names={v['raw']:v['name'] for v in rows}
kitnotes={
'NZ22':'Tsuare wears a household apron and carries a woven work basket. Her gestures accompany her existing support skills.',
'N000':'A horned silhouette in a fitted ivory gown. The black wings follow the waist as the upper body turns.',
'N001':'An upright Arthas skeleton carries a Crypt Lord head, mandibles, an overlapping breastplate, dorsal spines, two pairs of arms and four blades.',
'E000':'A short ranger’s jacket, trousers, pointed ears and a curved whip. Aura shares her brother’s child skeleton.',
'E001':'A green skirt, pointed ears and a druid’s staff. The shoulders and wrists lift together for the earth invocation.',
'E002':'A red tailcoat, small spectacles and a segmented tail distinguish his human guise.',
'E003':'A crimson fitted dress, crown and long lance give Shalltear a forward-reaching thrust.',
'H000':'A silver beard and charcoal tailcoat sit over the native villager’s shoulders. Sebas fights with bare hands.',
'H001':'An officer’s peaked cap and a sculpted mask accompany his salute.',
'EM00':'Spectacles and oversized armored gauntlets frame Yuri’s boxing guard.',
'EM01':'A spiked mace accompanies the combat maid’s healing gestures.',
'EM02':'A high ponytail and a ring-headed casting rod follow the lightning release.',
'EM03':'A cheek-mounted eyepiece and a long rifle distinguish her braced firing stance.',
'EM04':'Coiled blonde ringlets and a small vial accompany her offering gesture.',
'EM05':'A sculpted mask, insect ornament and hand-mounted shell distinguish her talisman gestures.',
'NZ01':'A small winged figure with a halo and a rounded torso, carried by a native flight rig.',
'NZ02':'The floor guardian has a broad stone torso and heavy arms. The gallery pulls back to show his feet.',
'NZ03':'A white-and-red shrine outfit and ritual streamers follow the warding sweep.',
'NZ04':'Dark veil and wide shears follow the divining reach.',
'NZ05':'A projecting muzzle and pendant ears distinguish the head maid, who carries a staff.',
'NZ06':'A small steward’s baton and bow tie accompany the penguin’s bow.',
'NZ07':'Facial tendrils and a narrow instrument accompany the probing reach.',
'NZ08':'A crown and chitin sweep across a small multi-legged body.',
'NZ09':'Bright fissures distinguish the lava guardian at a distance.',
'NZ27':'Rows of chitinous spines sit along the broad body of the brood guardian.',
'NZ25':'A ruby-toned armored silhouette with shoulder spines accompanies a two-part strike.'}
def jpeg(im):
 out=BytesIO();im.convert('RGB').save(out,'JPEG',quality=89,optimize=True);return out.getvalue()
def source(data):return 'data:image/jpeg;base64,'+b64encode(data).decode()
def figure(data,caption,w=880):
 return f'<figure><img loading="lazy" style="max-width:100%;height:auto" width="{w}" src="{source(data)}" alt="{escape(caption)}"><figcaption>{escape(caption)}</figcaption></figure>'
def art(pic,box=(277,79,594,331)):return Image.open(pic).convert('RGB').crop(box)
font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',17);small=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',14)
def tag(draw,xy,txt,font=font):draw.text(xy,txt,font=font,fill='#f4e4c8')
def create():
 raws=['N000']+list(PAT);folio=json.loads((H/'folio.json').read_text(encoding='utf8'));motions=json.loads((H/'gestures.json').read_text());old=guide.read_text(encoding='utf8');(H/'guide.original.sha256').write_text(digest(guide))
 roster=Image.new('RGB',(5*250,6*215),'#192129');dr=ImageDraw.Draw(roster);cards=[]
 for j,raw in enumerate(raws):
  k={'E000':0,'E001':1,'H000':2,'NZ22':0}.get(raw,j);folder=C/('HouseholdFinish' if raw in ('E000','E001','H000') else 'HouseholdService' if raw=='NZ22' else 'HouseholdDress');files=[folder/(str(2*k)+'_stand.png'),folder/(str(2*k+1)+'_stand.png'),folder/(str(2*k+1)+'_cast.png'),folder/(str(2*k)+'_cast.png')]
  shots=[art(x) for x in files];thumb=ImageOps.fit(shots[0],(247,183));x=j%5*250;y=j//6*215;roster.paste(thumb,(x,y));tag(dr,(x+6,y+185),names[raw],small)
  board=Image.new('RGB',(4*240,212),'#192129');d=ImageDraw.Draw(board)
  for q,im in enumerate(shots):
   board.paste(ImageOps.fit(im,(238,180)),(q*240,0));tag(d,(q*240+7,181),['Idle','Walk','Attack','Personal skill'][q],small)
  if raw=='N001':board.save(H/'Model comparison.jpg',quality=93)
  if raw=='N000':m=json.loads((A/'native-pass.json').read_text())['Albedo'];base,tri,bones,rig=m['nativeDetailTriangles'],m['total'],m['bones'],'Sorceress'
  else:
   m=json.loads((H/(raw+'.json')).read_text());base,tri,bones=m['base'],m['triangles'],m['joints'];rig={'woman':'Villager Woman','kid':'Village child','archmage':'Blood Mage','golem':'Rock Golem','villager':'Villager','angel':'Phoenix','guard':'Bandit'}.get(m['rig'],m['rig'].title())
  casts=motions[raw]['casts'];sp=folio[raw]
  cards.append('<details><summary>'+escape(names[raw])+'</summary><p>'+escape(kitnotes[raw])+'</p>'+figure(jpeg(board),names[raw]+' in Warcraft III.',900)+f'<p>Rig: {escape(rig)}. Native living mesh: {base:,} triangles. Fitted living mesh: {tri:,} triangles at maximum detail. Native bones: {bones}.</p><p><b>Cast I</b> rehearses {escape(casts[0])} for {escape(sp[0])}. <b>Cast II</b> rehearses {escape(casts[1])} for {escape(sp[1])}.</p><p><b>First spell page</b> · '+', '.join(map(escape,sp[:4]))+'<br><b>Second spell page</b> · '+', '.join(map(escape,sp[4:]))+'</p></details>')
 troop=C/'HouseholdService/92_stand.png';roster.paste(ImageOps.fit(art(troop),(247,183)),(250,5*215));tag(dr,(256,5*215+185),'Nazarick Maid',small)
 roster.save(H/'Household lineup.jpg',quality=94)
 summary='<h3 id="model-gallery">Household model gallery</h3><p>In Reforged HD, the court officers and their summons wear their fitted models when play begins. Enter the <strong>Sanctum</strong>, open the Reliquary, select an officer and click <strong>Model gallery</strong>. You can also enter from <strong>Trial controls → Campaign wardrobe</strong>.</p><p><strong>Previous</strong> and <strong>Next</strong> cycle through 26 officers. <strong>Rotate</strong> turns the model 45 degrees. Use <strong>Idle</strong>, <strong>Walk</strong>, <strong>Attack</strong>, <strong>Cast I</strong> and <strong>Cast II</strong> to rehearse movements. Each cast button shows the personal spell name and plays its visual effect alongside the specimen. <strong>Earlier art</strong> switches the specimen’s appearance. <strong>Fit officer</strong> applies the displayed skin to a summoned campaign officer. <strong>Back</strong> dismisses the specimen and returns to the register.</p>'+figure(jpeg(Image.open(C/'HouseholdTwins/90_stand.png')),'Cocytus in the Sanctum model gallery.')+figure(jpeg(roster),'The 26 named officers and the Nazarick Maid, photographed in game.',1150)+'<p><strong>Escort teamwork.</strong> When a scout marks an enemy, nearby escorts can focus that target and use a finishing skill. The scout gives allies a brief opening before spending their own mark. Your explicit target order takes priority.</p><p>Open a character below for a movement strip, spell pages and mesh measurements. The unnamed Nazarick Maid also has her own uniform and paired blades. Each fit carries four levels of detail. The gestures are original animations for this map. Tsuare’s place in the household follows the second season. <a href="https://www.youtube.com/watch?v=M2mNqEBRCMY">Crunchyroll’s New Maid scene</a>. Supporting figures with little or no early-season screen time have original visual interpretations.</p>'+''.join(cards)
 start=old.index('<h3>Character workshop</h3>');end=old.index('<details><summary>Installed Warcraft III geometry reference',start);new=(old[:start]+summary+old[end:]).replace('Cocytus | armor study','Cocytus | upright sentinel').replace('<a href="#sanctum">Sovereign Sanctum</a>','<a href="#sanctum">Sovereign Sanctum</a><a href="#model-gallery">Model gallery</a>')
 assert len(cards)==26 and 'low stance' not in new;(H/'field-guide.html').write_text(new,encoding='utf8')
if __name__=='__main__':create()

