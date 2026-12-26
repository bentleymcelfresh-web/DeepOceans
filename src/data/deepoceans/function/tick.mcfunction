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
execute as @e[tag=do_baby] run function deepoceans:swim/baby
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

execute as @e[type=minecraft:marker,tag=do_egg] at @s run function deepoceans:egg/use

execute as @e[tag=do_base] run function deepoceans:hurt/check

execute if score #t do matches 0 as @e[tag=do_l_void_coil] run function deepoceans:anim/tail_void_coil
execute if score #t do matches 0 as @e[tag=do_l_void_coil_baby] run function deepoceans:anim/tail_void_coil_baby
execute if score #t do matches 0 as @e[tag=do_l_trench_serpent] run function deepoceans:anim/tail_trench_serpent
execute if score #t do matches 0 as @e[tag=do_l_trench_serpent_baby] run function deepoceans:anim/tail_trench_serpent_baby
execute as @e[tag=do_anglerfish,tag=!do_rigged] at @s run function deepoceans:rig/anglerfish
execute if score #t do matches 0 as @e[tag=do_anglerfish] run function deepoceans:move/anglerfish
execute as @e[tag=do_frill_shark,tag=!do_rigged] at @s run function deepoceans:rig/frill_shark
execute if score #t do matches 0 as @e[tag=do_frill_shark] run function deepoceans:move/frill_shark
execute as @e[tag=do_ghostfish,tag=!do_rigged] at @s run function deepoceans:rig/ghostfish
execute if score #t do matches 0 as @e[tag=do_ghostfish] run function deepoceans:move/ghostfish
execute as @e[tag=do_gulper_eel,tag=!do_rigged] at @s run function deepoceans:rig/gulper_eel
execute if score #t do matches 0 as @e[tag=do_gulper_eel] run function deepoceans:move/gulper_eel
execute as @e[tag=do_hammerhead,tag=!do_rigged] at @s run function deepoceans:rig/hammerhead
execute if score #t do matches 0 as @e[tag=do_hammerhead] run function deepoceans:move/hammerhead
execute as @e[tag=do_lionfish,tag=!do_rigged] at @s run function deepoceans:rig/lionfish
execute if score #t do matches 0 as @e[tag=do_lionfish] run function deepoceans:move/lionfish
execute as @e[tag=do_megalodon,tag=!do_rigged] at @s run function deepoceans:rig/megalodon
execute if score #t do matches 0 as @e[tag=do_megalodon] run function deepoceans:move/megalodon
execute as @e[tag=do_oarfish,tag=!do_rigged] at @s run function deepoceans:rig/oarfish
execute if score #t do matches 0 as @e[tag=do_oarfish] run function deepoceans:move/oarfish
execute as @e[tag=do_parrot_darter,tag=!do_rigged] at @s run function deepoceans:rig/parrot_darter
execute if score #t do matches 0 as @e[tag=do_parrot_darter] run function deepoceans:move/parrot_darter
execute as @e[tag=do_reef_shark,tag=!do_rigged] at @s run function deepoceans:rig/reef_shark
execute if score #t do matches 0 as @e[tag=do_reef_shark] run function deepoceans:move/reef_shark
execute as @e[tag=do_sea_serpent,tag=!do_rigged] at @s run function deepoceans:rig/sea_serpent
execute if score #t do matches 0 as @e[tag=do_sea_serpent] run function deepoceans:move/sea_serpent
execute as @e[tag=do_siren_fish,tag=!do_rigged] at @s run function deepoceans:rig/siren_fish
execute if score #t do matches 0 as @e[tag=do_siren_fish] run function deepoceans:move/siren_fish
execute as @e[tag=do_sunfin,tag=!do_rigged] at @s run function deepoceans:rig/sunfin
execute if score #t do matches 0 as @e[tag=do_sunfin] run function deepoceans:move/sunfin
execute as @e[tag=do_swordjaw,tag=!do_rigged] at @s run function deepoceans:rig/swordjaw
execute if score #t do matches 0 as @e[tag=do_swordjaw] run function deepoceans:move/swordjaw
execute as @e[tag=do_viperfish,tag=!do_rigged] at @s run function deepoceans:rig/viperfish
execute if score #t do matches 0 as @e[tag=do_viperfish] run function deepoceans:move/viperfish
execute as @e[tag=do_hydra,tag=!do_rigged] at @s run function deepoceans:rig/hydra
execute if score #t do matches 0 as @e[tag=do_hydra] run function deepoceans:move/hydra
execute as @e[tag=do_ghost_whale,tag=!do_rigged] at @s run function deepoceans:rig/ghost_whale
execute if score #t do matches 0 as @e[tag=do_ghost_whale] run function deepoceans:move/ghost_whale
execute as @e[tag=do_narwhal,tag=!do_rigged] at @s run function deepoceans:rig/narwhal
execute if score #t do matches 0 as @e[tag=do_narwhal] run function deepoceans:move/narwhal
execute as @e[tag=do_selkie_seal,tag=!do_rigged] at @s run function deepoceans:rig/selkie_seal
execute if score #t do matches 0 as @e[tag=do_selkie_seal] run function deepoceans:move/selkie_seal
execute as @e[tag=do_manta,tag=!do_rigged] at @s run function deepoceans:rig/manta
execute if score #t do matches 0 as @e[tag=do_manta] run function deepoceans:move/manta
execute as @e[tag=do_reef_ray,tag=!do_rigged] at @s run function deepoceans:rig/reef_ray
execute if score #t do matches 0 as @e[tag=do_reef_ray] run function deepoceans:move/reef_ray
execute as @e[tag=do_void_ray,tag=!do_rigged] at @s run function deepoceans:rig/void_ray
execute if score #t do matches 0 as @e[tag=do_void_ray] run function deepoceans:move/void_ray
execute as @e[tag=do_crystal_turtle,tag=!do_rigged] at @s run function deepoceans:rig/crystal_turtle
execute if score #t do matches 0 as @e[tag=do_crystal_turtle] run function deepoceans:move/crystal_turtle
execute as @e[tag=do_moon_turtle,tag=!do_rigged] at @s run function deepoceans:rig/moon_turtle
execute if score #t do matches 0 as @e[tag=do_moon_turtle] run function deepoceans:move/moon_turtle
execute as @e[tag=do_coral_crab,tag=!do_rigged] at @s run function deepoceans:rig/coral_crab
execute if score #t do matches 0 as @e[tag=do_coral_crab] run function deepoceans:move/coral_crab
execute as @e[tag=do_trench_crab,tag=!do_rigged] at @s run function deepoceans:rig/trench_crab
execute if score #t do matches 0 as @e[tag=do_trench_crab] run function deepoceans:move/trench_crab
execute as @e[tag=do_isopod,tag=!do_rigged] at @s run function deepoceans:rig/isopod
execute if score #t do matches 0 as @e[tag=do_isopod] run function deepoceans:move/isopod
execute as @e[tag=do_abyss_jelly,tag=!do_rigged] at @s run function deepoceans:rig/abyss_jelly
execute if score #t do matches 0 as @e[tag=do_abyss_jelly] run function deepoceans:move/abyss_jelly
execute as @e[tag=do_lantern_jelly,tag=!do_rigged] at @s run function deepoceans:rig/lantern_jelly
execute if score #t do matches 0 as @e[tag=do_lantern_jelly] run function deepoceans:move/lantern_jelly
execute as @e[tag=do_moon_jelly,tag=!do_rigged] at @s run function deepoceans:rig/moon_jelly
execute if score #t do matches 0 as @e[tag=do_moon_jelly] run function deepoceans:move/moon_jelly
execute as @e[tag=do_lure_squid,tag=!do_rigged] at @s run function deepoceans:rig/lure_squid
execute if score #t do matches 0 as @e[tag=do_lure_squid] run function deepoceans:move/lure_squid
execute as @e[tag=do_kraken,tag=!do_rigged] at @s run function deepoceans:rig/kraken
execute if score #t do matches 0 as @e[tag=do_kraken] run function deepoceans:move/kraken
execute as @e[tag=do_charybdis,tag=!do_rigged] at @s run function deepoceans:rig/charybdis
execute if score #t do matches 0 as @e[tag=do_charybdis] run function deepoceans:move/charybdis
execute as @e[tag=do_hippocampus,tag=!do_rigged] at @s run function deepoceans:rig/hippocampus
execute if score #t do matches 0 as @e[tag=do_hippocampus] run function deepoceans:move/hippocampus
execute as @e[tag=do_sea_bunny,tag=!do_rigged] at @s run function deepoceans:rig/sea_bunny
execute if score #t do matches 0 as @e[tag=do_sea_bunny] run function deepoceans:move/sea_bunny
execute as @a at @s if predicate deepoceans:in_water if items entity @s armor.head *[minecraft:custom_data~{do_gear:"dive_mask",do_tier:3}] run effect give @s minecraft:night_vision 12 0 true
execute as @a at @s if predicate deepoceans:in_water if items entity @s armor.feet *[minecraft:custom_data~{do_gear:"flippers",do_tier:3}] run effect give @s minecraft:dolphins_grace 1 0 true
function deepoceans:pirates/tick
function deepoceans:creative/tick
