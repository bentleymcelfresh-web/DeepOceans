execute store result score @s do_size run random value 1..4
execute if score @s do_size matches 4 unless block ^ ^-1 ^22 minecraft:water run scoreboard players set @s do_size 3
execute if score @s do_size matches 4 unless block ^ ^-1 ^-22 minecraft:water run scoreboard players set @s do_size 3
execute if score @s do_size matches 4 unless block ^8.25 ^-1 ^ minecraft:water run scoreboard players set @s do_size 3
execute if score @s do_size matches 4 unless block ^-8.25 ^-1 ^ minecraft:water run scoreboard players set @s do_size 3
execute if score @s do_size matches 3 unless block ^ ^-1 ^16 minecraft:water run scoreboard players set @s do_size 2
execute if score @s do_size matches 3 unless block ^ ^-1 ^-16 minecraft:water run scoreboard players set @s do_size 2
execute if score @s do_size matches 3 unless block ^6 ^-1 ^ minecraft:water run scoreboard players set @s do_size 2
execute if score @s do_size matches 3 unless block ^-6 ^-1 ^ minecraft:water run scoreboard players set @s do_size 2
execute if score @s do_size matches 2 unless block ^ ^-1 ^12 minecraft:water run scoreboard players set @s do_size 1
execute if score @s do_size matches 2 unless block ^ ^-1 ^-12 minecraft:water run scoreboard players set @s do_size 1
execute if score @s do_size matches 2 unless block ^4.5 ^-1 ^ minecraft:water run scoreboard players set @s do_size 1
execute if score @s do_size matches 2 unless block ^-4.5 ^-1 ^ minecraft:water run scoreboard players set @s do_size 1
execute if score @s do_size matches 1 run data merge entity @s {width:16f,height:10f,view_range:8f,transformation:{translation:[0f,1f,0f],scale:[4f,4f,4f]}}
execute if score @s do_size matches 2 run data merge entity @s {width:24f,height:15f,view_range:8f,transformation:{translation:[0f,1.5f,0f],scale:[6f,6f,6f]}}
execute if score @s do_size matches 3 run data merge entity @s {width:32f,height:20f,view_range:8f,transformation:{translation:[0f,2f,0f],scale:[8f,8f,8f]}}
execute if score @s do_size matches 4 run data merge entity @s {width:44f,height:27.5f,view_range:8f,transformation:{translation:[0f,2.75f,0f],scale:[11f,11f,11f]}}
execute if score @s do_size matches 4 run playsound minecraft:block.bell.use hostile @a ~ ~ ~ 4 0.5
