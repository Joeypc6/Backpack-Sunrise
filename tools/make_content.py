#!/usr/bin/env python3
"""Generates the Backpack port's data and assets from the GTNH Java source.

Items (ItemsBackpack): the 1.7.10 mod packs 52 backpacks into one item by damage (tier * 100 + colour, 31999 the
ender one) and 2 workbench backpacks into another (17, 217). 26.3 has no damage subtypes, so each is its own item:

    backpack[_<colour>][_medium|_big], backpack_ender, workbench_backpack[_big], bound_leather, tanned_leather

Usage: python tools/make_content.py <clone of github.com/GTNewHorizons/Minecraft-Backpack-Mod>
"""
import json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "..", "deps", "backpack-src"), "src", "main", "resources", "assets", "backpack")
NS = "backpack"

# ItemsBackpack.BACKPACK_COLORS (index 0 is the plain leather one) and the 26.3 ids/dyes they become.
COLORS = ["", "black", "red", "green", "brown", "blue", "purple", "cyan", "lightGray", "gray", "pink", "lime",
          "yellow", "lightBlue", "magenta", "orange", "white"]
TIERS = ["", "medium", "big"]


def snake(c):
    return re.sub(r"([A-Z])", lambda m: "_" + m.group(1).lower(), c)


def backpack_id(tier, color):
    s = "backpack"
    if color:
        s += "_" + snake(COLORS[color])
    if tier:
        s += "_" + TIERS[tier]
    return s


def old_key(tier, color):
    """ItemBackpackBase.getUnlocalizedName."""
    name = "item.backpack"
    name += ("" if tier == 0 else ".") + TIERS[tier]
    if color:
        name += ("." if tier == 0 else "_") + COLORS[color]
    return name + ".name"


def texture(tier, color):
    """ItemBackpack.registerIcons."""
    n = "backpack" + ("" if color == 0 else "_" + COLORS[color]) + ("" if tier == 0 else "_" + TIERS[tier])
    return n + ".png"


ITEMS = []  # (id, old lang key, source texture)
for tier in range(3):
    for color in range(17):
        ITEMS.append((backpack_id(tier, color), old_key(tier, color), texture(tier, color)))
ITEMS.append(("backpack_ender", "item.backpack.ender.name", "backpack_ender.png"))
ITEMS.append(("workbench_backpack", "item.workbenchbackpack.name", "backpack_workbench.png"))
ITEMS.append(("workbench_backpack_big", "item.workbenchbackpack.big.name", "backpack_workbench_big.png"))
ITEMS.append(("bound_leather", "item.boundLeather.name", "leatherBound.png"))
ITEMS.append(("tanned_leather", "item.tannedLeather.name", "leatherTanned.png"))

LANGS = {"en_US": "en_us", "de_DE": "de_de", "cs_CZ": "cs_cz", "fr_CA": "fr_ca", "fr_FR": "fr_fr",
         "pl_PL": "pl_pl", "ru_RU": "ru_ru", "uk_UA": "uk_ua", "zh_CN": "zh_cn"}

# Keys the Java code reads as-is (Localizations), kept under their own names.
KEPT = re.compile(r"^(text\.backpack\.|tooltip\.|button\.backpack\.|key\.|itemGroup\.)")

# Port-only keys (English; other languages fall back to it).
EXTRA_EN = {
    "itemGroup.backpack.backpacks": "Backpacks",
    "key.backpack.personal_backpack": "Open Backpack",
    "text.backpack.ender_chest": "Ender Backpack",
}


