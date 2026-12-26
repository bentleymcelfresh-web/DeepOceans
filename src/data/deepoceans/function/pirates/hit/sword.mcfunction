playsound minecraft:entity.player.attack.sweep hostile @a ~ ~ ~ 1.2 1
playsound minecraft:item.trident.hit hostile @a ~ ~ ~ 1.2 1
particle minecraft:sweep_attack ^ ^ ^1.2 0.3 0.2 0.3 0 3
playsound minecraft:entity.player.attack.sweep hostile @a ~ ~ ~ 1 0.9
particle minecraft:sweep_attack ^ ^-0.4 ^1.4 0 0 0 0 1
damage @p[gamemode=!creative,gamemode=!spectator,distance=..4.5] 5 minecraft:mob_attack by @s
