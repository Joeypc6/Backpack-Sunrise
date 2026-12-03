#!/bin/bash
# In-game test of the Backpack port on Sunrise main cffe922e60, through a running game's control socket.
# Usage: SUNRISE_CONTROL=<the game's control file> CTL=<sunrise-ctl> bash tests/ingame.sh [part]
#   part: all (default), reload (only the after-restart checks: the contents saved by an earlier run).
export MSYS_NO_PATHCONV=1
[ -n "$SUNRISE_CONTROL" ] || { echo "set SUNRISE_CONTROL to the game's control file" >&2; exit 2; }
export SUNRISE_CONTROL
CTL=${CTL:-sunrise-ctl}
c() { "$CTL" --timeout 20 "$@"; }
SHOTS=${SHOTS:-target/ingame-shots}; mkdir -p "$SHOTS"
PART=${1:-all}
pass=0; fail=0
check() { if echo "$2" | grep -q -- "$3"; then pass=$((pass+1)); echo "PASS $1"; else fail=$((fail+1)); echo "FAIL $1: $(echo "$2" | tr '\n' ' ' | head -c 400)"; fi; }
nocheck() { if echo "$2" | grep -q -- "$3"; then fail=$((fail+1)); echo "FAIL $1: $(echo "$2" | tr '\n' ' ' | head -c 400)"; else pass=$((pass+1)); echo "PASS $1"; fi; }
shot() { c screenshot "$(cygpath -w "$SHOTS")\\$1.png" >/dev/null; echo "  shot $1"; }
cmd() { c command "$*" >/dev/null; }
w() { c wait "${1:-5}" >/dev/null; }
hold() { cmd "item replace entity @p weapon.mainhand with $1"; w 4; }
menu() { c screen; }
# The open window's own slots (ids 100000+) and what they hold: "n=<count> <id>x<count> ...".
own() { c screen | python -c "import sys,json; d=json.load(sys.stdin); o=[s for s in d.get('slots',[]) if s['slot']>=100000]; print('n=%d' % len(o), ' '.join('%d:%sx%s' % (s['slot']-100000, s.get('item'), s.get('count')) for s in o if s.get('item')), 'carried=%s' % (d.get('carried') or {}).get('item'))"; }

echo "== setup (day, peaceful, healed)"
c wait-ready >/dev/null
for k in "time set day" "gamerule advance_time false" "weather clear" "difficulty peaceful" "effect give @s minecraft:instant_health 1 10" "gamemode survival"; do cmd "$k"; done
[ "$PART" = reload ] || cmd "clear @p"
w 5

if [ "$PART" = reload ]; then
  echo "== R after a restart: the backpack keeps its emeralds, the worn one is still worn"
  c select 1 >/dev/null; w 3
  c use-item >/dev/null; w 10
  check "the saved backpack still holds 7 emeralds" "$(own)" "minecraft:emeraldx7"
  shot r_reopened
  c close >/dev/null; w 5
  echo "RESULT pass=$pass fail=$fail"
  exit $fail
fi

echo "== 1 a backpack opens on use, 36 slots, with its title"
hold "backpack:backpack"
c use-item >/dev/null; w 10
m=$(own)
check "the backpack window opens with 36 slots" "$m" "n=36 "
shot 01_backpack_open
c close >/dev/null; w 5

echo "== 2 what goes in stays in (close and reopen)"
cmd "give @p minecraft:diamond 5"
cmd "give @p minecraft:stone 64"
w 5
c use-item >/dev/null; w 10
# The diamonds and the stone shift-click into the backpack.
for s in 1 2; do c click-slot $s shift >/dev/null; w 3; done
m=$(own); check "diamonds moved in" "$m" "minecraft:diamondx5"
c close >/dev/null; w 5
check "the diamonds left the inventory" "$(c inventory)" "backpack:backpack"
c use-item >/dev/null; w 10
m=$(own)
check "diamonds still there after reopening" "$m" "minecraft:diamondx5"
check "stone still there after reopening" "$m" "minecraft:stonex64"
shot 02_backpack_contents
echo "== 3 a backpack can't go into a backpack"
c close >/dev/null; w 5
cmd "give @p backpack:backpack_red"
w 5
c use-item >/dev/null; w 10
before=$(menu)
c click-slot 1 shift >/dev/null; w 3
c click-slot 2 shift >/dev/null; w 3
nocheck "no backpack in the backpack's slots" "$(own)" "backpack:"
c close >/dev/null; w 5