def w(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


def read_lang(path):
    out = {}
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            out[k.strip()] = v
    return out


def main():
    a = os.path.join(ROOT, "assets", NS)
    d = os.path.join(ROOT, "data", NS)
    # Clean generated folders.
    for p in [os.path.join(a, "items"), os.path.join(a, "models", "item"), os.path.join(a, "textures", "item"),
              os.path.join(d, "recipe"), os.path.join(d, "sunrise", "item"), os.path.join(a, "lang")]:
        shutil.rmtree(p, ignore_errors=True)

    for iid, _, tex in ITEMS:
        stack = 64 if iid.endswith("leather") else 1
        w(os.path.join(d, "sunrise", "item", iid + ".json"), {"template": "minecraft:paper", "max_stack_size": stack})
        w(os.path.join(a, "items", iid + ".json"), {"model": {"type": "minecraft:model", "model": f"{NS}:item/{iid}"}})
        w(os.path.join(a, "models", "item", iid + ".json"),
          {"parent": "minecraft:item/generated", "textures": {"layer0": f"{NS}:item/{iid}"}})
        os.makedirs(os.path.join(a, "textures", "item"), exist_ok=True)
        shutil.copyfile(os.path.join(SRC, "textures", "items", tex), os.path.join(a, "textures", "item", iid + ".png"))

    # The GUI sheet and the worn model's texture (drawn as cubes from the block atlas).
    os.makedirs(os.path.join(a, "textures", "gui"), exist_ok=True)
    shutil.copyfile(os.path.join(SRC, "textures", "gui", "guiCombined.png"), os.path.join(a, "textures", "gui", "gui_combined.png"))
    os.makedirs(os.path.join(a, "textures", "block"), exist_ok=True)
    shutil.copyfile(os.path.join(SRC, "textures", "model", "backpack.png"), os.path.join(a, "textures", "block", "worn_backpack.png"))

    # The open sound (sounds.json "OpenBackpack", category player).
    os.makedirs(os.path.join(a, "sounds"), exist_ok=True)
    shutil.copyfile(os.path.join(SRC, "sounds", "openbag.ogg"), os.path.join(a, "sounds", "openbag.ogg"))
    w(os.path.join(a, "sounds.json"), {"open_backpack": {"category": "player", "subtitle": "subtitles.backpack.open_backpack",
                                                         "sounds": [f"{NS}:openbag"]}})

    # Lang: the item names under their new ids, the rest under the Java keys.
    en = read_lang(os.path.join(SRC, "lang", "en_US.lang"))
    for jl, ml in LANGS.items():
        src = read_lang(os.path.join(SRC, "lang", jl + ".lang"))
        out = {}
        for iid, key, _ in ITEMS:
            if key in src:
                out[f"item.{NS}.{iid}"] = src[key]
        for k, v in src.items():
            if KEPT.match(k):
                out[k] = v
        if jl == "en_US":
            out.update(EXTRA_EN)
            out["subtitles.backpack.open_backpack"] = "Backpack opens"
        else:
            if "itemGroup.tab.backpacks" in src:
                out["itemGroup.backpack.backpacks"] = src["itemGroup.tab.backpacks"]
            if "key.personalBackpack" in src:
                out["key.backpack.personal_backpack"] = src["key.personalBackpack"]
        w(os.path.join(a, "lang", ml + ".json"), out)
    missing = [k for _, k, _ in ITEMS if k not in en]
    if missing:
        print("missing English names:", missing, file=sys.stderr)

    # Recipes (RecipeHelper.registerRecipes, default config). 26.3 dyes are items of their own.
    r = os.path.join(d, "recipe")

    def shaped(name, pattern, key, result, group=None):
        o = {"type": "minecraft:crafting_shaped", "category": "equipment"}
        if group:
            o["group"] = group
        o["pattern"] = pattern
        o["key"] = key
        o["result"] = {"id": f"{NS}:{result}"}
        w(os.path.join(r, name + ".json"), o)

    ring = ["LLL", "LDL", "LLL"]
    shaped("backpack", ["LLL", "L L", "LLL"], {"L": "minecraft:leather"}, "backpack", "backpack")
    shaped("backpack_big", ["LLL", "L L", "LLL"], {"L": f"{NS}:tanned_leather"}, "backpack_big", "backpack_big")
    shaped("backpack_medium", ["LLL", "LNL", "LLL"], {"L": "minecraft:leather", "N": f"{NS}:backpack"}, "backpack_medium",
           "backpack_medium")
    for i in range(1, 17):
        dye = f"minecraft:{snake(COLORS[i])}_dye"
        shaped(backpack_id(0, i), ring, {"L": "minecraft:leather", "D": dye}, backpack_id(0, i), "backpack")
        shaped(backpack_id(2, i), ring, {"L": f"{NS}:tanned_leather", "D": dye}, backpack_id(2, i), "backpack_big")
        # The middle backpack's dye ("MD" in a 3x3 grid) is the recolour recipe's (backpack:recolor), which keeps
        # what the backpack holds; an empty one gives the same result.
    shaped("workbench_backpack", ring, {"L": "minecraft:leather", "D": "minecraft:crafting_table"}, "workbench_backpack")
    shaped("workbench_backpack_big", ring, {"L": f"{NS}:tanned_leather", "D": "minecraft:crafting_table"},
           "workbench_backpack_big")
    shaped("bound_leather", ["SSS", "LSL", "SSS"], {"S": "minecraft:string", "L": "minecraft:leather"}, "bound_leather")
    w(os.path.join(r, "tanned_leather.json"), {"type": "minecraft:smelting", "category": "misc", "cookingtime": 200,
                                                "experience": 0.1, "ingredient": f"{NS}:bound_leather",
                                                "result": {"id": f"{NS}:tanned_leather"}})
    # The special recipes (RecipeEnhanceBackpack, RecipeRecolorBackpack, RecipeIntelligentWorkbenchBackpack).
    for kind in ["enhance", "recolor", "intelligent"]:
        w(os.path.join(r, kind + ".json"), {"type": f"{NS}:{kind}", "category": "equipment"})

    # The creative tab (TabBackpacks, getSubItems' order); the leathers go to vanilla's Ingredients tab (hooks).
    tab = [backpack_id(t, c) for t in range(3) for c in range(17)] + ["backpack_ender", "workbench_backpack",
                                                                    "workbench_backpack_big"]
    shutil.rmtree(os.path.join(d, "sunrise", "creative_tab"), ignore_errors=True)
    w(os.path.join(d, "sunrise", "creative_tab", "backpacks.json"),
      {"title": "itemGroup.backpack.backpacks", "icon": f"{NS}:backpack", "items": [f"{NS}:{i}" for i in tab]})
    # The windows' menus (backpack.rs `menus`): their own slots, each slot's stack limit.
    m = os.path.join(d, "sunrise", "menu")
    shutil.rmtree(m, ignore_errors=True)
    for size in [36, 63, 90]:
        w(os.path.join(m, f"backpack_{size}.json"), {"slots": size, "data_slots": 0, "owned_slots": [64] * size})
    for size in [9, 18]:
        for smart in [False, True]:
            n = (19 if smart else 10) + size
            w(os.path.join(m, f"workbench_{size}{'_smart' if smart else ''}.json"), {"slots": n, "data_slots": 0, "owned_slots": [64] * n})
    w(os.path.join(m, "personal.json"), {"slots": 10, "data_slots": 0, "owned_slots": [1] * 10})
    print(f"{len(ITEMS)} items")


if __name__ == "__main__":
    main()
