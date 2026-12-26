execute store result score #snd do_sid run random value 0..11
execute if score #snd do_sid matches 0 run playsound minecraft:entity.generic.splash hostile @a ~ ~ ~ 0.6 0.8
execute if score #snd do_sid matches 1 run playsound minecraft:entity.boat.paddle_water hostile @a ~ ~ ~ 1.5 0.6
execute if score #snd do_sid matches 2 run playsound minecraft:block.wooden_door.open hostile @a ~ ~ ~ 0.7 0.5
execute if score #snd do_sid matches 3 run playsound minecraft:block.wooden_trapdoor.close hostile @a ~ ~ ~ 0.6 0.5
execute if score #snd do_sid matches 4 run playsound minecraft:block.ladder.step hostile @a ~ ~ ~ 1 0.5
execute if score #snd do_sid matches 5 run playsound minecraft:entity.phantom.flap hostile @a ~ ~ ~ 0.8 0.5
execute if score #snd do_sid matches 6 run playsound minecraft:item.armor.equip_leather hostile @a ~ ~ ~ 1.2 0.6
execute if score #snd do_sid matches 7 run playsound minecraft:block.bell.use hostile @a ~ ~ ~ 0.8 1.2
execute if score #snd do_sid matches 8 run playsound minecraft:entity.pillager.ambient hostile @a ~ ~ ~ 1.2 0.9
execute if score #snd do_sid matches 9 run playsound minecraft:entity.vindicator.celebrate hostile @a ~ ~ ~ 1 0.8
execute if score #snd do_sid matches 10 run playsound minecraft:entity.generic.swim hostile @a ~ ~ ~ 1 0.6
execute if score #snd do_sid matches 11 run playsound minecraft:block.barrel.open hostile @a ~ ~ ~ 1 0.7
