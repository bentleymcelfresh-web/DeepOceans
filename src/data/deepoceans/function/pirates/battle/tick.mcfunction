execute unless score @s do_war matches 0.. run scoreboard players set @s do_war 30
scoreboard players add @s do_war 1
execute unless entity @a[tag=do_aboard] unless entity @e[type=minecraft:item_display,tag=do_ship,tag=!do_me,distance=..28,limit=1,sort=nearest] positioned ^100 ^ ^ if entity @e[type=minecraft:item_display,tag=do_ship,tag=!do_me,distance=..100,limit=1,sort=nearest] at @s run rotate @s ~-2 0
execute unless entity @a[tag=do_aboard] at @s unless entity @e[type=minecraft:item_display,tag=do_ship,tag=!do_me,distance=..28,limit=1,sort=nearest] positioned ^-100 ^ ^ if entity @e[type=minecraft:item_display,tag=do_ship,tag=!do_me,distance=..100,limit=1,sort=nearest] at @s run rotate @s ~2 0
execute unless entity @a[tag=do_aboard] at @s if entity @e[type=minecraft:item_display,tag=do_ship,tag=!do_me,distance=..18,limit=1,sort=nearest] positioned ^100 ^ ^ if entity @e[type=minecraft:item_display,tag=do_ship,tag=!do_me,distance=..100,limit=1,sort=nearest] at @s run rotate @s ~3 0
execute if score @s do_war matches 60.. at @s run function deepoceans:pirates/battle/fire
