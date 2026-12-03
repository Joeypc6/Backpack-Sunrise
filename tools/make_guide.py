#!/usr/bin/env python3
"""Writes the Backpack W guide (assets/backpack/ae2guide, drawn by GuideME): a page for every item."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = os.path.join(ROOT, "assets", "backpack", "ae2guide")
COLORS = ["black", "red", "green", "brown", "blue", "purple", "cyan", "light_gray", "gray", "pink", "lime", "yellow",
          "light_blue", "magenta", "orange", "white"]


def ids(tier):
    suffix = {0: "", 1: "_medium", 2: "_big"}[tier]
    return [f"backpack:backpack{suffix}"] + [f"backpack:backpack_{c}{suffix}" for c in COLORS]


def page(name, title, icon, pos, items, body):
    fm = ["---", "navigation:", "  parent: index.md" if name != "index.md" else "", f"  title: \"{title}\"",
          f"  icon: {icon}", f"  position: {pos}"]
    fm = [l for l in fm if l]
    if items:
        fm.append("item_ids:")
        fm += [f"- {i}" for i in items]
    fm.append("---")
    with open(os.path.join(G, name), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(fm) + "\n\n" + body.strip() + "\n")
    return items


def main():
    os.makedirs(G, exist_ok=True)
    index = {}

    def add(name, *a):
        for i in page(name, *a):
            index[i] = name

    add("index.md", "Backpack", "backpack:backpack", 0, [], """
# Backpack

Backpacks carry a chest's worth of items (and more) wherever you go. Right-click one to open it.

- [Backpacks](backpacks.md): three sizes, sixteen colours, and renaming.
- [Workbench Backpack](workbench_backpack.md): crafts straight from what it holds.
- [Ender Backpack](ender_backpack.md): your ender chest, carried.
- [Worn Backpack](worn_backpack.md): the backpack slot, its key, the inventory tabs and auto-pickup.
- [Leather](leather.md): Bound Leather and Tanned Leather for the bigger backpacks.

A backpack keeps what it holds in the world's save, under its own ID, so it never loses its contents when you drop or
trade it. A backpack can't go inside another backpack.

<SubPages />
""")
    add("backpacks.md", "Backpacks", "backpack:backpack", 1, ids(0) + ids(1) + ids(2), """
# Backpacks

<Row>
  <ItemImage id="backpack" scale="2" />
  <ItemImage id="backpack_medium" scale="2" />
  <ItemImage id="backpack_big" scale="2" />
</Row>

Right-click a backpack to open it. **Sneak** and right-click to give it a name of your own (up to 32 characters):
the window and the item then show that name.

| Size | Slots |
|---|---|
| Backpack | 36 |
| Middle Backpack | 63 |
| Big Backpack | 90 |

Hold **Shift** over a backpack to see its tier and how many of its slots are used.

## Crafting

Eight Leather around an empty middle make a Backpack; eight <ItemLink id="tanned_leather" /> make a Big Backpack.
Eight Leather around a Backpack make a Middle Backpack (a new, empty one).

<RecipeFor id="backpack" />

<RecipeFor id="backpack_medium" />

<RecipeFor id="backpack_big" />

**Upgrading:** surround a Backpack or a Middle Backpack with eight <ItemLink id="tanned_leather" /> to make it one
size bigger. It keeps everything it holds.

**Colours:** a dye in the middle instead of nothing makes a coloured Backpack or Big Backpack. To recolour any
backpack (it keeps what it holds), craft it with one dye. Crafting a Backpack with Leather, or a Middle or Big
Backpack with Tanned Leather, takes its colour off again.

<RecipeFor id="backpack_red" />
""")
    add("workbench_backpack.md", "Workbench Backpack", "backpack:workbench_backpack", 2,
        ["backpack:workbench_backpack", "backpack:workbench_backpack_big"], """
# Workbench Backpack

<Row>
  <ItemImage id="workbench_backpack" scale="2" />
  <ItemImage id="workbench_backpack_big" scale="2" />
</Row>

A crafting table that carries its own ingredients: 9 slots, or 18 in the big one.

The 3x3 grid only holds a *pattern*: click a slot with an item to put a copy there (the item stays on your cursor),
click with an empty hand or middle-click to clear it. The result shows on the right, and taking it uses the
ingredients from the backpack's own slots, never from the grid. Shift-click the result to craft as many as fit.
Containers (a bucket from a milk bucket) go back into the backpack.

The **c** button (or the C key) clears the grid.

## Intelligent Workbench Backpack

Craft a Workbench Backpack with a Book and Quill to make it *intelligent*. It keeps nine recipes beside the grid:
press **s** (or the S key) with a result showing, then click one of the nine slots to save that grid there. Click a
saved recipe to put its pattern back in the grid.

<RecipeFor id="workbench_backpack" />

<RecipeFor id="workbench_backpack_big" />
""")
    add("ender_backpack.md", "Ender Backpack", "backpack:backpack_ender", 3, ["backpack:backpack_ender"], """
# Ender Backpack

<ItemImage id="backpack_ender" scale="2" />

Opens your own ender chest, wherever you are: the same 27 slots every ender chest shows you.

In GT: New Horizons this backpack is disabled: it has no recipe, and its tooltip says so. It can still be taken from
the creative menu.
""")
    add("worn_backpack.md", "Worn Backpack", "backpack:backpack_blue", 4, [], """
# Worn Backpack

You can wear one backpack on your back, where everyone can see it.

- **Sneak** and press the **Open Backpack** key to open the backpack slot. Put a backpack there to wear it.
- Press the key (without sneaking) to open the worn backpack, wherever it is.
- The inventory has tabs above it: the crafting table one is your inventory, the backpack one opens the worn
  backpack.

The key has no default binding: set it under Controls, in the **Backpacks** category.

## Auto-pickup

The backpack slot window has nine pickup slots under the backpack. Click one with an item to mark that item (the item
stays on your cursor). While you wear the backpack, items you pick up that match a mark go into the backpack first;
what doesn't fit goes to your inventory. Each backpack keeps its own marks.

## Dying

The worn backpack drops with your other items when you die, unless the world keeps inventories.
""")
    add("leather.md", "Leather", "backpack:tanned_leather", 5, ["backpack:bound_leather", "backpack:tanned_leather"], """
# Bound and Tanned Leather

<Row>
  <ItemImage id="bound_leather" scale="2" />
  <ItemImage id="tanned_leather" scale="2" />
</Row>

Bound Leather is leather stitched with string. Smelt it into Tanned Leather, which makes the
[Big Backpacks](backpacks.md) and upgrades smaller ones.

<RecipeFor id="bound_leather" />

<RecipeFor id="tanned_leather" />
""")
    with open(os.path.join(G, "guide.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"title": "Backpack", "start": "index.md"}, f)
    with open(os.path.join(G, "index.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"items": index}, f, indent=2)
        f.write("\n")
    print(len(index), "items with pages")


if __name__ == "__main__":
    main()
