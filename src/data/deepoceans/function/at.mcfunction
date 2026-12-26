$execute positioned ~$(x) $(y) ~$(z) if biome ~ ~ ~ #minecraft:is_ocean if block ~ ~ ~ minecraft:water if block ~ ~2 ~ minecraft:water unless entity @a[distance=..16] run function deepoceans:pick
