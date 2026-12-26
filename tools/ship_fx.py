"""Random ship sizes, cannon/wake effects and sounds. Run after pirates.py (safe to run once)."""
import pathlib, re, json
F=pathlib.Path("src/data/deepoceans/function/pirates")
SIZES={1:1.0,2:1.5,3:2.0,4:2.75}
rd=lambda n:(F/f"{n}.mcfunction").read_text()
def wr(n,t):
    p=F/f"{n}.mcfunction"; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(t.rstrip()+"\n")
if "do_size" in (F/"ship.mcfunction").read_text(): raise SystemExit("already applied")
g=lambda v:f"{round(v,2):g}"
loc=lambda x,y,z,k:f"^{g(x*k)} ^{g(y*k)} ^{g(z*k)}"
def p(name,x,y,z,k,d,speed,n):
    return f"particle minecraft:{name} {loc(x,y,z,k)} {d} {speed} {n} force"
def snd(name,vol,pitch,pos="~ ~ ~"):
    return f"playsound minecraft:{name} hostile @a {pos} {vol} {pitch}"
def by_size(name,make):
    for s,k in SIZES.items(): wr(f"size/{name}{s}","\n".join(make(s,k)))
    return "\n".join(f"execute if score #size do_sid matches {s} at @s run function deepoceans:pirates/size/{name}{s}" for s in SIZES)

# pick a size, shrinking it if there is not enough open water
roll=["execute store result score @s do_size run random value 1..4"]
for s in (4,3,2):
    d=g(8*SIZES[s])
    for at in (f"^ ^-1 ^{d}",f"^ ^-1 ^-{d}",f"^{g(3*SIZES[s])} ^-1 ^",f"^-{g(3*SIZES[s])} ^-1 ^"):
        roll.append(f"execute if score @s do_size matches {s} unless block {at} minecraft:water run scoreboard players set @s do_size {s-1}")
for s,k in SIZES.items():
    c=g(4*k)
    roll.append(f"execute if score @s do_size matches {s} run data merge entity @s {{width:{g(16*k)}f,height:{g(10*k)}f,view_range:8f,transformation:{{translation:[0f,{g(k)}f,0f],scale:[{c}f,{c}f,{c}f]}}}}")
roll.append("execute if score @s do_size matches 4 run "+snd("block.bell.use",4,0.5))
wr("size/roll","\n".join(roll))
for f in (F/"spawn").glob("*.mcfunction"):
    t=f.read_text(); m="scoreboard players operation @e[tag=do_ship_new]"
    i=t.rindex(m)
    f.write_text(t[:i]+"execute as @e[type=minecraft:item_display,tag=do_ship_new] at @s run function deepoceans:pirates/size/roll\n"+t[i:])

# deck collision
place=rd("place_solid").strip().splitlines()
def solid_at(s,k):
    return [re.sub(r"\^(\S*) \^(\S*) \^(\S*)$",lambda m:loc(*[float(v or 0) for v in m.groups()],k),l).replace("..20","..32") for l in place]
wr("place_solid",by_size("place",solid_at))
t=rd("solid").rstrip()
for s,k in SIZES.items():
    t+=f"\nexecute if score #size do_sid matches {s} as @e[type=minecraft:item_display,tag=do_col] if score @s do_sid = #cur do_sid on passengers run attribute @s minecraft:scale base set {k}"
wr("solid",t)

# crew positions
for n in range(4):
    t=rd(f"hold{n}")
    m=re.search(r"tp @s \^(\S+) \^(\S+) \^(\S+) ~ 0",t)
    xyz=[float(v) for v in m.groups()]
    t=t.replace(m[0],"\n".join(f"execute if score #size do_sid matches {s} run tp @s {loc(*xyz,k)} ~ 0" for s,k in SIZES.items()))
    wr(f"hold{n}",t)

