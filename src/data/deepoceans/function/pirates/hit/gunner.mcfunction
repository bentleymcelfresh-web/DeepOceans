playsound minecraft:entity.firework_rocket.blast hostile @a ~ ~ ~ 1.2 1
playsound minecraft:block.fire.extinguish hostile @a ~ ~ ~ 1.2 1
particle minecraft:white_smoke ^ ^ ^1.2 0.2 0.2 0.2 0.05 15
playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 1.2 1.7
particle minecraft:flame ^-0.3 ^ ^1.3 0.3 0.2 0.3 0.08 25
particle minecraft:large_smoke ^-0.3 ^ ^2 0.6 0.4 0.6 0.03 20
particle minecraft:crit ^-0.3 ^ ^3 0.9 0.5 0.9 0.2 30
damage @p[gamemode=!creative,gamemode=!spectator,distance=..11] 8 minecraft:mob_attack by @s
