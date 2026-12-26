scoreboard players set @s do_cd 240
scoreboard players set @s do_shake 50
playsound deepoceans:roar_close hostile @s ~ ~ ~ 2 1
effect give @s minecraft:darkness 4 0 true
execute at @e[tag=do_giant,distance=..28,sort=nearest,limit=1] run function deepoceans:fx/burst
