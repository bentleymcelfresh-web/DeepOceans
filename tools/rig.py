"""Splits the small creatures into moving parts and writes their animations. Run once from the project root."""
import json, math, re, pathlib
D=pathlib.Path("src/data/deepoceans/function"); A=pathlib.Path("src/assets/deepoceans")
G={"fish":"anglerfish frill_shark ghostfish gulper_eel hammerhead lionfish megalodon oarfish parrot_darter reef_shark sea_serpent siren_fish sunfin swordjaw viperfish hydra",
   "whale":"ghost_whale narwhal selkie_seal","ray":"manta reef_ray void_ray","turtle":"crystal_turtle moon_turtle",
   "crab":"coral_crab trench_crab isopod","pulse":"abyss_jelly lantern_jelly moon_jelly lure_squid kraken charybdis","bob":"hippocampus sea_bunny"}
N=16
I=((1,0,0),(0,1,0),(0,0,1))
def rot(axis,a):
    c,s=math.cos(a),math.sin(a)
    return {"x":((1,0,0),(0,c,-s),(0,s,c)),"y":((c,0,s),(0,1,0),(-s,0,c)),"z":((c,-s,0),(s,c,0),(0,0,1))}[axis]
def mm(a,b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def mv(a,v): return [sum(a[i][k]*v[k] for k in range(3)) for i in range(3)]
def quat(m):
    w=math.sqrt(max(0,1+m[0][0]+m[1][1]+m[2][2]))/2
    return [(m[2][1]-m[1][2])/(4*w),(m[0][2]-m[2][0])/(4*w),(m[1][0]-m[0][1])/(4*w),w]
def fl(v): return "["+",".join(f"{x:.4f}f" for x in v)+"]"
def mid(e,i): return (e["from"][i]+e["to"][i])/2

def split(kind,els):
    lo=[min(e["from"][i] for e in els) for i in range(3)]; hi=[max(e["to"][i] for e in els) for i in range(3)]
    at=lambda i,t: lo[i]+(hi[i]-lo[i])*t
    if kind in("fish","whale"):
        a,b=at(2,.48),at(2,.74)
        return {"body":[e for e in els if mid(e,2)<a],"mid":[e for e in els if a<=mid(e,2)<b],"tail":[e for e in els if mid(e,2)>=b]},(a,b),lo,hi
    if kind in("ray","turtle","crab"):
        w={"ray":.17,"turtle":.24,"crab":.24}[kind]*(hi[0]-lo[0]); a,b=8-w,8+w
        return {"body":[e for e in els if a<=mid(e,0)<=b],"left":[e for e in els if mid(e,0)<a],"right":[e for e in els if mid(e,0)>b]},(a,b),lo,hi
    return {"body":els},(),lo,hi

def pose(kind,part,f,cut,lo,hi):
    """Returns rotation, offset (blocks, before scale) and stretch for one part."""
    t=2*math.pi*f/N
    px=lambda x=8,y=8,z=8: [-(x-8)/16,(y-8)/16,-(z-8)/16]   # model units -> display space (turned 180)
    R,o,k=I,[0,0,0],[1,1,1]
    def hinge(R,p,parent=(I,[0,0,0])):
        Rp,op=parent; Rn=mm(Rp,R); j=mv(Rp,p)
        return Rn,[j[i]+op[i]-mv(Rn,p)[i] for i in range(3)]
    cy=(lo[1]+hi[1])/2
    if kind in("fish","whale"):
        ax="y" if kind=="fish" else "x"
        body=(rot(ax,math.radians(3)*math.sin(t+1.1)),[0,0,0])
        m=hinge(rot(ax,math.radians(11)*math.sin(t)),px(y=cy,z=cut[0]),body)
        tail=hinge(rot(ax,math.radians(17)*math.sin(t-1.2)),px(y=cy,z=cut[1]),m)
        R,o={"body":body,"mid":m,"tail":tail}[part]
    elif kind in("ray","turtle","crab") and part!="body":
        side=1 if part=="left" else -1   # left of the model is +x once turned
        x=cut[0] if part=="left" else cut[1]
        if kind=="ray": R,o=hinge(rot("z",side*math.radians(22)*math.sin(t)),px(x=x,y=cy))
        if kind=="turtle": R,o=hinge(mm(rot("y",side*math.radians(14)*math.cos(t)),rot("z",side*math.radians(16)*math.sin(t))),px(x=x,y=cy))
        if kind=="crab": R,o=hinge(rot("z",math.radians(8)*math.sin(2*t+(0 if side>0 else math.pi))),px(x=x,y=hi[1]*.5+lo[1]*.5))
    elif kind=="ray": o=[0,-.04*math.sin(t),0]
    elif kind=="turtle": o=[0,.03*math.sin(t-1),0]
    elif kind=="pulse":
        s=math.sin(t+.5*math.sin(t))   # quick squeeze, slow relax
        k=[1-.09*s,1+.11*s,1-.09*s]; o=[0,.08*math.sin(t-1.3),0]
    elif kind=="bob":
        R=mm(rot("z",math.radians(4)*math.sin(t)),rot("x",math.radians(5)*math.sin(t-1.5))); o=[0,.07*math.sin(t),0]
    return R,o,k

def passenger(text):
    i=text.index('{id:"minecraft:item_display"'); d=0
    for j in range(i,len(text)):
        d+={"{":1,"}":-1}.get(text[j],0)
        if d==0: return text[i:j+1]

tick=[]; count=0
for kind,names in G.items():
    for n in names.split():
        base=passenger((D/f"spawn/{n}.mcfunction").read_text())
        tr=[float(x.strip("fd ")) for x in re.search(r"translation:\[([^\]]+)\]",base)[1].split(",")]
        sc=[float(x.strip("fd ")) for x in re.search(r"scale:\[([^\]]+)\]",base)[1].split(",")]
        model=json.loads((A/f"models/item/{n}.json").read_text())
        parts,cut,lo,hi=split(kind,model["elements"])
        parts={p:e for p,e in parts.items() if e}
        rig=[f"execute on passengers run kill @s[tag=do_model]"]
        for p,els in parts.items():
            mn=f"{n}_{p}"
            (A/f"models/item/{mn}.json").write_text(json.dumps({**model,"elements":els},separators=(",",":")))
            (A/f"items/{mn}.json").write_text(json.dumps({"model":{"type":"minecraft:model","model":f"deepoceans:item/{mn}"}}))
            nbt=base[base.index("{",0):].replace('id:"minecraft:item_display",',"",1).replace(f'"deepoceans:{n}"',f'"deepoceans:{mn}"')
            nbt=re.sub(r"Tags:\[([^\]]*)\]",lambda m:f'Tags:[{m[1]},"do_new","do_p_{p}"]',nbt,count=1)
            rig+=[f"summon minecraft:item_display ~ ~ ~ {nbt}","ride @e[type=minecraft:item_display,tag=do_new,limit=1,sort=nearest] mount @s",
                  "execute on passengers run tag @s remove do_new"]
        rig.append("tag @s add do_rigged")
        (D/"rig").mkdir(exist_ok=True); (D/f"rig/{n}.mcfunction").write_text("\n".join(rig)+"\n")
        (D/f"move/{n}").mkdir(parents=True,exist_ok=True)
        disp=[]
        for f in range(N):
            lines=[]
            for p in parts:
                R,o,k=pose(kind,p,f,cut,lo,hi); s=[sc[i]*k[i] for i in range(3)]
                T=[tr[i]+o[i]*s[i] for i in range(3)]
                lines.append(f"execute if entity @s[tag=do_p_{p}] run data merge entity @s {{start_interpolation:0,interpolation_duration:3,transformation:{{translation:{fl(T)},left_rotation:{fl(quat(R))},scale:{fl(s)},right_rotation:[0f,0f,0f,1f]}}}}")
            (D/f"move/{n}/s{f}.mcfunction").write_text("\n".join(lines)+"\n")
            disp.append(f"execute if score @s do_f matches {f} on passengers run function deepoceans:move/{n}/s{f}")
        # each creature gets its own starting point so a school does not move in lockstep
        (D/f"move/{n}.mcfunction").write_text("\n".join(["execute unless score @s do_off matches 0.. store result score @s do_off run random value 0..15",
            "scoreboard players operation @s do_f = #f do","scoreboard players operation @s do_f += @s do_off","scoreboard players operation @s do_f %= #16 do"]+disp)+"\n")
        tick+=[f"execute as @e[tag=do_{n},tag=!do_rigged] at @s run function deepoceans:rig/{n}",
               f"execute if score #t do matches 0 as @e[tag=do_{n}] run function deepoceans:move/{n}"]
        count+=1
        print(n,kind,{p:len(e) for p,e in parts.items()})
with (D/"tick.mcfunction").open("a") as f: f.write("\n".join(tick)+"\n")
with (D/"load.mcfunction").open("a") as f: f.write("scoreboard objectives add do_f dummy\nscoreboard objectives add do_off dummy\nscoreboard players set #16 do 16\n")
print(count)
