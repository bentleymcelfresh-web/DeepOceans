execute if score #size do_sid matches 1 run tp @s ^-0.9 ^1 ^1.4 ~ 0
execute if score #size do_sid matches 2 run tp @s ^-1.35 ^1.5 ^2.1 ~ 0
execute if score #size do_sid matches 3 run tp @s ^-1.8 ^2 ^2.8 ~ 0
execute if score #size do_sid matches 4 run tp @s ^-2.48 ^2.75 ^3.85 ~ 0
scoreboard players add #alive do_sid 1
function deepoceans:pirates/act/marksman
