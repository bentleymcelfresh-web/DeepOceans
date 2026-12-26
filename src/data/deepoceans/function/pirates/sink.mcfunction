playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 4 0.5
playsound minecraft:entity.wither.break_block hostile @a ~ ~ ~ 3 0.5
playsound minecraft:entity.elder_guardian.death hostile @a ~ ~ ~ 2 0.6
particle minecraft:explosion_emitter ~ ~2 ~ 3 1 3 0 8 force
particle minecraft:campfire_signal_smoke ~ ~1 ~ 3 1 3 0.02 80 force
particle minecraft:bubble_pop ~ ~ ~ 5 0.5 5 0.1 300 force
particle minecraft:splash ~ ~ ~ 3 0.5 3 0.1 200
playsound minecraft:entity.generic.splash hostile @a ~ ~ ~ 3 0.6
function deepoceans:pirates/unsolid
kill @s
