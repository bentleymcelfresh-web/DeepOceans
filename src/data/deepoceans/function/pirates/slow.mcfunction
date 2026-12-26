scoreboard players set #clock do_sid 0
execute as @e[tag=do_ship] at @s unless entity @a[distance=..140] run function deepoceans:pirates/remove
execute in minecraft:overworld as @a[distance=0..,gamemode=!spectator] at @s run function deepoceans:pirates/try
function deepoceans:pirates/rival
