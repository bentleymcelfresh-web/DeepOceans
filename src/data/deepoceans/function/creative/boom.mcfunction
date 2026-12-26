particle minecraft:explosion_emitter ~ ~ ~ 2 2 2 0 6 force
playsound minecraft:entity.generic.explode player @a ~ ~ ~ 4 0.7
execute as @e[type=!minecraft:player,distance=..8] run damage @s 1000 minecraft:explosion
