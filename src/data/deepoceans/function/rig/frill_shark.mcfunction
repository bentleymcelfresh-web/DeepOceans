execute on passengers run kill @s[tag=do_model]
summon minecraft:item_display ~ ~ ~ {Tags:["do_model","do_new","do_p_body"],item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"deepoceans:frill_shark_body"}},transformation:{translation:[0f,-0.4f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.0f,2.0f,2.0f],right_rotation:[0f,0f,0f,1f]}}
ride @e[type=minecraft:item_display,tag=do_new,limit=1,sort=nearest] mount @s
execute on passengers run tag @s remove do_new
summon minecraft:item_display ~ ~ ~ {Tags:["do_model","do_new","do_p_mid"],item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"deepoceans:frill_shark_mid"}},transformation:{translation:[0f,-0.4f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.0f,2.0f,2.0f],right_rotation:[0f,0f,0f,1f]}}
ride @e[type=minecraft:item_display,tag=do_new,limit=1,sort=nearest] mount @s
execute on passengers run tag @s remove do_new
summon minecraft:item_display ~ ~ ~ {Tags:["do_model","do_new","do_p_tail"],item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"deepoceans:frill_shark_tail"}},transformation:{translation:[0f,-0.4f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.0f,2.0f,2.0f],right_rotation:[0f,0f,0f,1f]}}
ride @e[type=minecraft:item_display,tag=do_new,limit=1,sort=nearest] mount @s
execute on passengers run tag @s remove do_new
tag @s add do_rigged