# wake, spray and sailing sounds
def wake(s,k):
    n=int(8*k)
    L=[p("splash",0,0,6,k,f"{g(.6*k)} 0.2 0.4",0.2,n*3), p("cloud",1.3,0,4,k,"0.2 0.1 0.5",0.02,s),
       p("cloud",-1.3,0,4,k,"0.2 0.1 0.5",0.02,s), p("bubble_pop",0,0.1,-7,k,f"{g(k)} 0.1 {g(1.5*k)}",0.02,n*2),
       p("fishing",0,0.1,-8,k,f"{g(k)} 0 {g(2*k)}",0.05,n), p("poof",0,0.1,-7.5,k,f"{g(.8*k)} 0.05 0.8",0.01,s*2),
       p("falling_water",1.6,0.6,0,k,f"0.1 0.2 {g(3*k)}",0,n), p("falling_water",-1.6,0.6,0,k,f"0.1 0.2 {g(3*k)}",0,n),
       p("campfire_cosy_smoke",0,3,-6,k,"0.1 0.1 0.1",0.005,1)]
    return L
moving=by_size("wake",wake)
noises=[("entity.generic.splash",0.6,0.8),("entity.boat.paddle_water",1.5,0.6),("block.wooden_door.open",0.7,0.5),
        ("block.wooden_trapdoor.close",0.6,0.5),("block.ladder.step",1,0.5),("entity.phantom.flap",0.8,0.5),
        ("item.armor.equip_leather",1.2,0.6),("block.bell.use",0.8,1.2),("entity.pillager.ambient",1.2,0.9),
        ("entity.vindicator.celebrate",1,0.8),("entity.generic.swim",1,0.6),("block.barrel.open",1,0.7)]
amb=["execute store result score #snd do_sid run random value 0..11"]
amb+=[f"execute if score #snd do_sid matches {i} run "+snd(*x) for i,x in enumerate(noises)]
wr("ambient","\n".join(amb))
wr("sailing",moving+"\nexecute store result score #roll do_sid run random value 0..24\nexecute if score #roll do_sid matches 0 at @s run function deepoceans:pirates/ambient")

# cannon fire
def blast(s,k):
    L=[]
    for x in (2,-2):
        for z in ([0] if s==1 else [-3,0,3]):
            L+=[p("explosion",x,1,z,k,"0.2 0.2 0.2",0,2), p("flame",x*1.2,1,z,k,"0.3 0.2 0.3",0.12,20),
                p("campfire_cosy_smoke",x*1.4,1.1,z,k,"0.5 0.3 0.5",0.03,8), p("large_smoke",x*1.3,1,z,k,"0.6 0.4 0.6",0.06,25),
                p("lava",x,1,z,k,"0.2 0.1 0.2",0,4)]
    L+=[snd("entity.generic.explode",g(2+s),g(1.3-.2*s)), snd("entity.firework_rocket.large_blast",g(2+s),0.5),
        snd("entity.lightning_bolt.impact",2,0.6), snd("entity.blaze.shoot",2,0.5)]
    if s>2: L.append(snd("entity.lightning_bolt.thunder",3,1.6))
    return L
boom=by_size("blast",blast)
def smoke(s,k):
    return [p("white_smoke",x,1.2,0,k,f"0.4 0.4 {g(3*k)}",0.02,3*s) for x in (2.4,-2.4)]+[p("smoke",0,1.5,0,k,f"{g(2*k)} 0.3 {g(3*k)}",0.01,4*s)]
wr("smoke",by_size("smoke",smoke)+"\nscoreboard players remove @s do_smoke 1")
P="@p[gamemode=!creative,gamemode=!spectator,distance=..40]"
fire=["scoreboard players set @s do_gun 0",f"execute unless entity {P} run return 0",
 "scoreboard players set @s do_smoke 40",boom]
for d in range(3,22,3):
    fire.append(f"execute positioned ~ ~2 ~ facing entity {P} eyes if entity @p[distance={d}..] positioned ^ ^ ^{d} run particle minecraft:large_smoke ~ ~ ~ 0.1 0.1 0.1 0.01 3 force")
