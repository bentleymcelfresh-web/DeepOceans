execute unless score @s do_off matches 0.. store result score @s do_off run random value 0..15
scoreboard players operation @s do_f = #f do
scoreboard players operation @s do_f += @s do_off
scoreboard players operation @s do_f %= #16 do
execute if score @s do_f matches 0 on passengers run function deepoceans:move/manta/s0
execute if score @s do_f matches 1 on passengers run function deepoceans:move/manta/s1
execute if score @s do_f matches 2 on passengers run function deepoceans:move/manta/s2
execute if score @s do_f matches 3 on passengers run function deepoceans:move/manta/s3
execute if score @s do_f matches 4 on passengers run function deepoceans:move/manta/s4
execute if score @s do_f matches 5 on passengers run function deepoceans:move/manta/s5
execute if score @s do_f matches 6 on passengers run function deepoceans:move/manta/s6
execute if score @s do_f matches 7 on passengers run function deepoceans:move/manta/s7
execute if score @s do_f matches 8 on passengers run function deepoceans:move/manta/s8
execute if score @s do_f matches 9 on passengers run function deepoceans:move/manta/s9
execute if score @s do_f matches 10 on passengers run function deepoceans:move/manta/s10
execute if score @s do_f matches 11 on passengers run function deepoceans:move/manta/s11
execute if score @s do_f matches 12 on passengers run function deepoceans:move/manta/s12
execute if score @s do_f matches 13 on passengers run function deepoceans:move/manta/s13
execute if score @s do_f matches 14 on passengers run function deepoceans:move/manta/s14
execute if score @s do_f matches 15 on passengers run function deepoceans:move/manta/s15
