execute at @s positioned ^ ^ ^39 facing entity @p[gamemode=!creative,gamemode=!spectator] eyes positioned ^ ^ ^1 run rotate @s facing ~ ~ ~
execute at @s positioned ^ ^ ^-30 if entity @p[gamemode=!creative,gamemode=!spectator,distance=..30] run rotate @s ~1.5 ~
