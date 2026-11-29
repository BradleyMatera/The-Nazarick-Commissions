from wiki import *
def screen_key():
    im=photo(town/'boroughlife/live.png','Warcraft III · Ainz selected at home in Nazarick.','The game screen with Ainz selected, the small map at lower left, and his skills at lower right.')
    ib=re.search(r'(<img[^>]+>)',im)[0]
    marks=[(9,92,1),(48,86,2),(79,86,3),(19,64,4)]
    marked='<div class="game-key">'+ib+''.join(f'<i aria-hidden="true" style="left:{x}%;top:{y}%">{k}</i>' for x,y,k in marks)+'</div>'
    return head('Read the game screen')+im.replace(ib,marked)+tab(['Mark','What to look for'],[('1 · Small map','A colored flash shows where a report came from. Click the small map to look there.'),('2 · Selected unit','Look for a name and portrait. If you want to cast as Ainz, this panel should show Ainz Ooal Gown.'),('3 · Command card','These are the buttons for the unit you picked. Put your pointer over a spell to read what it does.'),('4 · Messages','Look above the small map for replies from the world. After you give an order, this is where you learn whether it worked.')])
def extra_people():
    entries=[
    ('Gazef Stronoff','Gazef is the king’s warrior captain. He rides to Carne to help people who have little power of their own. Remember that choice when you see him at Katze. The same sense of duty keeps him in a very different fight.','arc-1','See Gazef at Carne'),
    ('Jircniv Rune Farlord El Nix','The ruler of the Baharuth Empire thinks about who might threaten his people and who might give him an advantage. An army makes sense to him. A tomb full of beings far stronger than his knights is harder to judge.','arc-11','Visit the imperial audience'),
    ('Renner, Climb, and Brain','Renner is a princess of Re-Estize. Climb grew up with very little and owes much of his life to her. Brain is a swordsman shaken by his meeting with Shalltear. In the royal capital, their different reasons for fighting bring their paths together.','region-7','Read about the capital'),
    ('Blue Rose','Blue Rose is a team of skilled adventurers based in the kingdom. Lakyus leads it. Gagaran fights at the front, Evileye uses magic, and the twins Tina and Tia have their own ways to strike. A team name in a city report can stand for several people.','residents','Look up their city skills'),
    ('The Swords of Darkness','Peter, Ninya, Dyne, and Lukrut travel together as adventurers. They take a job alongside Momon. The trip shows what everyday work means to people who cannot simply cast one spell and win.','episode-2','Try the caravan job'),
    ('Lizie Bareare','Lizie is Nfirea’s grandmother. Both know how to make potions. Their work ties a shop in E-Rantel to the families of Carne. In the mod, look for Lizie when you want to see a resident use a healing skill.','residents','Find the E-Rantel residents'),
    ('Clementine and Khajiit','Clementine is a fast and dangerous fighter. Khajiit works with undead. Both are involved in the danger at E-Rantel’s cemetery. They present different problems even when you meet them in the same scene.','arc-3','See the cemetery scene'),
    ('Nigun and the Sunlight Scripture','Nigun leads a Scripture group from the Slane Theocracy. His troops use magic and summoned angels. At Carne, a local rescue brings Ainz into contact with a force that answers to another country.','arc-1','Read the Carne story'),
    ('Foresight','Foresight is a Worker team. Hekkeran leads it. Imina, Roberdyck, and Arche bring their own skills and reasons for taking a dangerous job. From inside Nazarick, the same journey looks like strangers breaking into a home.','arc-10','See the Workers’ visit'),
    ('Jaldabaoth','Jaldabaoth is the name people hear during the attack on the royal capital. The name hides Demiurge’s part in the crisis. The people being rescued see the attack differently from someone standing beside Ainz.','arc-8','See the capital attack')
    ]
    return head('People you meet outside the officer list')+p('A person can appear in a story or live in a city without having an officer number. These entries connect the people in the show to places you can actually visit. '+chars+'.')+''.join(detail(E(t),p(b)+p(link(k,a))) for t,b,k,a in entries)
def lore_words():
    return head('Words that make the story easier to follow')+tab(['When you hear…','Think of…'],[
    ('Yggdrasil','The online game where Momonga and his friends built their home together. The New World is the place where he now finds that home.'),
    ('Player and NPC','A player was a person playing the game. An NPC was a character the game controlled. The people created for Nazarick now have thoughts, memories, and loyalties of their own.'),
    ('Floor guardian','A powerful defender given charge of part of the tomb. In the game guide, “officer” is a wider word. It includes people from outside Nazarick whom the mod lets you send on jobs.'),
    ('Undead','A being such as a skeleton or a vampire. Ainz is undead. Some of his magic can restore an undead ally’s health. Read the target rule before trying a healing spell on a living friend.'),
    ('Adventurer and Worker','Adventurers can take jobs through a guild. Workers take paid jobs outside its usual rules. This helps explain why one group guards a caravan and another accepts an offer to enter a mysterious tomb.'),
    ('Kingdom, empire, and theocracy','Re-Estize answers to a king and powerful nobles. Baharuth answers to an emperor. In Slane, religious leaders hold political power. The next gate you cross may answer to different people.'),
    ('The parchment and the starting world','A printed map can show borders from a later time. This mod begins before Ainz has won those lands. A red patch on the parchment does not mean its people already obey you.')])
def related():
    ids=[('town-4','Carne’s gate','officer-32','Enri'),('region-2','E-Rantel','officer-11','Narberal'),('residents','City residents','magic','Ainz’s magic'),('officer-6','Shalltear','officer-1','Albedo'),('town-47','Lake villages','officer-29','Zaryusu'),('officer-4','Cocytus','officer-30','Crusch'),('officer-7','Sebas','officer-35','Tsuare'),('region-7','Royal capital','officer-5','Demiurge'),('officer-10','Lupusregina','town-46','Forest of Tob'),('sanctum','Practice island','tomb','Nazarick’s floors'),('officer-36','Fluder','town-2','Arwintar'),('town-48','Katze Plains','ainz-books','Ainz’s spell pages')]
    return ids

