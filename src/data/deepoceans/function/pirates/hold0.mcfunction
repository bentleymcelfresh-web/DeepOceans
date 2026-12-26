execute if score #size do_sid matches 1 run tp @s ^0 ^2.2 ^-4.8 ~ 0
execute if score #size do_sid matches 2 run tp @s ^0 ^3.3 ^-7.2 ~ 0
execute if score #size do_sid matches 3 run tp @s ^0 ^4.4 ^-9.6 ~ 0
execute if score #size do_sid matches 4 run tp @s ^0 ^6.05 ^-13.2 ~ 0
scoreboard players add #alive do_sid 1
function deepoceans:pirates/act/captain
