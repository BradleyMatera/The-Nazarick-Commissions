"""Beginner practice route recorded in Warcraft III, with offline illustrations."""
from pathlib import Path
import base64

def photo(name, alt, caption):
    data=(Path(__file__).parent/'playtest_art'/(name+'.jpg')).read_bytes()
    url='data:image/jpeg;base64,'+base64.b64encode(data).decode('ascii')
    return f'<figure><img loading="lazy" src="{url}" alt="{alt}" width="880" height="489" style="max-width:100%;height:auto"><figcaption>{caption}</figcaption></figure>'

def update(s,lesson,after):
    from bs4 import BeautifulSoup
    first=lesson('first-fight','6. Cast Fireball and read your score',
        'Your first opponent is a target that stays on its feet. That gives you time to find your spell, aim, and see what happened.',
        [
         'In chat, type <code>-lab</code>. Ainz arrives on a paved island. The box in the middle is the <b>Summoning register</b>. Across the top are <b>All</b>, <b>Court</b>, <b>Cities</b>, and <b>Legions</b>. You can give every order in this lesson from that box.',
         'Click <b>Close</b> at the top right. You are still on the island. With Ainz selected, right-click the paving on the left side of the yard and wait for him to walk there. Leave some space between him and the middle so his regular attack does not add hits while you read.',
         'Type <code>-lab</code> again. Click <b>Trial controls</b> at the bottom. The heading shows hits and damage. Remember those two numbers. Click <b>Place an enduring target</b> once. The menu closes and a yellow label shows you where to aim. The target stays there after the label fades.',
         'With Ainz selected, type <code>-book 11</code>. This puts four fire spells in the bottom-right panel. Point at the first spell and read <b>Fireball</b>. With chat closed, press <kbd>Q</kbd> or click that spell. Then <b>left-click the ground at the target’s feet</b>. Give the blast a moment to land.',
         'Type <code>-lab</code> and click <b>Trial controls</b> again. Read the two numbers at the top. In our fresh game, one Fireball took the score from zero to <b>1 hit and 5,800 damage</b>. The target can still have a full green bar. Use the score to tell a hit from a miss.',
         'Click <b>Back to the register</b>, then <b>Close</b>. Try a Fireball on empty paving well away from the target. Then press <kbd>W</kbd> for <b>Hell Flame</b> and left-click the target itself. Let all the flames land. Check Trial controls again. Our miss added nothing. Hell Flame added three hits, bringing the total to <b>4 hits and 15,100 damage</b>.',
         'Want to practice death magic? Close the menu, select Ainz, and type <code>-book 1</code>. Click <b>Grasp Heart</b>, then click the target itself. In the yard this adds one practice hit worth 8,000 damage. The target stays on the paving so you can switch back to <code>-book 11</code> and hit it again. Out in the world, Grasp Heart can kill an enemy outright.'],
        'If your numbers are higher, Ainz or a friend may have landed a regular attack. Compare the change after each spell. If the number stays the same, check the selected name and aim closer. A dark spell button with a timer is getting ready to use again.')
    second=lesson('first-cocytus-spells','7. Give Cocytus a turn',
        'Make a practice copy so you can try his buttons on the same target. The officer you sent to Carne and this copy are two different units.',
        [
         'From Trial controls, choose <b>Back to the register</b>. Click <b>Court</b>, then <b>Cocytus</b>. On the right, check <b>Training floor</b>, <b>Allied</b>, and <b>Batch x1</b>. If the side reads Hostile or Civilian, click it until it reads Allied. Click <b>Summon x1</b> once, then <b>Close</b>.',
         'Click Cocytus <b>on the paving</b>. In the bottom center, look for <b>Level 10 Cocytus</b>. Now press <kbd>B</kbd> with chat closed. In <b>Cocytus | Character folio</b>, click the first row, <b>Warrior of the Frozen Lake</b>. A folio is his list of skill sets. The bottom-right buttons change when you choose one.',
         'Bring him within reach of the practice target. Press <kbd>Q</kbd> for <b>Challenge a Warrior</b> and left-click the target. Look back at the button for its six-second timer. Press <kbd>W</kbd> for <b>Glacial Advance</b> and click open paving toward the target. Watch where Cocytus lands. This one takes a spot on the floor.',
         'When he is beside the target, press <kbd>E</kbd> for <b>Four Blades, One Opening</b> and click the target. Watch for the fourteen-second timer. If he only walks, let him get close and check the button again.',
         'Type <code>-lab exit</code>. You return to the spot where Ainz entered. Look below the battlefield for <b>Ainz Ooal Gown</b>. To try Cocytus on the village road after recalling him from his job, type <code>-summon</code>, choose <b>Guardians and officers</b>, then <b>Cocytus</b>. Select his hero portrait on the left. This is the campaign officer. Open his folio again and use Glacial Advance on an open stretch of road.'],
        'Close lets you keep playing on the practice floor. Return and <code>-lab exit</code> take Ainz back to the world. Ready for the first story event? Read <a href="#episode-1">the Carne raid</a> before starting it.')
    after(s.find(id='first-watch'),first+second)
    pics=[
     ('first-watch','carne-before','Carne’s first gate report over the village.','Read the last white line above the minimap. Before the first shift our gate showed 4/8 stores and Relations 0. The 8 is how much the town can hold.'),
     ('first-watch','carne-after','The gate report after Cocytus spent a shift helping.','Compare that same line here. The town now has 5/8 stores and Relations 1. Above it, the sergeant and clerk greet the party. Their greeting confirms a visit. The numbers show what the work changed.'),
     ('first-fight','practice-target','Ainz facing the labeled practice target in the yard.','Look for the yellow words Practice target. Aim Fireball at the paving just below those words. Ainz is selected when his name and spell buttons appear at the bottom.'),
     ('first-fight','practice-score','The Crucible score after casting in the yard.','Read the heading above Place an enduring target. Hits counts separate blows. Damage adds up their strength. Open this same panel before and after a cast to see what that spell added.'),
     ('first-cocytus-spells','character-folio','Cocytus’s skill sets listed in a menu.','Look just under the gold title. Warrior of the Frozen Lake is the first button. As you move the mouse, the row under the pointer lights up. Choose the first button to get Challenge a Warrior, Glacial Advance, and Four Blades, One Opening.')]
    for chapter,name,alt,caption in pics:
        s.find(id=chapter).append(BeautifulSoup(photo(name,alt,caption),'html.parser').figure)
    after(s.find(id='character-cocytus').find('h1'),'<p><a href="#first-cocytus-spells">Play the step-by-step practice lesson with Cocytus</a> to try three skills and tell the practice copy from the guardian who works for you in Carne.</p>')