echo "== 4 the big backpack: 90 slots, 15 a row"
hold "backpack:backpack_big"
c use-item >/dev/null; w 10
check "big backpack window, 90 slots" "$(own)" "n=90 "
shot 04_big_backpack
c close >/dev/null; w 5
hold "backpack:backpack_green_medium"
c use-item >/dev/null; w 10
check "middle backpack window, 63 slots" "$(own)" "n=63 "
shot 04_medium_backpack
c close >/dev/null; w 5

echo "== 5 the ender backpack opens the ender chest"
cmd "item replace entity @p enderchest.0 with minecraft:emerald 3"
hold "backpack:backpack_ender"
c use-item >/dev/null; w 10
m=$(menu); check "ender chest menu" "$m" "minecraft:emerald"
shot 05_ender
c close >/dev/null; w 5

echo "== 6 the workbench backpack crafts from what it holds"
cmd "clear @p"
cmd "item replace entity @p hotbar.0 with backpack:workbench_backpack"
cmd "give @p minecraft:oak_planks 8"; w 4
c select 1 >/dev/null; w 2
c use-item >/dev/null; w 10
check "workbench window: result, 9 ghosts, 9 slots" "$(own)" "n=19 "
c click-slot 1 shift >/dev/null; w 3
check "planks in the workbench backpack" "$(own)" "10:minecraft:oak_planksx8"
c click-slot 100010 >/dev/null; w 3   # pick the planks up
c click-slot 100001 >/dev/null; w 3   # a ghost into the grid (top middle... left)
c click-slot 100004 >/dev/null; w 3
m=$(own); check "the cursor kept its planks" "$m" "carried=minecraft:oak_planks"
c click-slot 100010 >/dev/null; w 3   # put the planks back
m=$(own)
check "ghosts in the grid" "$m" "1:minecraft:oak_planksx1"
check "the result shows sticks" "$m" "0:minecraft:stickx4"
shot 06_workbench
c click-slot 100000 >/dev/null; w 3
m=$(own); check "sticks on the cursor" "$m" "carried=minecraft:stick"
check "two planks used up" "$m" "10:minecraft:oak_planksx6"
c click-slot 20 >/dev/null; w 3
c click-slot 100000 shift >/dev/null; w 4
m=$(own); check "shift-craft used the rest" "$m" "minecraft:stickx12"
nocheck "no planks left" "$m" "10:minecraft:oak_planks"
c click-slot 100001 >/dev/null; w 3
check "an empty-hand click clears a ghost" "$(own)" "n=19"
c close >/dev/null; w 5
check "the sticks reached the inventory" "$(c inventory)" "minecraft:stick"
nocheck "no ghost planks reached the inventory" "$(c inventory)" "oak_planks"

echo "== 7 rename (sneak + use opens the window)"
hold "backpack:backpack"
c key shift down >/dev/null; w 3
c use-item >/dev/null; w 6
c key shift up >/dev/null; w 3
s=$(c screen); check "the rename window" "$s" "mod"
shot 07_rename
c type "Treasure" >/dev/null 2>&1; w 3
c key enter tap >/dev/null; w 6
check "the backpack is named" "$(c inventory)" "Treasure"

