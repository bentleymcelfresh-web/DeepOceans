scoreboard players remove @a[scores={do_cd=1..}] do_cd 1
scoreboard players remove @a[scores={do_shake=1..}] do_shake 1
execute as @a[gamemode=!spectator] at @s unless score @s do_cd matches 1.. if entity @e[tag=do_giant,distance=..28] run function deepoceans:fx/pass
execute as @a[scores={do_shake=1..}] at @s run function deepoceans:fx/shake
