execute at @s positioned ^ ^ ^39 facing entity @e[tag=do_giant,sort=nearest,limit=1] feet positioned ^ ^ ^1 run rotate @s facing ~ ~ ~
execute at @s positioned ^ ^ ^-30 if entity @e[tag=do_giant,sort=nearest,limit=1,distance=..30] run rotate @s ~1.5 ~