fire+=[f"execute at {P} run particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force",
 f"execute at {P} run particle minecraft:splash ~ ~ ~ 1.5 0.5 1.5 0.2 80 force",
 f"execute at {P} run "+snd("entity.dragon_fireball.explode",2,0.8),
 f"execute at {P} run "+snd("block.fire.extinguish",1,0.7),
 f"damage {P} 4 minecraft:explosion"]
wr("fire","\n".join(fire))

# pirate weapons
extra={"gunner":["entity.firework_rocket.blast","block.fire.extinguish"],"marksman":["entity.firework_rocket.blast","item.crossbow.shoot"],
       "captain":["entity.firework_rocket.blast","entity.pillager.celebrate"],"sword":["entity.player.attack.sweep","item.trident.hit"]}
for role,names in extra.items():
    f=F/f"hit/{role}.mcfunction"
    if f.exists():
        fx=[snd(n,1.2,1) for n in names]
        fx.append("particle minecraft:sweep_attack ^ ^ ^1.2 0.3 0.2 0.3 0 3" if role=="sword" else "particle minecraft:white_smoke ^ ^ ^1.2 0.2 0.2 0.2 0.05 15")
        f.write_text("\n".join(fx)+"\n"+f.read_text())

# main ship tick
t=rd("ship")
t=t.replace("scoreboard players operation #cur do_sid = @s do_sid\n","scoreboard players operation #cur do_sid = @s do_sid\nexecute unless score @s do_size matches 1..4 run scoreboard players set @s do_size 1\nscoreboard players operation #size do_sid = @s do_size\n",1)
old=re.search(r"^execute at @s as @e\[tag=do_col,distance=\.\.20\].*$",t,re.M)[0]
t=t.replace(old,"\n".join(f"execute if score #size do_sid matches {s} at @s as @e[tag=do_col,distance=..32] if score @s do_sid = #cur do_sid at @s positioned ~-{g(k/2)} ~{g(k-.2)} ~-{g(k/2)} run tag @a[dx={g(k-1)},dy=1,dz={g(k-1)},gamemode=!spectator] add do_aboard" for s,k in SIZES.items()))
out=[]
for l in t.splitlines():
    if "unless block ^" in l or "if block ^ ^-1 ^7" in l:
        for s,k in SIZES.items():
            v=re.sub(r"\^(-?[\d.]+) \^-1 \^([\d.]+)|\^ \^-1 \^([\d.]+)",lambda m:f"^{g(float(m[1])*k)} ^-1 ^{g(float(m[2])*k)}" if m[1] else f"^ ^-1 ^{g(float(m[3])*k)}",l)
            v=v.replace("execute ",f"execute if score #size do_sid matches {s} ",1)
            if "pirates/move" in v:
                v=v.replace("pirates/move","pirates/move")
            out.append(v)
    else: out.append(l.replace("distance=..20","distance=..32"))
t="\n".join(out)
t=t.replace("execute if score @s do_gun matches 80..","execute if score @s do_smoke matches 1.. at @s run function deepoceans:pirates/smoke\nexecute if score @s do_gun matches 80..")
wr("ship",t)
m=rd("move").rstrip()+"\nexecute at @s run function deepoceans:pirates/sailing"
wr("move",m)
wr("sink",snd("entity.generic.explode",4,0.5)+"\n"+snd("entity.wither.break_block",3,0.5)+"\n"+snd("entity.elder_guardian.death",2,0.6)+"\nparticle minecraft:explosion_emitter ~ ~2 ~ 3 1 3 0 8 force\nparticle minecraft:campfire_signal_smoke ~ ~1 ~ 3 1 3 0.02 80 force\nparticle minecraft:bubble_pop ~ ~ ~ 5 0.5 5 0.1 300 force\n"+rd("sink"))
# scoreboards
for f in pathlib.Path("src/data").rglob("*.mcfunction"):
    t=f.read_text()
    if "scoreboard objectives add do_gun " in t:
        f.write_text(t.rstrip()+"\nscoreboard objectives add do_size dummy\nscoreboard objectives add do_smoke dummy\n"); print("objectives in",f)
