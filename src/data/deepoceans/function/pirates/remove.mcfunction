scoreboard players operation #cur do_sid = @s do_sid
execute as @e[tag=do_pirate] if score @s do_sid = #cur do_sid run tp @s ~ -200 ~
function deepoceans:pirates/unsolid
kill @s
