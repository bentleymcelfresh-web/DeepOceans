scoreboard players remove @s[scores={do_turn_t=1..}] do_turn_t 1
execute unless score @s do_turn_t matches 1.. run function deepoceans:swim/pick
execute if score @s do_turn matches 1 at @s run rotate @s ~-0.5 ~
execute if score @s do_turn matches 3 at @s run rotate @s ~0.5 ~
function deepoceans:swim/level
function deepoceans:swim/avoid
execute at @s if block ^ ^ ^4 water run tp @s ^ ^ ^0.06
