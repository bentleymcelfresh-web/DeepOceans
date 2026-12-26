execute if score #size do_sid matches 1 at @s run function deepoceans:pirates/size/wake1
execute if score #size do_sid matches 2 at @s run function deepoceans:pirates/size/wake2
execute if score #size do_sid matches 3 at @s run function deepoceans:pirates/size/wake3
execute if score #size do_sid matches 4 at @s run function deepoceans:pirates/size/wake4
execute store result score #roll do_sid run random value 0..24
execute if score #roll do_sid matches 0 at @s run function deepoceans:pirates/ambient
