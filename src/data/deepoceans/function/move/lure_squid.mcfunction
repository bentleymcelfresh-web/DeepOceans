execute unless score @s do_off matches 0.. store result score @s do_off run random value 0..15
scoreboard players operation @s do_f = #f do
scoreboard players operation @s do_f += @s do_off
scoreboard players operation @s do_f %= #16 do
execute if score @s do_f matches 0 on passengers run function deepoceans:move/lure_squid/s0
execute if score @s do_f matches 1 on passengers run function deepoceans:move/lure_squid/s1
execute if score @s do_f matches 2 on passengers run function deepoceans:move/lure_squid/s2
execute if score @s do_f matches 3 on passengers run function deepoceans:move/lure_squid/s3
execute if score @s do_f matches 4 on passengers run function deepoceans:move/lure_squid/s4
execute if score @s do_f matches 5 on passengers run function deepoceans:move/lure_squid/s5
execute if score @s do_f matches 6 on passengers run function deepoceans:move/lure_squid/s6
execute if score @s do_f matches 7 on passengers run function deepoceans:move/lure_squid/s7
execute if score @s do_f matches 8 on passengers run function deepoceans:move/lure_squid/s8
execute if score @s do_f matches 9 on passengers run function deepoceans:move/lure_squid/s9
execute if score @s do_f matches 10 on passengers run function deepoceans:move/lure_squid/s10
execute if score @s do_f matches 11 on passengers run function deepoceans:move/lure_squid/s11
execute if score @s do_f matches 12 on passengers run function deepoceans:move/lure_squid/s12
execute if score @s do_f matches 13 on passengers run function deepoceans:move/lure_squid/s13
execute if score @s do_f matches 14 on passengers run function deepoceans:move/lure_squid/s14
execute if score @s do_f matches 15 on passengers run function deepoceans:move/lure_squid/s15
