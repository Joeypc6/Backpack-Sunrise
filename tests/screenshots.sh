#!/bin/bash
# The listing's screenshots (page/*.png), taken through a running game's control socket with chat hidden.
# Usage: SUNRISE_CONTROL=<control file> CTL=<sunrise-ctl> bash tests/screenshots.sh
export MSYS_NO_PATHCONV=1
[ -n "$SUNRISE_CONTROL" ] || { echo "set SUNRISE_CONTROL" >&2; exit 2; }
CTL=${CTL:-sunrise-ctl}
c() { "$CTL" --timeout 20 "$@"; }
cmd() { c command "$*" >/dev/null; }
w() { c wait "${1:-5}" >/dev/null; }
mkdir -p page
shot() { c screenshot "$(cygpath -w "$PWD/page")\\$1.png" >/dev/null; echo "page/$1.png"; }
c wait-ready >/dev/null
for k in "time set day" "gamerule advance_time false" "weather clear" "difficulty peaceful" "gamemode survival"; do cmd "$k"; done
c options-set chatVisibility hidden >/dev/null
c options-set hideGui false >/dev/null 2>&1
cmd "clear @p"
cmd "item replace entity @p hotbar.0 with backpack:backpack"
for i in "minecraft:diamond 23" "minecraft:iron_ingot 64" "minecraft:gold_ingot 40" "minecraft:redstone 64" "minecraft:oak_log 64" "minecraft:torch 48" "minecraft:bread 16" "minecraft:emerald 9"; do cmd "give @p $i"; done
w 4; c select 1 >/dev/null; w 2
c use-item >/dev/null; w 10
for s in 1 2 3 4 5 6 7 8; do c click-slot $s shift >/dev/null; w 2; done
w 5; shot backpack
c close >/dev/null; w 5
cmd "clear @p"
cmd "item replace entity @p hotbar.0 with backpack:backpack_purple_big"
w 3; c use-item >/dev/null; w 10; shot big_backpack
c close >/dev/null; w 5
cmd "clear @p"
cmd "item replace entity @p hotbar.0 with backpack:workbench_backpack_big"
cmd "give @p minecraft:oak_planks 32"; cmd "give @p minecraft:cobblestone 24"; w 4
c use-item >/dev/null; w 10
c click-slot 1 shift >/dev/null; w 2; c click-slot 2 shift >/dev/null; w 3
c click-slot 100010 >/dev/null; w 2; c click-slot 100002 >/dev/null; w 2; c click-slot 100005 >/dev/null; w 2; c click-slot 100010 >/dev/null; w 4
c mouse-move 0 0 >/dev/null 2>&1; w 3
shot workbench
c close >/dev/null; w 5
cmd "clear @p"
cmd "item replace entity @p hotbar.0 with backpack:backpack_red_big"; w 3
c key shift down >/dev/null; w 2; c key b tap >/dev/null; w 8; c key shift up >/dev/null; w 3
c click-slot 0 >/dev/null; w 3; c click-slot 100000 >/dev/null; w 4
c close >/dev/null; w 5
c open-inventory >/dev/null; w 8; shot tabs; c close >/dev/null; w 5
c look 180 15 >/dev/null; w 3
c key f5 tap >/dev/null; w 10
shot worn
c key f5 tap >/dev/null; c key f5 tap >/dev/null
c options-set chatVisibility full >/dev/null
