execute store result score #kind do_sid run random value 0..4
execute if score #kind do_sid matches 0 run function deepoceans:pirates/spawn/blackbeard
execute if score #kind do_sid matches 1 run function deepoceans:pirates/spawn/scarlet
execute if score #kind do_sid matches 2 run function deepoceans:pirates/spawn/ghost
execute if score #kind do_sid matches 3 run function deepoceans:pirates/spawn/gold
execute if score #kind do_sid matches 4 run function deepoceans:pirates/spawn/rover
