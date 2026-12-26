execute if entity @e[tag=do_ship,distance=..110] run return 0
execute store result score #n do_sid if entity @e[tag=do_ship]
execute if score #n do_sid matches 2.. run return 0
execute store result score #dir do_sid run random value 0..7
execute if score #dir do_sid matches 0 positioned ~48 ~ ~0 positioned over world_surface align y run function deepoceans:pirates/place
execute if score #dir do_sid matches 1 positioned ~34 ~ ~34 positioned over world_surface align y run function deepoceans:pirates/place
execute if score #dir do_sid matches 2 positioned ~0 ~ ~48 positioned over world_surface align y run function deepoceans:pirates/place
execute if score #dir do_sid matches 3 positioned ~-34 ~ ~34 positioned over world_surface align y run function deepoceans:pirates/place
execute if score #dir do_sid matches 4 positioned ~-48 ~ ~0 positioned over world_surface align y run function deepoceans:pirates/place
execute if score #dir do_sid matches 5 positioned ~-34 ~ ~-34 positioned over world_surface align y run function deepoceans:pirates/place
execute if score #dir do_sid matches 6 positioned ~0 ~ ~-48 positioned over world_surface align y run function deepoceans:pirates/place
execute if score #dir do_sid matches 7 positioned ~34 ~ ~-34 positioned over world_surface align y run function deepoceans:pirates/place
