advancement revoke @s only deepoceans:gear/sonar_2
execute store result score @s do_ping run time query gametime
scoreboard players operation @s do_ping %= #40 do
execute if score @s do_ping matches 0 at @s run effect give @e[tag=do_base,distance=..40] minecraft:glowing 3 0 true
execute if score @s do_ping matches 0 at @s run playsound minecraft:block.note_block.bell player @s ~ ~ ~ 1 2
