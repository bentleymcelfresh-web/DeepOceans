scoreboard players add #idle do_sid 1
execute if score #idle do_sid matches 40.. run scoreboard players set #idle do_sid 0
execute as @e[type=minecraft:item_display,tag=do_ship,tag=!do_v2] at @s run function deepoceans:pirates/remove
execute as @e[type=minecraft:item_display,tag=do_ship] at @s run function deepoceans:pirates/ship
tag @e[type=minecraft:item_display,tag=do_pmodel] add do_porphan
execute as @e[type=minecraft:pillager,tag=do_pirate] on passengers run tag @s remove do_porphan
kill @e[type=minecraft:item_display,tag=do_porphan]
scoreboard players add #clock do_sid 1
execute if score #clock do_sid matches 200.. run function deepoceans:pirates/slow
