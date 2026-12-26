advancement revoke @s only deepoceans:creative/erase
execute store result score @s do_cool run time query gametime
scoreboard players operation @s do_cool %= #ten do_sid
execute unless score @s do_cool matches 0 run return 0
execute at @s as @e[tag=do_base,distance=..64] at @s run damage @s 100000
