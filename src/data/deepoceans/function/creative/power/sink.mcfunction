advancement revoke @s only deepoceans:creative/sink
execute store result score @s do_cool run time query gametime
scoreboard players operation @s do_cool %= #ten do_sid
execute unless score @s do_cool matches 0 run return 0
execute at @s as @e[type=minecraft:item_display,tag=do_ship,distance=..64] run scoreboard players set @s do_hp 0
