advancement revoke @s only deepoceans:gear/upgrade_kit_2
execute if items entity @s weapon.offhand *[minecraft:custom_data~{do_gear:"oxygen_tank",do_tier:1}] run return run function deepoceans:gear/up/oxygen_tank_2
execute if items entity @s weapon.offhand *[minecraft:custom_data~{do_gear:"dive_mask",do_tier:1}] run return run function deepoceans:gear/up/dive_mask_2
execute if items entity @s weapon.offhand *[minecraft:custom_data~{do_gear:"swimsuit",do_tier:1}] run return run function deepoceans:gear/up/swimsuit_2
execute if items entity @s weapon.offhand *[minecraft:custom_data~{do_gear:"flippers",do_tier:1}] run return run function deepoceans:gear/up/flippers_2
execute if items entity @s weapon.offhand *[minecraft:custom_data~{do_gear:"propeller",do_tier:1}] run return run function deepoceans:gear/up/propeller_2
execute if items entity @s weapon.offhand *[minecraft:custom_data~{do_gear:"sonar",do_tier:1}] run return run function deepoceans:gear/up/sonar_2
give @s minecraft:flower_banner_pattern[item_model="deepoceans:upgrade_kit_2",item_name="Reinforced Upgrade Kit (gear in off hand)",max_stack_size=1,consumable={"consume_seconds": 1.5, "animation": "bow", "has_consume_particles": false},custom_data={do_kit:2}]
title @s actionbar "Hold the previous tier of gear in your off hand"
