execute as @e[tag=do_base] at @s on passengers run rotate @s ~ ~
scoreboard players add #c do 1
execute if score #c do matches 9600.. run scoreboard players set #c do 0
scoreboard players operation #t do = #c do
scoreboard players operation #t do %= #3 do
scoreboard players operation #f do = #c do
scoreboard players operation #f do /= #3 do
scoreboard players operation #f do %= #32 do
execute if score #t do matches 0 as @e[tag=do_kelp_wyrm] run function deepoceans:anim/kelp_wyrm
execute if score #t do matches 0 as @e[tag=do_abyss_maw] run function deepoceans:anim/abyss_maw
execute if score #t do matches 0 as @e[tag=do_tide_tyrant] run function deepoceans:anim/tide_tyrant
execute if score #t do matches 0 as @e[tag=do_void_coil] run function deepoceans:anim/void_coil
execute if score #t do matches 0 as @e[tag=do_reef_colossus] run function deepoceans:anim/reef_colossus
execute if score #t do matches 0 as @e[tag=do_lantern_dread] run function deepoceans:anim/lantern_dread
execute if score #t do matches 0 as @e[tag=do_trench_serpent] run function deepoceans:anim/trench_serpent
execute if score #t do matches 0 as @e[tag=do_storm_ray] run function deepoceans:anim/storm_ray
execute if score #t do matches 0 as @e[tag=do_bone_warden] run function deepoceans:anim/bone_warden
execute if score #t do matches 0 as @e[tag=do_magma_ripper] run function deepoceans:anim/magma_ripper
execute if score #t do matches 0 as @e[tag=do_frost_fang] run function deepoceans:anim/frost_fang
execute if score #t do matches 0 as @e[tag=do_crown_squid] run function deepoceans:anim/crown_squid
execute if score #t do matches 0 as @e[tag=do_leviathan] run function deepoceans:anim/leviathan
function deepoceans:fx
scoreboard players operation #w do = #c do
scoreboard players operation #w do %= #5 do
execute if score #w do matches 0 at @e[tag=do_giant] run function deepoceans:fx/wake
scoreboard players operation #s do = #c do
scoreboard players operation #s do %= #80 do
execute if score #s do matches 0 at @e[tag=do_giant] run playsound deepoceans:swim hostile @a ~ ~ ~ 2 0.8
scoreboard players operation #a do = #c do
scoreboard players operation #a do %= #200 do
execute if score #a do matches 0 run function deepoceans:fx/ambient
scoreboard players remove #rest do 1
execute as @e[tag=do_giant] run function deepoceans:ai/tick
execute as @e[tag=do_baby] at @s if entity @e[tag=do_giant,distance=10..48] facing entity @e[tag=do_giant,sort=nearest,limit=1] feet if block ^ ^ ^2 water run tp @s ^ ^ ^0.25 ~ ~
execute if score #t do matches 0 as @e[tag=do_kelp_wyrm_baby] run function deepoceans:anim/kelp_wyrm_baby
execute if score #t do matches 0 as @e[tag=do_abyss_maw_baby] run function deepoceans:anim/abyss_maw_baby
execute if score #t do matches 0 as @e[tag=do_tide_tyrant_baby] run function deepoceans:anim/tide_tyrant_baby
execute if score #t do matches 0 as @e[tag=do_void_coil_baby] run function deepoceans:anim/void_coil_baby
execute if score #t do matches 0 as @e[tag=do_reef_colossus_baby] run function deepoceans:anim/reef_colossus_baby
execute if score #t do matches 0 as @e[tag=do_lantern_dread_baby] run function deepoceans:anim/lantern_dread_baby
execute if score #t do matches 0 as @e[tag=do_trench_serpent_baby] run function deepoceans:anim/trench_serpent_baby
execute if score #t do matches 0 as @e[tag=do_storm_ray_baby] run function deepoceans:anim/storm_ray_baby
execute if score #t do matches 0 as @e[tag=do_bone_warden_baby] run function deepoceans:anim/bone_warden_baby
execute if score #t do matches 0 as @e[tag=do_magma_ripper_baby] run function deepoceans:anim/magma_ripper_baby
execute if score #t do matches 0 as @e[tag=do_frost_fang_baby] run function deepoceans:anim/frost_fang_baby
execute if score #t do matches 0 as @e[tag=do_crown_squid_baby] run function deepoceans:anim/crown_squid_baby
execute if score #t do matches 0 as @e[tag=do_leviathan_baby] run function deepoceans:anim/leviathan_baby

function deepoceans:tail/tick
