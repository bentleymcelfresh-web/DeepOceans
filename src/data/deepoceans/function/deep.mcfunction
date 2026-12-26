execute store result score #g do run random value 1..300
execute if score #g do matches 1 unless score #rest do matches 1.. unless entity @e[tag=do_giant,distance=..160] unless entity @a[distance=..40] if block ~6 ~ ~ water if block ~-6 ~ ~ water if block ~ ~ ~6 water if block ~ ~ ~-6 water if block ~ ~5 ~ water run function deepoceans:giant
