scoreboard players remove @s[scores={do_wait=1..}] do_wait 1
execute unless score @s do_t matches 1.. unless score @s do_wait matches 1.. at @s if entity @a[gamemode=!creative,gamemode=!spectator,distance=..36] at @p[gamemode=!creative,gamemode=!spectator] if block ~ ~ ~ water run function deepoceans:ai/notice
execute if score @s do_t matches 1.. run function deepoceans:ai/move
execute unless score @s do_t matches 1.. run function deepoceans:swim/wander
function deepoceans:voice/tick
