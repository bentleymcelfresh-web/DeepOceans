scoreboard players set @s do_t 120
scoreboard players set @s do_wait 900
tag @s remove do_attack
execute if predicate {condition:"minecraft:random_chance",chance:0.5} run tag @s add do_attack
execute at @s run playsound deepoceans:roar_close hostile @a ~ ~ ~ 4 0.8
