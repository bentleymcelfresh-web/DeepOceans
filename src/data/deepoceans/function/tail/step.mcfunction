$execute at @e[tag=do_prev,limit=1] facing entity @s feet run tp @s ^ ^ ^$(d) facing entity @e[tag=do_prev,limit=1] feet
tag @e[tag=do_prev] remove do_prev
tag @s add do_prev
tag @s remove do_orphan
