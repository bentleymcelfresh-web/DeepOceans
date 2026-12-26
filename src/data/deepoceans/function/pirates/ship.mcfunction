execute unless entity @s[tag=do_solid] run function deepoceans:pirates/solid
scoreboard players operation #cur do_sid = @s do_sid
execute unless score @s do_size matches 1..4 run scoreboard players set @s do_size 1
scoreboard players operation #size do_sid = @s do_size
tag @a remove do_aboard
execute if score #size do_sid matches 1 at @s as @e[tag=do_col,distance=..32] if score @s do_sid = #cur do_sid at @s positioned ~-0.5 ~0.8 ~-0.5 run tag @a[dx=0,dy=1,dz=0,gamemode=!spectator] add do_aboard
execute if score #size do_sid matches 2 at @s as @e[tag=do_col,distance=..32] if score @s do_sid = #cur do_sid at @s positioned ~-0.75 ~1.3 ~-0.75 run tag @a[dx=0.5,dy=1,dz=0.5,gamemode=!spectator] add do_aboard
execute if score #size do_sid matches 3 at @s as @e[tag=do_col,distance=..32] if score @s do_sid = #cur do_sid at @s positioned ~-1 ~1.8 ~-1 run tag @a[dx=1,dy=1,dz=1,gamemode=!spectator] add do_aboard
execute if score #size do_sid matches 4 at @s as @e[tag=do_col,distance=..32] if score @s do_sid = #cur do_sid at @s positioned ~-1.38 ~2.55 ~-1.38 run tag @a[dx=1.75,dy=1,dz=1.75,gamemode=!spectator] add do_aboard
execute if score #size do_sid matches 1 unless entity @a[tag=do_aboard] at @s unless block ^3 ^-1 ^8 minecraft:water run rotate @s ~-2 0
execute if score #size do_sid matches 2 unless entity @a[tag=do_aboard] at @s unless block ^4.5 ^-1 ^12 minecraft:water run rotate @s ~-2 0
execute if score #size do_sid matches 3 unless entity @a[tag=do_aboard] at @s unless block ^6 ^-1 ^16 minecraft:water run rotate @s ~-2 0
execute if score #size do_sid matches 4 unless entity @a[tag=do_aboard] at @s unless block ^8.25 ^-1 ^22 minecraft:water run rotate @s ~-2 0
execute if score #size do_sid matches 1 unless entity @a[tag=do_aboard] at @s unless block ^-3 ^-1 ^8 minecraft:water run rotate @s ~2 0
execute if score #size do_sid matches 2 unless entity @a[tag=do_aboard] at @s unless block ^-4.5 ^-1 ^12 minecraft:water run rotate @s ~2 0
execute if score #size do_sid matches 3 unless entity @a[tag=do_aboard] at @s unless block ^-6 ^-1 ^16 minecraft:water run rotate @s ~2 0
execute if score #size do_sid matches 4 unless entity @a[tag=do_aboard] at @s unless block ^-8.25 ^-1 ^22 minecraft:water run rotate @s ~2 0
execute if score #size do_sid matches 1 unless entity @a[tag=do_aboard] at @s unless block ^ ^-1 ^10 minecraft:water run rotate @s ~4 0
execute if score #size do_sid matches 2 unless entity @a[tag=do_aboard] at @s unless block ^ ^-1 ^15 minecraft:water run rotate @s ~4 0
execute if score #size do_sid matches 3 unless entity @a[tag=do_aboard] at @s unless block ^ ^-1 ^20 minecraft:water run rotate @s ~4 0
execute if score #size do_sid matches 4 unless entity @a[tag=do_aboard] at @s unless block ^ ^-1 ^27.5 minecraft:water run rotate @s ~4 0
execute if score #size do_sid matches 1 at @s if block ^ ^-1 ^7 minecraft:water if block ^1.5 ^-1 ^7 minecraft:water if block ^-1.5 ^-1 ^7 minecraft:water if block ^ ^-1 ^9 minecraft:water run function deepoceans:pirates/move
execute if score #size do_sid matches 2 at @s if block ^ ^-1 ^10.5 minecraft:water if block ^2.25 ^-1 ^10.5 minecraft:water if block ^-2.25 ^-1 ^10.5 minecraft:water if block ^ ^-1 ^13.5 minecraft:water run function deepoceans:pirates/move
execute if score #size do_sid matches 3 at @s if block ^ ^-1 ^14 minecraft:water if block ^3 ^-1 ^14 minecraft:water if block ^-3 ^-1 ^14 minecraft:water if block ^ ^-1 ^18 minecraft:water run function deepoceans:pirates/move
execute if score #size do_sid matches 4 at @s if block ^ ^-1 ^19.25 minecraft:water if block ^4.12 ^-1 ^19.25 minecraft:water if block ^-4.12 ^-1 ^19.25 minecraft:water if block ^ ^-1 ^24.75 minecraft:water run function deepoceans:pirates/move
function deepoceans:pirates/place_solid
scoreboard players set #alive do_sid 0
execute at @s as @e[type=minecraft:pillager,tag=do_slot0,distance=..32] if score @s do_sid = #cur do_sid run function deepoceans:pirates/hold0
execute at @s as @e[type=minecraft:pillager,tag=do_slot1,distance=..32] if score @s do_sid = #cur do_sid run function deepoceans:pirates/hold1
execute at @s as @e[type=minecraft:pillager,tag=do_slot2,distance=..32] if score @s do_sid = #cur do_sid run function deepoceans:pirates/hold2
execute at @s as @e[type=minecraft:pillager,tag=do_slot3,distance=..32] if score @s do_sid = #cur do_sid run function deepoceans:pirates/hold3
execute if score #alive do_sid matches 0 at @s run function deepoceans:pirates/sink
scoreboard players add @s do_gun 1
execute if score @s do_smoke matches 1.. at @s run function deepoceans:pirates/smoke
execute unless score @s do_hp matches -99.. store result score @s do_hp run scoreboard players get @s do_size
execute unless score @s do_hpset matches 1 run scoreboard players operation @s do_hp *= #three do_sid
execute unless score @s do_hpset matches 1 run scoreboard players add @s do_hp 4
scoreboard players set @s do_hpset 1
tag @s add do_me
execute at @s if entity @e[type=minecraft:item_display,tag=do_ship,tag=!do_me,distance=..64,limit=1,sort=nearest] run function deepoceans:pirates/battle/tick
tag @s remove do_me
execute if score @s do_hp matches ..0 at @s run return run function deepoceans:pirates/battle/lose
execute if score @s do_gun matches 80.. at @s run function deepoceans:pirates/fire
tag @a remove do_aboard
