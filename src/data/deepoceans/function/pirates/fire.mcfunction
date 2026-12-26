scoreboard players set @s do_gun 0
execute unless entity @p[gamemode=!creative,gamemode=!spectator,distance=..40] run return 0
scoreboard players set @s do_smoke 40
execute if score #size do_sid matches 1 at @s run function deepoceans:pirates/size/blast1
execute if score #size do_sid matches 2 at @s run function deepoceans:pirates/size/blast2
execute if score #size do_sid matches 3 at @s run function deepoceans:pirates/size/blast3
execute if score #size do_sid matches 4 at @s run function deepoceans:pirates/size/blast4
execute positioned ~ ~2 ~ facing entity @p[gamemode=!creative,gamemode=!spectator,distance=..40] eyes if entity @p[distance=3..] positioned ^ ^ ^3 run particle minecraft:large_smoke ~ ~ ~ 0.1 0.1 0.1 0.01 3 force
execute positioned ~ ~2 ~ facing entity @p[gamemode=!creative,gamemode=!spectator,distance=..40] eyes if entity @p[distance=6..] positioned ^ ^ ^6 run particle minecraft:large_smoke ~ ~ ~ 0.1 0.1 0.1 0.01 3 force
execute positioned ~ ~2 ~ facing entity @p[gamemode=!creative,gamemode=!spectator,distance=..40] eyes if entity @p[distance=9..] positioned ^ ^ ^9 run particle minecraft:large_smoke ~ ~ ~ 0.1 0.1 0.1 0.01 3 force
execute positioned ~ ~2 ~ facing entity @p[gamemode=!creative,gamemode=!spectator,distance=..40] eyes if entity @p[distance=12..] positioned ^ ^ ^12 run particle minecraft:large_smoke ~ ~ ~ 0.1 0.1 0.1 0.01 3 force
execute positioned ~ ~2 ~ facing entity @p[gamemode=!creative,gamemode=!spectator,distance=..40] eyes if entity @p[distance=15..] positioned ^ ^ ^15 run particle minecraft:large_smoke ~ ~ ~ 0.1 0.1 0.1 0.01 3 force
execute positioned ~ ~2 ~ facing entity @p[gamemode=!creative,gamemode=!spectator,distance=..40] eyes if entity @p[distance=18..] positioned ^ ^ ^18 run particle minecraft:large_smoke ~ ~ ~ 0.1 0.1 0.1 0.01 3 force
execute positioned ~ ~2 ~ facing entity @p[gamemode=!creative,gamemode=!spectator,distance=..40] eyes if entity @p[distance=21..] positioned ^ ^ ^21 run particle minecraft:large_smoke ~ ~ ~ 0.1 0.1 0.1 0.01 3 force
execute at @p[gamemode=!creative,gamemode=!spectator,distance=..40] run particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force
execute at @p[gamemode=!creative,gamemode=!spectator,distance=..40] run particle minecraft:splash ~ ~ ~ 1.5 0.5 1.5 0.2 80 force
execute at @p[gamemode=!creative,gamemode=!spectator,distance=..40] run playsound minecraft:entity.dragon_fireball.explode hostile @a ~ ~ ~ 2 0.8
execute at @p[gamemode=!creative,gamemode=!spectator,distance=..40] run playsound minecraft:block.fire.extinguish hostile @a ~ ~ ~ 1 0.7
damage @p[gamemode=!creative,gamemode=!spectator,distance=..40] 4 minecraft:explosion
