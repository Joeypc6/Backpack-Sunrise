# Backpack parity audit

**Parity: 27%** (25 of 92 rows Same). Audited 2026-12-05 against the Java mod, GT: New Horizons' Backpack 2.6.18 ([source](https://github.com/GTNewHorizons/Minecraft-Backpack-Mod), commit `0430295ad9a8dbe92187f910316e62e1ba273f88`). Audited port: release `v2.6.18-alpha.1` for Sunrise Dev `814d486`.

Same 25 · Differs 8 · Missing 27 · Untested 32 · Engine-blocked 0.

Item colour variants are grouped into one row per family. The guide pages are an addition of the port and are not counted. The original has no commands and no world generation. No gap is currently blocked by a known Sunrise issue.

Evidence: **In game on 814d486** is the 2026-12-03 run of `tests/ingame.sh` (39 of 41 checks), its reload check and the listing screenshots. **In game on 54595dff31** is the 2026-11-29 runs of the same code on an earlier build. **Code** means read in the source of both mods, without an in-game test.

## Items (grouped by family)

| Feature | Status | Note | Evidence |
|---|---|---|---|
| Backpack, undyed (36 slots in GT: New Horizons) | Same |  | In game on 814d486 |
| Backpacks in 16 colours | Same |  | In game on 814d486 |
| Middle Backpacks (63 slots), all colours | Same |  | In game on 814d486 |
| Big Backpacks (90 slots), all colours | Same |  | In game on 814d486 |
| Ender Backpack | Differs | opens the plain ender chest window (no backpack window or tabs), and that window lets you put backpacks into the ender chest | In game on 814d486; Code |
| Workbench Backpack (9 slots) | Same |  | In game on 814d486 |
| Big Workbench Backpack (18 slots) | Same |  | In game on 814d486 |
| Bound Leather | Untested |  | No in-game evidence |
| Tanned Leather | Untested |  | No in-game evidence |
| Creative tab, and the leathers in the materials tab | Untested |  | No in-game evidence |
| Item names and window text in 9 languages | Untested | only English has been seen in game | No in-game evidence |

## Screens

| Feature | Status | Note | Evidence |
|---|---|---|---|
| Backpack window layout, including 15 columns for 90 slots | Same |  | In game on 814d486 |
| Workbench Backpack window | Same |  | In game on 814d486 |
| Intelligent workbench window (9 recipe slots) | Same |  | In game on 814d486 |
| Clear (c) button | Same |  | In game on 54595dff31 |
| Save (s) button and saving a recipe with it | Untested |  | No in-game evidence |
| c and s keyboard shortcuts | Differs | both fail in the released alpha: s does not save a recipe and c does not clear the grid | In game on 814d486 |
| Button tooltips | Untested |  | No in-game evidence |
| Backpack slot window (worn slot and 9 pickup marks) | Same |  | In game on 814d486 |
| Rename window | Differs | the OK button is not greyed out while the name is empty (pressing it does nothing) | In game on 814d486; Code |
| Inventory tabs shown | Same |  | In game on 814d486 |
| Switching windows by clicking the tabs | Untested |  | No in-game evidence |
| Mouse stays in place when switching tabs | Missing |  | Code |

## Behaviour

