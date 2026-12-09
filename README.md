# The Last Delivery of the Year

An unofficial level 14, two-session Christmas adventure for *Obojima: Tales from the Tall Grass*, packaged as a Foundry VTT module for the dnd5e system.

> **Players: spoilers ahead.** Everything in this repository is for the DM.

- **Foundry:** v14 · **dnd5e:** 6.0+
- **Install:** in Foundry's setup screen, go to **Add-on Modules → Install Module** and paste this manifest URL:

  ```
  https://raw.githubusercontent.com/MrGrumpyGillz/obojima_the_last_delivery/main/module.json
  ```

## What's in the module

| Compendium | Contents |
| --- | --- |
| Creatures & NPCs | 15 actors: Inkfrost Howler, Hollow Strider, Sable Marr, Canopy Heart, the Fish Head Witches (including Little Scale, Corrupted), the Black Eel of Polewater, Hollowed Spirit, Hoarfrost Drake, the Hollowed Snow-Mother, the Long Dark, Escalante, Pim Okuda |
| The Seven Gifts | Consumables with an Open activity for each boon and a Deliver activity for the finale |
| Journals | The full DM Guide and the Player Handouts, including Pim's sketch map |
| Roll Tables | Gale Fields Complications, White Stair Hazards, Uluwa Oddities |

## Repository layout

| Path | What it is |
| --- | --- |
| `module.json` | The manifest Foundry reads to install and update |
| `dist/obojima-last-delivery.zip` | The module download |
| `readable/` | Every stat block, gift, journal and table as Markdown, plus raw Foundry JSON |
| `source/` | The Python generator that builds the compendium packs |

## Updating

Bump the version, rebuild, replace `module.json` and `dist/obojima-last-delivery.zip`, and push. Foundry's **Update** button picks up the new version.

## Credits

Unofficial fan content. Obojima and its setting names belong to their creators; no text from the book is included. The Hoarfrost Drake is adapted from the System Reference Document 5.2 by Wizards of the Coast LLC, licensed under CC-BY-4.0. Icons are Foundry VTT core icons.
