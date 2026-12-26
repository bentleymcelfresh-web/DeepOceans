execute store result score #n do_sid if entity @e[type=minecraft:item_display,tag=do_ship]
execute unless score #n do_sid matches 1 run return 0
execute store result score #r do_sid run random value 0..3
execute unless score #r do_sid matches 0 run return 0
execute as @e[type=minecraft:item_display,tag=do_ship,limit=1] at @s positioned ^40 ^ ^ positioned over world_surface align y run function deepoceans:pirates/place
