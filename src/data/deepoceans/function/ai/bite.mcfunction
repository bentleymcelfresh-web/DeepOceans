damage @p[gamemode=!creative,gamemode=!spectator] 6 minecraft:mob_attack by @s
scoreboard players set @s do_t 200
execute at @s run playsound deepoceans:lev_bite hostile @a ~ ~ ~ 4 1
