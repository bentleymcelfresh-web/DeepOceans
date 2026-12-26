execute at @s if entity @e[tag=do_giant,distance=10..64] run function deepoceans:swim/to_parent
execute at @s unless entity @e[tag=do_giant,distance=..64] run function deepoceans:swim/level
function deepoceans:swim/avoid
execute at @s if entity @e[tag=do_giant,distance=10..64] run execute if block ^ ^ ^4 water run tp @s ^ ^ ^0.1
execute at @s unless entity @e[tag=do_giant,distance=10..64] run execute if block ^ ^ ^4 water run tp @s ^ ^ ^0.03