| Feature | Status | Note | Evidence |
|---|---|---|---|
| Right-click opens a backpack | Same |  | In game on 814d486 |
| Contents kept after closing and reopening | Same |  | In game on 814d486 |
| Contents kept after restarting the world | Same |  | In game on 814d486 |
| No backpack can be put into a backpack | Same |  | In game on 814d486 |
| Other mods' bags refused | Differs | refused by item name (anything called backpack, canvas bag, golden bag or mover) instead of the original's fixed list | Code |
| Custom backpack names | Same |  | In game on 814d486 |
| Open sound | Same |  | In game on 54595dff31 |
| Slot count tooltip, and tier and used slots with Shift | Untested |  | No in-game evidence |
| Workbench and intelligent tooltips | Untested |  | No in-game evidence |
| Ender Backpack tooltip | Untested |  | No in-game evidence |
| Only one player can open a backpack at a time | Untested |  | No in-game evidence |
| Window closes when the backpack leaves the inventory | Untested |  | No in-game evidence |
| Workbench pattern grid (clicking copies and clears) | Same |  | In game on 814d486 |
| Workbench crafts from the items it holds | Same |  | In game on 814d486 |
| Shift-click crafts as many as possible | Same |  | In game on 814d486 |
| Ore dictionary substitutes (workbench crafting and pickup) | Missing | only the exact item counts | Code |
| Container items returned after crafting (empty buckets) | Untested |  | No in-game evidence |
| Crafting statistics and advancements from the workbench backpack | Missing |  | Code |
| Pattern and saved recipes kept after reopening | Untested |  | No in-game evidence |
| Loading a saved recipe back into the grid | Untested |  | No in-game evidence |
| Open Backpack key, and sneak + key for the backpack slot | Same |  | In game on 814d486 |
| Backpack slot accepts only backpacks | Untested |  | No in-game evidence |
| Pickup marks kept per backpack | Same |  | In game on 814d486 |
| Auto-pickup of marked items into the worn backpack | Differs | it ignores the pickup delay, so a marked item you throw out goes straight back in; it also ignores an item reserved for another player (found by reading the code) | In game on 814d486; Code |
| Auto-pickup never puts a backpack into a backpack | Differs | if a backpack is marked for pickup, it can end up inside the worn backpack (found by reading the code) | Code |
| Auto-pickup into the ender chest with a worn Ender Backpack | Untested |  | No in-game evidence |
| Big backpack model on the player's back | Same |  | In game on 814d486 |
| Small, middle and ender models and their colours | Untested |  | No in-game evidence |
| Worn model follows sneaking | Untested |  | No in-game evidence |
| Worn backpacks visible to other players | Untested | no multiplayer test | No in-game evidence |
| Worn backpack drops on death | Same |  | In game on 814d486 |
| Worn backpack kept with keepInventory | Untested |  | No in-game evidence |

## Recipes

| Feature | Status | Note | Evidence |
|---|---|---|---|
| Backpack from leather | Untested |  | No in-game evidence |
| Coloured backpacks from leather and dye | Untested |  | No in-game evidence |
| Big Backpack from Tanned Leather | Untested |  | No in-game evidence |
| Coloured Big Backpacks | Untested |  | No in-game evidence |
| Middle Backpack from leather around a Backpack | Untested |  | No in-game evidence |
| Dyeing an undyed Middle Backpack | Differs | uses the recolour recipe, which keeps the contents; the original's shaped recipe gives a new, empty one | Code |
| Upgrade a size with Tanned Leather, keeping contents | Untested |  | No in-game evidence |
| Upgrading a Workbench Backpack | Differs | not possible; in the original it produces a broken item | Code |
| Recolour a backpack with dye or leather, keeping contents | Untested |  | No in-game evidence |
| Ender Backpack recipe | Missing | the original (also with GT: New Horizons' mod config) can craft it; the port has no recipe | Code |
| Workbench Backpack and Big Workbench Backpack recipes | Untested |  | No in-game evidence |
| Intelligent upgrade with a Book and Quill | Untested |  | No in-game evidence |
| Bound Leather from string and leather | Untested |  | No in-game evidence |
| Tanned Leather by smelting | Untested |  | No in-game evidence |

## Configuration

| Feature | Status | Note | Evidence |
|---|---|---|---|
| Config option enderRecipe | Missing | ender chest or eye of ender | Code |
| Config option backpackSlotsS | Missing | fixed at 36; the mod's own default is 27 | Code |
| Config option backpackSlotsM | Missing | fixed at 63; the mod's own default is 36 | Code |
| Config option backpackSlotsL | Missing | fixed at 90; the mod's own default is 54 | Code |
| Config option maxBackpackAmount | Missing | no limit | Code |
| Config option renderBackpackModel | Missing | the model is always drawn | Code |
| Config option openOnlyWornBackpacks | Missing | always off | Code |
| Config option airshipModCompatibility | Missing | always off | Code |
| Config option disableBackpacks | Missing | always off | Code |
| Config option disableBigBackpacks | Missing | always off | Code |
| Config option disableEnderBackpack | Missing | no option | Code |
| Config option disableWorkbenchBackpack | Missing | always off | Code |
| Config option bigByUpgradeOnly | Missing | always off | Code |
| Config option disallowItems | Missing | no option | Code |
| Config option forbiddenDimensions | Missing | backpacks work everywhere | Code |
| Config option playSound | Missing | always on | Code |
| Config option allowSoulbound | Missing | no option | Code |
| Configuration screen | Missing |  | Code |

## Commands, world generation and integrations

| Feature | Status | Note | Evidence |
|---|---|---|---|
| NEI recipe transfer into the workbench grid (no JEI transfer either) | Missing |  | Code |
| EnderIO Soulbound on backpacks | Missing |  | Code |
| Sharing the tab row with Tinkers' Construct | Missing |  | Code |
| Open from the inventory with the NoHotbarNeeded mod | Missing |  | Code |
| Version update check | Missing |  | Code |
