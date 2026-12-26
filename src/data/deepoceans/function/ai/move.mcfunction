scoreboard players remove @s do_t 1
execute if score @s do_t matches 41.. at @s facing entity @p[gamemode=!creative,gamemode=!spectator] eyes if block ^ ^ ^3 water run tp @s ^ ^ ^0.55 ~ ~
execute if score @s do_t matches 41.. at @s if entity @s[tag=do_attack] if entity @a[gamemode=!creative,gamemode=!spectator,distance=..5] run function deepoceans:ai/bite
execute if score @s do_t matches 41.. at @s if entity @s[tag=!do_attack] if entity @a[distance=..9] run scoreboard players set @s do_t 40
execute if score @s do_t matches ..40 at @s facing entity @p[gamemode=!creative,gamemode=!spectator] eyes rotated ~180 0 if block ^ ^ ^3 water run tp @s ^ ^ ^0.6 ~ ~
