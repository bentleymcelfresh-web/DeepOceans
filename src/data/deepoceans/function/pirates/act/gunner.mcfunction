execute at @s if entity @p[gamemode=!creative,gamemode=!spectator,distance=..10] run rotate @s facing entity @p[gamemode=!creative,gamemode=!spectator,distance=..10] feet
execute at @s run rotate @s ~ 0
execute at @s on passengers run rotate @s ~ 0
execute at @s unless score @s do_act matches 1.. if entity @p[gamemode=!creative,gamemode=!spectator,distance=..10] run scoreboard players set @s do_act 1
execute if score @s do_act matches 16 at @s anchored eyes run function deepoceans:pirates/hit/gunner
execute if score @s do_act matches 1 on passengers run function deepoceans:pirates/anim/gunner_a0
execute if score @s do_act matches 3 on passengers run function deepoceans:pirates/anim/gunner_a1
execute if score @s do_act matches 5 on passengers run function deepoceans:pirates/anim/gunner_a2
execute if score @s do_act matches 7 on passengers run function deepoceans:pirates/anim/gunner_a3
execute if score @s do_act matches 9 on passengers run function deepoceans:pirates/anim/gunner_a4
execute if score @s do_act matches 11 on passengers run function deepoceans:pirates/anim/gunner_a5
execute if score @s do_act matches 13 on passengers run function deepoceans:pirates/anim/gunner_a6
execute if score @s do_act matches 15 on passengers run function deepoceans:pirates/anim/gunner_a7
execute if score @s do_act matches 17 on passengers run function deepoceans:pirates/anim/gunner_a8
execute if score @s do_act matches 19 on passengers run function deepoceans:pirates/anim/gunner_a9
execute if score @s do_act matches 21 on passengers run function deepoceans:pirates/anim/gunner_a10
execute if score @s do_act matches 23 on passengers run function deepoceans:pirates/anim/gunner_a11
execute if score @s do_act matches 25 on passengers run function deepoceans:pirates/anim/gunner_a12
execute if score @s do_act matches 27 on passengers run function deepoceans:pirates/anim/gunner_a13
execute if score @s do_act matches 29 on passengers run function deepoceans:pirates/anim/gunner_a14
execute if score @s do_act matches 31 on passengers run function deepoceans:pirates/anim/gunner_a15
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 0 on passengers run function deepoceans:pirates/anim/gunner_i0
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 2 on passengers run function deepoceans:pirates/anim/gunner_i1
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 4 on passengers run function deepoceans:pirates/anim/gunner_i2
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 6 on passengers run function deepoceans:pirates/anim/gunner_i3
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 8 on passengers run function deepoceans:pirates/anim/gunner_i4
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 10 on passengers run function deepoceans:pirates/anim/gunner_i5
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 12 on passengers run function deepoceans:pirates/anim/gunner_i6
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 14 on passengers run function deepoceans:pirates/anim/gunner_i7
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 16 on passengers run function deepoceans:pirates/anim/gunner_i8
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 18 on passengers run function deepoceans:pirates/anim/gunner_i9
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 20 on passengers run function deepoceans:pirates/anim/gunner_i10
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 22 on passengers run function deepoceans:pirates/anim/gunner_i11
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 24 on passengers run function deepoceans:pirates/anim/gunner_i12
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 26 on passengers run function deepoceans:pirates/anim/gunner_i13
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 28 on passengers run function deepoceans:pirates/anim/gunner_i14
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 30 on passengers run function deepoceans:pirates/anim/gunner_i15
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 32 on passengers run function deepoceans:pirates/anim/gunner_i16
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 34 on passengers run function deepoceans:pirates/anim/gunner_i17
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 36 on passengers run function deepoceans:pirates/anim/gunner_i18
execute unless score @s do_act matches 1..32 if score #idle do_sid matches 38 on passengers run function deepoceans:pirates/anim/gunner_i19
execute if score @s do_act matches 1.. run scoreboard players add @s do_act 1
execute if score @s do_act matches 80.. run scoreboard players set @s do_act 0
