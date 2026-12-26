"""Ship-versus-ship battles. Run after ship_fx.py (once)."""
import pathlib
F=pathlib.Path("src/data/deepoceans/function/pirates")
def rd(n): return (F/f"{n}.mcfunction").read_text()
def wr(n,L):
    p=F/f"{n}.mcfunction"; p.parent.mkdir(parents=True,exist_ok=True); p.write_text("\n".join(L).rstrip()+"\n")
if (F/"battle").exists(): raise SystemExit("already applied")
foe="@e[type=minecraft:item_display,tag=do_ship,tag=!do_me,distance=..{},limit=1,sort=nearest]"
E=foe.format(64)
snd=lambda n,v,p: f"playsound minecraft:{n} hostile @a ~ ~ ~ {v} {p}"
wr("battle/tick",[
 "execute unless score @s do_war matches 0.. run scoreboard players set @s do_war 30",
 "scoreboard players add @s do_war 1",
 # steer toward a far enemy, away from a very close one
 f"execute unless entity @a[tag=do_aboard] unless entity {foe.format(28)} positioned ^100 ^ ^ if entity {foe.format(100)} at @s run rotate @s ~-2 0",
 f"execute unless entity @a[tag=do_aboard] at @s unless entity {foe.format(28)} positioned ^-100 ^ ^ if entity {foe.format(100)} at @s run rotate @s ~2 0",
 f"execute unless entity @a[tag=do_aboard] at @s if entity {foe.format(18)} positioned ^100 ^ ^ if entity {foe.format(100)} at @s run rotate @s ~3 0",
 "execute if score @s do_war matches 60.. at @s run function deepoceans:pirates/battle/fire"])
fire=["scoreboard players set @s do_war 0","scoreboard players set @s do_smoke 40",
 snd("entity.pillager.celebrate",3,0.8),snd("block.bell.use",3,0.7)]
fire+=[f"execute if score #size do_sid matches {s} run function deepoceans:pirates/size/blast{s}" for s in range(1,5)]
for d in range(4,61,4):
    h=round(2+6*(1-((d-32)/32)**2),1)
    fire.append(f"execute facing entity {E} feet rotated ~ 0 if entity {foe.format(64).replace('..64',f'{d}..64')} positioned ^ ^{h} ^{d} run particle minecraft:large_smoke ~ ~ ~ 0.15 0.15 0.15 0.01 4 force")
fire+=["execute store result score #hit do_sid run random value 0..3",
 f"execute if score #hit do_sid matches 1.. as {E} at @s run function deepoceans:pirates/battle/hit",
 f"execute if score #hit do_sid matches 0 at {E} positioned ~6 ~ ~6 run function deepoceans:pirates/battle/miss"]
wr("battle/fire",fire)
wr("battle/hit",["scoreboard players remove @s do_hp 1","scoreboard players set @s do_smoke 60",
 "particle minecraft:explosion_emitter ~ ~3 ~ 1 1 1 0 2 force","particle minecraft:flame ~ ~3 ~ 2 1 2 0.15 80 force",
 "particle minecraft:campfire_cosy_smoke ~ ~3 ~ 2 1 2 0.04 30 force",
 snd("entity.generic.explode",4,0.8),snd("entity.zombie.break_wooden_door",3,0.6),snd("entity.pillager.hurt",2,0.8)])
wr("battle/miss",["particle minecraft:splash ~ ~ ~ 1 1.5 1 0.2 250 force","particle minecraft:cloud ~ ~1 ~ 0.5 1.5 0.5 0.05 30 force",snd("entity.generic.splash",4,0.5)])
# lost battle: clear the crew, then sink
wr("battle/lose",["execute as @e[type=minecraft:pillager,tag=do_pirate] if score @s do_sid = #cur do_sid run tp @s ~ -200 ~","function deepoceans:pirates/sink"])
t=rd("ship").splitlines()
i=next(n for n,l in enumerate(t) if "do_gun matches 80.." in l)
t[i:i]=["execute unless score @s do_hp matches -99.. store result score @s do_hp run scoreboard players get @s do_size",
 "execute unless score @s do_hpset matches 1 run scoreboard players operation @s do_hp *= #three do_sid",
 "execute unless score @s do_hpset matches 1 run scoreboard players add @s do_hp 4",
 "scoreboard players set @s do_hpset 1",
 "tag @s add do_me",
 f"execute at @s if entity {E} run function deepoceans:pirates/battle/tick",
 "tag @s remove do_me",
 "execute if score @s do_hp matches ..0 at @s run return run function deepoceans:pirates/battle/lose"]
wr("ship",t)
# now and then, bring a rival into the area
wr("rival",["execute store result score #n do_sid if entity @e[type=minecraft:item_display,tag=do_ship]",
 "execute unless score #n do_sid matches 1 run return 0",
 "execute store result score #r do_sid run random value 0..3",
 "execute unless score #r do_sid matches 0 run return 0",
 "execute as @e[type=minecraft:item_display,tag=do_ship,limit=1] at @s positioned ^40 ^ ^ positioned over world_surface align y run function deepoceans:pirates/place",
 ])
wr("slow",rd("slow").rstrip().splitlines()+["function deepoceans:pirates/rival"])
l=pathlib.Path("src/data/deepoceans/function/load.mcfunction")
l.write_text(l.read_text().rstrip()+"\nscoreboard objectives add do_war dummy\nscoreboard objectives add do_hp dummy\nscoreboard objectives add do_hpset dummy\nscoreboard players set #three do_sid 3\n")
