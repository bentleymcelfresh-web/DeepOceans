"""3D models for the diving gear, spinning propeller, motor sound and a preview picture."""
import json, math, random, pathlib, subprocess, wave, struct
from PIL import Image, ImageDraw, ImageFont
A=pathlib.Path("src/assets/deepoceans"); D=pathlib.Path("src/data/deepoceans"); random.seed(4)
def put(p,x): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(x))
TC={1:(186,112,66),2:(222,172,48),3:(48,176,196)}
def palette(t):
    return {"main":TC[t],"steel":(150,158,170),"dark":(44,48,60),"black":(24,26,32),"glass":(130,210,240),"red":(200,52,44),"white":(225,230,235),"glow":(110,250,230)}
KEYS=list(palette(1))
def texture(t):
    im=Image.new("RGBA",(64,64))
    for n,k in enumerate(KEYS):
        c=palette(t)[k]
        for x in range(16):
            for y in range(16):
                f=1.22-.028*x-.012*y+random.uniform(-.05,.05)
                if x in(0,15) or y in(0,15): f*=.82
                im.putpixel((n%4*16+x,n//4*16+y),tuple(min(255,int(v*f)) for v in c)+(255,))
    p=A/f"textures/item/gear_{t}.png"; p.parent.mkdir(parents=True,exist_ok=True); im.save(p); return im
def box(a,b,col,rot=None):
    n=KEYS.index(col); u,v=n%4*4,n//4*4
    e={"from":list(a),"to":list(b),"faces":{f:{"uv":[u,v,u+4,v+4],"texture":"#t"} for f in("north","south","east","west","up","down")}}
    if rot: e["rotation"]={"axis":rot[0],"angle":rot[1],"origin":list(rot[2])}
    return e
def cyl(cx,cz,r,y0,y1,col):   # rounded upright tube
    k=r*.7
    return [box((cx-r,y0,cz-k),(cx+r,y1,cz+k),col),box((cx-k,y0+.02,cz-r),(cx+k,y1-.02,cz+r),col)]
def model(g,phase=0):
    e=[]
    if g=="oxygen_tank":
        for x in(5,11):
            e+=cyl(x,8,2.6,1,11,"main")+cyl(x,8,2,11,12,"main")+cyl(x,8,1,12,13.4,"steel")+[box((x-1.4,13.4,7),(x+1.4,14.4,9),"black")]
        e+=[box((2,3,5),(14,4.2,11),"dark"),box((2,8,5),(14,9.2,11),"dark"),box((6,13.6,7.4),(10,14.2,8.6),"black"),box((7,11,10),(9,13,11),"white")]
    elif g=="dive_mask":
        e=[box((1,5,6),(15,12,8),"main"),box((2,6,5.4),(7.4,11,6),"glass"),box((8.6,6,5.4),(14,11,6),"glass"),box((6.5,3.6,5.6),(9.5,6,8),"dark"),
           box((1,7.5,8),(2,9.5,14),"black"),box((14,7.5,8),(15,9.5,14),"black"),box((1,7.5,13),(15,9.5,14),"black"),
           box((15,6,9),(16.4,15,10.4),"steel"),box((15,15,9),(16.4,16,10.4),"red"),box((13,4,8),(16.4,6,10),"dark")]
    elif g=="swimsuit":
        e=[box((4,7,6),(12,14,10),"dark"),box((5,14,6),(6.6,16,10),"dark"),box((9.4,14,6),(11,16,10),"dark"),box((4,0,6),(7.6,7,10),"dark"),box((8.4,0,6),(12,7,10),"dark"),
           box((7.6,8,5.7),(8.4,14,6),"steel"),box((3.8,7,5.8),(12.2,8.2,10.2),"main"),box((3.9,1,6),(4.4,6,10),"main"),box((11.6,1,6),(12.1,6,10),"main")]
    elif g=="flippers":
        for x in(1,9):
            e+=[box((x+1,0,11),(x+5,4,16),"dark"),box((x+1.5,.5,7),(x+4.5,2,11),"main"),box((x+.5,.5,3),(x+5.5,1.6,7),"main"),box((x-.3,.5,-2),(x+6.3,1.2,3),"main"),
                box((x+.6,1.2,-1),(x+1.4,1.8,8),"black"),box((x+4.6,1.2,-1),(x+5.4,1.8,8),"black")]
    elif g=="propeller":
        e=[box((5,5,5),(11,11,14),"main"),box((5.6,4.4,5.5),(10.4,11.6,13.5),"main"),box((4.4,5.6,5.5),(11.6,10.4,13.5),"main"),
           box((6,6,14),(10,10,16),"steel"),box((7,7,3),(9,9,5),"steel"),box((6.8,6.8,1),(9.2,9.2,3),"red"),
           box((7,1,9),(9,5,11),"black"),box((5,0,9),(11,1.6,11),"black"),box((7,11.6,8),(9,12.6,10),"glow")]
        # guard ring
        e+=[box((-.5,15,1),(16.5,16,4),"dark"),box((-.5,0,1),(16.5,1,4),"dark"),box((-.5,1,1),(.5,15,4),"dark"),box((15.5,1,1),(16.5,15,4),"dark")]
        r=("z",phase,(8,8,2))
        e+=[box((7,9,1.6),(9,14.6,2.4),"white",r),box((7,1.4,1.6),(9,7,2.4),"white",r),box((9,7,1.6),(14.6,9,2.4),"white",r),box((1.4,7,1.6),(7,9,2.4),"white",r)]
    elif g=="sonar":
        e=cyl(8,8,5,4,7,"dark")+cyl(8,8,4,7,8,"main")+cyl(8,8,2.6,8,8.6,"black")+cyl(8,8,1,8.6,9.6,"glow")+[box((6.5,-2,6.5),(9.5,4,9.5),"black"),box((12,8,8),(13,15,9),"steel"),box((11.6,15,7.6),(13.4,16.6,9.4),"red")]
    else:
        e=[box((2,2,5),(14,11,11),"dark"),box((2.2,11,5.2),(13.8,13,10.8),"main"),box((5,13,7),(11,15,9),"black"),box((7,3,4.6),(9,10,5),"glow"),box((4.5,5.5,4.6),(11.5,7.5,5),"glow")]
    return e
HAND={"rotation":[0,0,0],"translation":[0,1,0],"scale":[.6,.6,.6]}
DISP={"gui":{"rotation":[30,225,0],"scale":[.65,.65,.65]},"ground":{"translation":[0,3,0],"scale":[.4,.4,.4]},"fixed":{"scale":[.6,.6,.6]},
      "thirdperson_righthand":HAND,"thirdperson_lefthand":HAND,
      "firstperson_righthand":{"rotation":[0,8,0],"translation":[1,2,0],"scale":[.55,.55,.55]},"firstperson_lefthand":{"rotation":[0,8,0],"translation":[1,2,0],"scale":[.55,.55,.55]}}
TITLES={"oxygen_tank":"Oxygen Tank","dive_mask":"Dive Mask","swimsuit":"Swim Suit","flippers":"Flippers","propeller":"Propeller Motor","sonar":"Sonar Pinger"}
def write(name,g,t,phase=0):
    put(A/f"models/item/{name}.json",{"textures":{"t":f"deepoceans:item/gear_{t}","particle":f"deepoceans:item/gear_{t}"},"elements":model(g,phase),"display":DISP})
def ref(n): return {"type":"minecraft:model","model":f"deepoceans:item/{n}"}
tex={t:texture(t) for t in(1,2,3)}
for t in(1,2,3):
    for g in TITLES: write(f"{g}_{t}",g,t)
    names=[f"propeller_{t}"]
    for i,ph in enumerate((22.5,45,-22.5),1): write(f"propeller_{t}_spin{i}","propeller",t,ph); names.append(f"propeller_{t}_spin{i}")
    put(A/f"items/propeller_{t}.json",{"model":{"type":"minecraft:condition","property":"minecraft:using_item","on_false":ref(names[0]),
        "on_true":{"type":"minecraft:range_dispatch","property":"minecraft:use_cycle","period":4,"entries":[{"threshold":i,"model":ref(n)} for i,n in enumerate(names)],"fallback":ref(names[0])}}})
    f=D/f"function/gear/propeller_{t}.mcfunction"
    with f.open("a") as o: o.write("execute store result score @s do_ping run time query gametime\nscoreboard players operation @s do_ping %= #8 do\n"
        f"execute if score @s do_ping matches 0 at @s run playsound deepoceans:motor player @a ~ ~ ~ 0.8 {[1,1.15,1.3][t-1]}\n")
for t in(2,3): write(f"upgrade_kit_{t}","kit",t)
with (D/"function/load.mcfunction").open("a") as o: o.write("scoreboard players set #8 do 8\n")
# motor hum: low engine tone with a blade chop
sr=44100; n=int(sr*.5)
with wave.open("/tmp/m.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); low=0; out=b""
    for i in range(n):
        s=i/sr; low+=.08*(random.uniform(-1,1)-low)
        v=(.45*math.sin(2*math.pi*90*s)+.2*math.sin(2*math.pi*180*s)+.1*math.sin(2*math.pi*270*s)+.9*low)*(.7+.3*math.sin(2*math.pi*24*s))
        v*=min(1,i/2000,(n-i)/4000)
        out+=struct.pack("<h",int(max(-1,min(1,v*.7))*30000))
    w.writeframes(out)
(A/"sounds").mkdir(exist_ok=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","/tmp/m.wav","-c:a","libvorbis",str(A/"sounds/motor.ogg")],check=True)
s=json.loads((A/"sounds.json").read_text()); s["motor"]={"sounds":["deepoceans:motor"],"subtitle":"Propeller whirs"}; (A/"sounds.json").write_text(json.dumps(s,indent=1))
# preview picture, drawn from the real model files
def rz(p,a,o):
    c,s=math.cos(a),math.sin(a); x,y=p[0]-o[0],p[1]-o[1]; return (o[0]+x*c-y*s,o[1]+x*s+y*c,p[2])
def render(name,t,S=400):
    els=json.loads((A/f"models/item/{name}.json").read_text())["elements"]; faces=[]
    ya,pi=math.radians(35),math.radians(28)
    def view(p):
        x,y,z=p[0]-8,p[1]-8,p[2]-8
        x,z=x*math.cos(ya)-z*math.sin(ya),x*math.sin(ya)+z*math.cos(ya)
        y,z=y*math.cos(pi)-z*math.sin(pi),y*math.sin(pi)+z*math.cos(pi)
        return (S/2+x*S/28,S/2-y*S/28,z)   # smaller z is nearer
    Q={"north":[0,1,3,2],"south":[4,5,7,6],"west":[0,2,6,4],"east":[1,3,7,5],"down":[0,1,5,4],"up":[2,3,7,6]}
    shade={"up":1.12,"north":1,"south":.8,"west":.78,"east":.7,"down":.55}
    zb=[[1e9]*S for _ in range(S)]; im=Image.new("RGBA",(S,S))
    for e in els:
        a,b=e["from"],e["to"]; c=[((a,b)[i&1][0],(a,b)[i>>1&1][1],(a,b)[i>>2&1][2]) for i in range(8)]
        if "rotation" in e: c=[rz(p,math.radians(e["rotation"]["angle"]),e["rotation"]["origin"]) for p in c]
        v=[view(p) for p in c]
        for f,q in Q.items():
            u=e["faces"][f]["uv"]; col=tex[t].getpixel((u[0]*4+7,u[1]*4+7)); col=tuple(min(255,int(x*shade[f])) for x in col[:3])+(255,)
            P=[v[i] for i in q]
            for tri in((P[0],P[1],P[2]),(P[0],P[2],P[3])):
                (x0,y0,z0),(x1,y1,z1),(x2,y2,z2)=tri; den=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
                if abs(den)<1e-6: continue
                for y in range(max(0,int(min(y0,y1,y2))),min(S,int(max(y0,y1,y2))+2)):
                    for x in range(max(0,int(min(x0,x1,x2))),min(S,int(max(x0,x1,x2))+2)):
                        l0=((y1-y2)*(x-x2)+(x2-x1)*(y-y2))/den; l1=((y2-y0)*(x-x2)+(x0-x2)*(y-y2))/den; l2=1-l0-l1
                        if min(l0,l1,l2)>=-1e-6:
                            z=l0*z0+l1*z1+l2*z2
                            if z<zb[y][x]: zb[y][x]=z; im.putpixel((x,y),col)
    return im.resize((200,200),Image.LANCZOS)
sheet=Image.new("RGB",(820,1530),(16,34,52)); d=ImageDraw.Draw(sheet)
big=ImageFont.load_default(size=22); sm=ImageFont.load_default(size=17)
for i,h in enumerate(("Basic","Reinforced","Abyssal")): d.text((210+i*200+100,24),h,font=big,fill="white",anchor="mm")
for r,(g,title) in enumerate(TITLES.items()):
    d.text((14,50+r*210+100),title,font=sm,fill="white",anchor="lm")
    for t in(1,2,3): im=render(f"{g}_{t}",t); sheet.paste(im,(210+(t-1)*200,50+r*210),im)
d.text((14,1310+100),"Upgrade kits",font=sm,fill="white",anchor="lm")
for t in(2,3): im=render(f"upgrade_kit_{t}",t); sheet.paste(im,(210+(t-1)*200,1310),im)
sheet.save("/mnt/user-data/outputs/diving-gear.png")
