advancement revoke @s only deepoceans:gear/propeller_2
execute at @s if predicate deepoceans:in_water anchored eyes positioned ^ ^ ^0.8 if predicate deepoceans:in_water at @s positioned ^ ^ ^0.8 if predicate deepoceans:in_water at @s run tp @s ^ ^ ^0.28
execute at @s if predicate deepoceans:in_water run particle minecraft:bubble ^ ^0.6 ^-1 0.2 0.2 0.2 0.05 4
execute store result score @s do_ping run time query gametime
scoreboard players operation @s do_ping %= #8 do
execute if score @s do_ping matches 0 at @s run playsound deepoceans:motor player @a ~ ~ ~ 0.8 1.15
