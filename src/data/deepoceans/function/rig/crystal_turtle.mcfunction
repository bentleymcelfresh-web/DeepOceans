execute on passengers run kill @s[tag=do_model]
summon minecraft:item_display ~ ~ ~ {Tags:["do_model","do_new","do_p_body"],item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"deepoceans:crystal_turtle_body"}},transformation:{translation:[0f,-0.3f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.4f,2.4f,2.4f],right_rotation:[0f,0f,0f,1f]}}
ride @e[type=minecraft:item_display,tag=do_new,limit=1,sort=nearest] mount @s
execute on passengers run tag @s remove do_new
summon minecraft:item_display ~ ~ ~ {Tags:["do_model","do_new","do_p_left"],item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"deepoceans:crystal_turtle_left"}},transformation:{translation:[0f,-0.3f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.4f,2.4f,2.4f],right_rotation:[0f,0f,0f,1f]}}
ride @e[type=minecraft:item_display,tag=do_new,limit=1,sort=nearest] mount @s
execute on passengers run tag @s remove do_new
summon minecraft:item_display ~ ~ ~ {Tags:["do_model","do_new","do_p_right"],item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"deepoceans:crystal_turtle_right"}},transformation:{translation:[0f,-0.3f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.4f,2.4f,2.4f],right_rotation:[0f,0f,0f,1f]}}
ride @e[type=minecraft:item_display,tag=do_new,limit=1,sort=nearest] mount @s
execute on passengers run tag @s remove do_new
tag @s add do_rigged
