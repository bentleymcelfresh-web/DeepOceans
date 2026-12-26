execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:resistance 12 4 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:regeneration 12 4 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:saturation 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:water_breathing 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:fire_resistance 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:night_vision 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:conduit_power 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:resistance 12 4 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:regeneration 12 4 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:saturation 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:water_breathing 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:fire_resistance 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:night_vision 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"god"}] run effect give @s minecraft:conduit_power 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"head"}] run effect give @s minecraft:night_vision 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"head"}] run effect give @s minecraft:water_breathing 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"head"}] run effect give @s minecraft:night_vision 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"head"}] run effect give @s minecraft:water_breathing 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"chest"}] run effect give @s minecraft:water_breathing 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"chest"}] run effect give @s minecraft:regeneration 12 4 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"chest"}] run effect give @s minecraft:water_breathing 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"chest"}] run effect give @s minecraft:regeneration 12 4 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"legs"}] run effect give @s minecraft:dolphins_grace 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"legs"}] run effect give @s minecraft:resistance 12 4 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"legs"}] run effect give @s minecraft:dolphins_grace 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"legs"}] run effect give @s minecraft:resistance 12 4 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"feet"}] run effect give @s minecraft:dolphins_grace 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"feet"}] run effect give @s minecraft:dolphins_grace 12 0 true
execute as @a if items entity @s armor.* *[minecraft:custom_data~{do_cr:"fast"}] run effect give @s minecraft:dolphins_grace 12 0 true
execute as @a if items entity @s weapon.offhand *[minecraft:custom_data~{do_cr:"fast"}] run effect give @s minecraft:dolphins_grace 12 0 true
execute as @a[scores={do_menu=1},gamemode=creative] run function deepoceans:creative/give/1
execute as @a[scores={do_menu=2},gamemode=creative] run function deepoceans:creative/give/2
execute as @a[scores={do_menu=3},gamemode=creative] run function deepoceans:creative/give/3
execute as @a[scores={do_menu=4},gamemode=creative] run function deepoceans:creative/give/4
execute as @a[scores={do_menu=5},gamemode=creative] run function deepoceans:creative/give/5
execute as @a[scores={do_menu=6},gamemode=creative] run function deepoceans:creative/give/6
execute as @a[scores={do_menu=7},gamemode=creative] run function deepoceans:creative/give/7
execute as @a[scores={do_menu=8},gamemode=creative] run function deepoceans:creative/give/8
execute as @a[scores={do_menu=9},gamemode=creative] at @s rotated ~ 0 positioned ^ ^ ^30 run function deepoceans:pirates/summon/gold
execute as @a[scores={do_menu=10},gamemode=creative] at @s rotated ~ 0 positioned ^ ^ ^30 run function deepoceans:pirates/summon/blackbeard
execute as @a[scores={do_menu=11},gamemode=creative] at @s rotated ~ 0 positioned ^ ^ ^30 run function deepoceans:pirates/summon/scarlet
execute as @a[scores={do_menu=12},gamemode=creative] at @s rotated ~ 0 positioned ^ ^ ^30 run function deepoceans:pirates/summon/ghost
execute as @a[scores={do_menu=13},gamemode=creative] at @s rotated ~ 0 positioned ^ ^ ^30 run function deepoceans:pirates/summon/rover
execute as @a[scores={do_menu=1..},gamemode=!creative] run tellraw @s "Switch to creative mode to use the Deep Oceans menu."
scoreboard players set @a do_menu 0
scoreboard players enable @a do_menu
