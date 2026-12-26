scoreboard players remove @s do_t 1
execute if score @s do_t matches 201.. run function deepoceans:swim/to_player
execute if score @s do_t matches 201.. run function deepoceans:swim/avoid
execute if score @s do_t matches 201.. at @s if block ^ ^ ^4 water run tp @s ^ ^ ^0.14
execute if score @s do_t matches 201.. at @s if entity @s[tag=do_attack] if entity @a[gamemode=!creative,gamemode=!spectator,distance=..8] run function deepoceans:ai/bite
execute if score @s do_t matches 201.. at @s if entity @s[tag=!do_attack] if entity @a[distance=..12] run scoreboard players set @s do_t 200
execute if score @s do_t matches ..200 at @s positioned ^ ^ ^10 if entity @a[distance=..30] run rotate @s ~1.5 ~
execute if score @s do_t matches ..200 run function deepoceans:swim/avoid
execute if score @s do_t matches ..200 at @s if block ^ ^ ^4 water run tp @s ^ ^ ^0.12
