execute store result score @s do_new run data get entity @s Health 10
execute if score @s do_new < @s do_hp run function deepoceans:hurt/play
scoreboard players operation @s do_hp = @s do_new
