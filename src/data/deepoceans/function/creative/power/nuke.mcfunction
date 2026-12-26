advancement revoke @s only deepoceans:creative/nuke
execute store result score @s do_cool run time query gametime
scoreboard players operation @s do_cool %= #ten do_sid
execute unless score @s do_cool matches 0 run return 0
scoreboard players set #mode do_sid 2
scoreboard players set #ray do_sid 0
execute at @s anchored eyes positioned ^ ^ ^3 run function deepoceans:creative/ray
