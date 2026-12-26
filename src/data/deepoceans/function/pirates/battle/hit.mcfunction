scoreboard players remove @s do_hp 1
scoreboard players set @s do_smoke 60
particle minecraft:explosion_emitter ~ ~3 ~ 1 1 1 0 2 force
particle minecraft:flame ~ ~3 ~ 2 1 2 0.15 80 force
particle minecraft:campfire_cosy_smoke ~ ~3 ~ 2 1 2 0.04 30 force
playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 4 0.8
playsound minecraft:entity.zombie.break_wooden_door hostile @a ~ ~ ~ 3 0.6
playsound minecraft:entity.pillager.hurt hostile @a ~ ~ ~ 2 0.8
