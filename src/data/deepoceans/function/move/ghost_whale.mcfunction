execute unless score @s do_off matches 0.. store result score @s do_off run random value 0..15
scoreboard players operation @s do_f = #f do
scoreboard players operation @s do_f += @s do_off
scoreboard players operation @s do_f %= #16 do
execute if score @s do_f matches 0 on passengers run function deepoceans:move/ghost_whale/s0
execute if score @s do_f matches 1 on passengers run function deepoceans:move/ghost_whale/s1
execute if score @s do_f matches 2 on passengers run function deepoceans:move/ghost_whale/s2
execute if score @s do_f matches 3 on passengers run function deepoceans:move/ghost_whale/s3
execute if score @s do_f matches 4 on passengers run function deepoceans:move/ghost_whale/s4
execute if score @s do_f matches 5 on passengers run function deepoceans:move/ghost_whale/s5
execute if score @s do_f matches 6 on passengers run function deepoceans:move/ghost_whale/s6
execute if score @s do_f matches 7 on passengers run function deepoceans:move/ghost_whale/s7
execute if score @s do_f matches 8 on passengers run function deepoceans:move/ghost_whale/s8
execute if score @s do_f matches 9 on passengers run function deepoceans:move/ghost_whale/s9
execute if score @s do_f matches 10 on passengers run function deepoceans:move/ghost_whale/s10
execute if score @s do_f matches 11 on passengers run function deepoceans:move/ghost_whale/s11
execute if score @s do_f matches 12 on passengers run function deepoceans:move/ghost_whale/s12
execute if score @s do_f matches 13 on passengers run function deepoceans:move/ghost_whale/s13
execute if score @s do_f matches 14 on passengers run function deepoceans:move/ghost_whale/s14
execute if score @s do_f matches 15 on passengers run function deepoceans:move/ghost_whale/s15
