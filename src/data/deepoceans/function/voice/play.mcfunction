execute if score @s do_t matches 201.. at @s run playsound deepoceans:lev_growl hostile @a ~ ~ ~ 4 1
execute unless score @s do_t matches 201.. at @s run playsound deepoceans:lev_call hostile @a ~ ~ ~ 6 1
execute store result score @s do_voice run random value 160..360
execute if score @s do_t matches 201.. store result score @s do_voice run random value 70..130
