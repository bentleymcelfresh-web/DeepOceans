scoreboard players add #ray do_sid 1
execute if score #ray do_sid matches 100.. run return run function deepoceans:creative/impact
execute unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return run function deepoceans:creative/impact
particle minecraft:end_rod ~ ~ ~ 0 0 0 0 1 force
execute positioned ^ ^ ^1 run function deepoceans:creative/ray
