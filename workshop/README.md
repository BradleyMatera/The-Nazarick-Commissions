# Authoring workshop

This directory preserves the map-specific development scripts, model descriptions, roster data, terrain design, and guide generators from the workshop. Folder names follow their original layout. Several tools document earlier passes on the same map. For the exact code that runs in the released game, start with [the scenario script](../map/war3map.j).

## Open the complete project

1. Download **The-Nazarick-Commissions.w3x** from the [release](https://github.com/BradleyMatera/The-Nazarick-Commissions/releases/latest).
2. Open that file with Warcraft III World Editor. Its terrain, imported assets, units, abilities, and triggers are already together. Work on a local copy when experimenting.
3. To inspect individual resources outside the editor, unzip **World-Editor-Sources.zip** in a working folder. Import paths match [map-contents.txt](../map-contents.txt). The spell objects are in `war3map.w3a`, the units in `war3map.w3u`, the ground in `war3map.w3e`, and the running script in `war3map.j`.

## Find the material for a particular change

- **characters/** covers the cast, fitted models, weapons, effects, animations, and Sanctum register.
- **towns/** covers terrain, districts, gate workers, reactions, and regional encounters. **towns/playerhandbook/** contains the guide-writing and verification scripts.
- **council/**, **expedition/**, **company/**, and **retinue/** cover jobs, parties, equipment, and field operations.
- The **Authoring-Art-and-Inputs.zip** release asset contains working art, the pre-expansion handbook, and inputs used to assemble the character wiki.
- The finished standalone guide is [docs/guide/index.html](../docs/guide/index.html). The Pages front page, styles, and pictures are in **docs/**.

Historical scripts use Windows drive letters, external libraries, and Warcraft installations from the original workstation. Review and adapt their paths before use. Some build and test scripts modify a local map or launch Warcraft. Opening the released map in World Editor needs none of these scripts.

The editor archive is the full released map unpacked. The workshop does not bundle a Warcraft installation, dependency environments, temporary captures, or superseded test-map copies.

