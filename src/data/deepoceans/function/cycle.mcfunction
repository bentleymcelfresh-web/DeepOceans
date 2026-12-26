schedule function deepoceans:cycle 2s replace
tag @e[type=minecraft:item_display,tag=do_model] add do_orphan
execute as @e[tag=do_base] on passengers run tag @s remove do_orphan
kill @e[type=minecraft:item_display,tag=do_orphan]
execute as @e[tag=do_base] at @s unless entity @a[distance=..96] run function deepoceans:remove
execute at @e[tag=do_hunter] run damage @e[tag=do_prey,distance=..4,limit=1] 3
execute in minecraft:overworld as @a[distance=0..,gamemode=!spectator] at @s run function deepoceans:try
