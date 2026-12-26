scoreboard players operation #cur do_id = @s do_id
execute on passengers if entity @s[tag=do_s0] run tag @s add do_prev
execute as @e[tag=do_link,scores={do_i=1}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"1.08"}
execute as @e[tag=do_link,scores={do_i=2}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"1.79"}
execute as @e[tag=do_link,scores={do_i=3}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"1.69"}
execute as @e[tag=do_link,scores={do_i=4}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"1.59"}
execute as @e[tag=do_link,scores={do_i=5}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"1.49"}
execute as @e[tag=do_link,scores={do_i=6}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"1.39"}
execute as @e[tag=do_link,scores={do_i=7}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"1.29"}
execute as @e[tag=do_link,scores={do_i=8}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"1.19"}
execute as @e[tag=do_link,scores={do_i=9}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"1.09"}
execute as @e[tag=do_link,scores={do_i=10}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"0.99"}
execute as @e[tag=do_link,scores={do_i=11}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"0.89"}
execute as @e[tag=do_link,scores={do_i=12}] if score @s do_id = #cur do_id run function deepoceans:tail/step {d:"0.79"}
tag @e[tag=do_prev] remove do_prev
