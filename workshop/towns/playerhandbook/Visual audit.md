# Spell and artwork audit

The playable download and the World Editor source archive contain the same scenario. The [field guide](https://bradleymatera.github.io/The-Nazarick-Commissions/guide/#read-spell-icons) shows the command-card picture beside each skill.

![Four commands with their earlier and updated button pictures](../../../docs/art/spell-buttons.webp)

## Changes players can see

- All 44 officers have a painted icon for each of their eight signature actions. The four buttons in a set show different actions. Ainz’s original grimoire spells, resident techniques, provincial skills and household actions also received painted art.
- A shared set of 46 effect models shows different shapes for protection, healing, movement, binding and strikes. For 98 officer techniques, the spell’s name also selects an elemental button and tint. Private dispatches, supplies and scouting retain recognizable tool symbols.
- The 56 sovereign and household seal models retain their ground marks and gain animated shapes. Time Stop has clock hands, Reality Slash cuts across the cast direction, and Gate rises vertically. The ground mark dims behind each shape.
- The first cast signal on officer, resident and provincial spells now has time to play. Twelve movement skills place their visual at the actual landing point. The shift affects where the art plays and leaves the original movement limit in effect.
- On 141 native character models, 416 combat animation slots now select a suitable action from their own rig. Custom gestures, movement and death sequences retain their original slots.
- Thirty-six residents and troops have new painted portraits. The command cards and the guide use the same portrait art. Small and disabled icons have filtered image levels for reduced sizes.
- Sixteen landmark object records now point at their imported models correctly. The quest and mission screens also gained repaired icon and effect paths.

## What was checked

In the installed map, Cocytus accepted an order to aid Carne and the village report showed a gain in supplies and trust. In a separate practice run Fireball and Hell Flame scored four hits for 15,100 damage. Grasp Heart originally destroyed the enduring target. After the fix, casting it on that target added one hit and 8,000 practice damage. Fireball hit the same target again for 5,800.

| Check | Result |
|---|---|
| Archive integrity | 4,830 member paths verified against the working files or the previously verified archive |
| Custom object records | 1,594 abilities and 612 unit records inspected. Exactly 360 ability-icon fields and 16 unit-model fields differed from the earlier download. Damage, targeting and cooldown fields matched. |
| Images | 3,601 map textures decoded. The map contains 869 imported enabled button images with disabled counterparts. |
| Geometry | 1,209 models, 8,447 meshes and 12,271 sequence entries checked for readable data, legal indices, UVs and clip intervals |
| Art references | Explicit model and icon paths in object data, model texture dependencies and literal script art paths resolved against the map or the installed game |
| Warcraft spell dispatch | 1,275 distinct officer spell handlers created effects. All 120 resident and 122 provincial cast checks passed. All 60 grimoire entries completed their spell handler. |
| Warcraft buttons | All 2,172 equipped card slots, 120 resident button paths and 139 additional menu or ability button paths matched the object data. |
| Field guide | 349 character and unit pages, 2,172 skill cards and 146 pages with an in-game portrait beside the character name. Verified internal links, illustration decoding, desktop and phone navigation. |

The combat test used a private instrumented copy to supply live casters and targets inside Warcraft. It checks dispatch and effect creation. Ainz’s check records that his handler returned. It does not measure damage for each spell or grade every camera angle. A separate manual session loaded the installed playable file. The geometry scan used a reader that skips the Reforged camera chunk on 187 models. Their meshes and animations were checked and their original camera chunks remain in the map.

The original painted texture sheets are in **Authoring-Art-and-Inputs.zip**. The full editor archive includes the final button textures, models, editable custom trigger text and compiled map script. The spell-to-art index and guide atlases are in **spell-library/** beside this report.
