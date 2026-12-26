scoreboard players set #rest do 12000
function deepoceans:spawn/crown_squid
execute store result score #b do run random value 1..2
execute positioned ~3 ~ ~2 run function deepoceans:spawn/baby/crown_squid
execute if score #b do matches 2 positioned ~-3 ~ ~-2 run function deepoceans:spawn/baby/crown_squid