echo "== 8 the backpack slot: wear a big backpack, mark cobblestone, the key opens it"
cmd "clear @p"
cmd "item replace entity @p hotbar.0 with backpack:backpack_red_big"
cmd "give @p minecraft:cobblestone 1"; w 4
c key shift down >/dev/null; w 2
c key b tap >/dev/null; w 8
c key shift up >/dev/null; w 3
check "the backpack slot window (1 + 9 slots)" "$(own)" "n=10 "
c click-slot 0 >/dev/null; w 3; c click-slot 100000 >/dev/null; w 4
check "the big red backpack is worn" "$(own)" "0:backpack:backpack_red_bigx1"
c click-slot 1 >/dev/null; w 3; c click-slot 100001 >/dev/null; w 4
m=$(own); check "cobblestone marked for pickup" "$m" "1:minecraft:cobblestonex1"
check "the mark is a copy (cursor keeps it)" "$m" "carried=minecraft:cobblestone"
c click-slot 1 >/dev/null; w 3
shot 08_personal_slot
c close >/dev/null; w 5
nocheck "the backpack left the inventory" "$(c inventory)" "backpack_red_big"
c key b tap >/dev/null; w 10
check "the key opens the worn backpack (90 slots)" "$(own)" "n=90 "
shot 08_worn_open
c close >/dev/null; w 5
echo "== 9 auto-pickup: cobblestone goes into the worn backpack"
cmd "clear @p"
cmd "summon minecraft:item ~ ~1 ~ {Item:{id:\"minecraft:cobblestone\",count:5}}"
cmd "summon minecraft:item ~ ~1 ~ {Item:{id:\"minecraft:dirt\",count:3}}"
w 40
nocheck "the cobblestone didn't go to the inventory" "$(c inventory)" "cobblestone"
check "the dirt did" "$(c inventory)" "minecraft:dirt"
c key b tap >/dev/null; w 10
check "the cobblestone is in the worn backpack" "$(own)" "minecraft:cobblestonex5"
c close >/dev/null; w 5
c key shift down >/dev/null; w 2
c key b tap >/dev/null; w 8
c key shift up >/dev/null; w 3
m=$(own); check "the backpack slot shows the worn backpack again" "$m" "0:backpack:backpack_red_bigx1"
check "and its cobblestone mark" "$m" "1:minecraft:cobblestonex1"
c close >/dev/null; w 5
echo "== 10 the worn model and the inventory tabs"
c open-inventory >/dev/null; w 8
shot 10_inventory_tabs
c close >/dev/null; w 5
c options-set perspective 2 >/dev/null 2>&1 || { c key f5 tap >/dev/null; w 3; c key f5 tap >/dev/null; }
w 10
shot 10_worn_front
c key f5 tap >/dev/null; w 6
shot 10_worn_model
c key shift down >/dev/null; w 6
shot 10_worn_sneak
c key shift up >/dev/null; w 3
c key f5 tap >/dev/null; w 3
echo "== 12 intelligent workbench: craft it with a book and quill, it keeps a recipe"
cmd "clear @p"
cmd "item replace entity @p hotbar.0 with backpack:workbench_backpack[minecraft:custom_data={intelligent:1b}]"
cmd "give @p minecraft:oak_planks 8"; w 4
c select 1 >/dev/null; w 2
c use-item >/dev/null; w 10
check "the intelligent window: 1 + 9 + 9 recipes + 9" "$(own)" "n=28 "
c click-slot 1 shift >/dev/null; w 3
c click-slot 100019 >/dev/null; w 3; c click-slot 100001 >/dev/null; w 3; c click-slot 100004 >/dev/null; w 3; c click-slot 100019 >/dev/null; w 3
check "sticks show" "$(own)" "0:minecraft:stickx4"
c key s tap >/dev/null; w 4
c click-slot 100010 >/dev/null; w 4
check "the recipe is saved in the first recipe slot" "$(own)" "10:minecraft:stickx4"
shot 12_intelligent
c key c tap >/dev/null; w 4
nocheck "c clears the grid" "$(own)" "1:minecraft:oak_planks"
c click-slot 100010 >/dev/null; w 4
check "clicking the recipe loads its grid" "$(own)" "4:minecraft:oak_planksx1"
c close >/dev/null; w 5
echo "== 13 death drops the worn backpack (keepInventory off)"
cmd "gamerule keep_inventory false"
c command "kill @s" >/dev/null; w 20
c respawn >/dev/null 2>&1; w 20
check "the worn backpack lies where the player died" "$(c entities)" "backpack:backpack_red_big"
echo "== 11 a backpack for the restart"
cmd "item replace entity @p hotbar.0 with backpack:backpack_yellow"
cmd "give @p minecraft:emerald 7"; w 4
c select 1 >/dev/null; w 2
c use-item >/dev/null; w 10
c click-slot 1 shift >/dev/null; w 4
check "emeralds in the yellow backpack" "$(own)" "minecraft:emeraldx7"
c close >/dev/null; w 5
c save >/dev/null; w 10

echo "RESULT pass=$pass fail=$fail"
exit $fail
