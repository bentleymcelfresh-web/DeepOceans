scoreboard players remove @s[scores={do_voice=1..}] do_voice 1
execute unless score @s do_voice matches 1.. run function deepoceans:voice/play
