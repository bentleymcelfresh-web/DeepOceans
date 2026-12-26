"""Five pirate ships with crews: models, AI functions, loot and a preview picture."""
import json, pathlib, math
from PIL import Image, ImageDraw, ImageFont
D=pathlib.Path("src/data/deepoceans"); A=pathlib.Path("src/assets/deepoceans"); M="minecraft:"; F=D/"function/pirates"
def put(p,x): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(x if isinstance(x,str) else json.dumps(x))
def fn(n,lines): put(F/f"{n}.mcfunction","\n".join(lines)+"\n")
# key: ship, captain, hull, trim, sail, coat, hat, hat style, masts
CREWS={"blackbeard":("The Black Gull","Captain Blackbeard",(62,42,28),(30,26,26),(38,36,42),(40,32,36),(20,18,22),"tricorn",2),
 "scarlet":("The Red Widow","Scarlet Mary",(112,52,34),(196,160,70),(176,36,40),(170,34,44),(110,20,30),"feather",2),
 "ghost":("The Pale Lantern","Hollow Jack",(96,116,112),(170,220,210),(196,232,224),(84,140,130),(52,90,90),"hood",2),
 "gold":("The Gilded Tide","Baron Goldhand",(140,96,48),(240,196,54),(236,228,200),(36,58,128),(240,196,54),"crown",3),
 "rover":("The Kelp Runner","Old Barnacle",(150,116,72),(62,118,66),(86,136,80),(104,86,52),(70,110,60),"bandana",1)}
SKIN=(214,160,120); W=(235,235,230); K=(22,22,26); WOOD=(104,74,44)
def texture(name,cols):   # 32px tiles with grain, weave or metal shine
    import random; R=random.Random(name); keys=list(cols); n=math.ceil(math.sqrt(len(keys))); T=32
    im=Image.new("RGBA",(n*T,n*T))
    for i,k in enumerate(keys):
        streak=[R.uniform(-.09,.09) for _ in range(T)]
        for x in range(T):
            for y in range(T):
                f=1+R.uniform(-.05,.05)
                if k in("hull","wood","deck","trim_w"): f+=streak[y]-(.3 if y%8==7 else 0)-(.25 if (x+(y//8)*13)%32==0 else 0)
                elif k in("sail","flag"): f+=.07*math.sin(x/5)-(.12 if x%11==0 else 0)-(.04 if (x+y)%2 else 0)
                elif k in("coat","pants","hat"): f+=streak[x]*.5-(.05 if (x+y)%3==0 else 0)
                elif k in("steel","trim","black"): f+=.22*max(0,1-abs(x-y)/6)-.08
                elif k=="rope": f-=.3 if (x+y)%5<2 else 0
                im.putpixel((i%n*T+x,i//n*T+y),tuple(max(0,min(255,int(v*f))) for v in cols[k])+(255,))
    p=A/f"textures/item/{name}.png"; p.parent.mkdir(parents=True,exist_ok=True); im.save(p)
    return keys
def model(name,keys,boxes):
    els=[]; n=math.ceil(math.sqrt(len(keys))); c=16/n
    for a,b,k in boxes:
        i=keys.index(k); u,v=i%n*c,i//n*c; dx,dy,dz=(min(1,max(.15,(b[j]-a[j])/16)) for j in range(3))
        size={"north":(dx,dy),"south":(dx,dy),"east":(dz,dy),"west":(dz,dy),"up":(dx,dz),"down":(dx,dz)}
        els.append({"from":[round(q,2) for q in a],"to":[round(q,2) for q in b],"faces":{f:{"uv":[u,v,u+c*w,v+c*h],"texture":"#t"} for f,(w,h) in size.items()}})
    put(A/f"models/item/{name}.json",{"textures":{"t":f"deepoceans:item/{name}","particle":f"deepoceans:item/{name}"},"elements":els})
    put(A/f"items/{name}.json",{"model":{"type":M+"model","model":f"deepoceans:item/{name}"}})
def ship(masts):   # bow at low z, main deck top at y=8
    b=[]; box=lambda a,c,k: b.append((a,c,k))
    half=lambda z: 6.4*math.sin(math.pi/2*min(1,(z+15)/17))**.8 if z<20 else 6.4-1.6*((z-20)/12)**2
    z=-14
    while z<32:
        h=max(.7,half(z+.5)); z1=min(32,z+1); sheer=max(0,(-z-6)*.22)
        for y0,y1,s,k in((0,1,.35,"trim"),(1,2,.58,"trim"),(2,3.5,.76,"hull"),(3.5,5,.9,"hull"),(5,7,1,"hull"),(7,7.6,1.05,"trim"),(7.6,8,.97,"deck")):
            box((8-h*s,y0,z),(8+h*s,y1,z1),k)
        for side in(-1,1):
            x=8+side*h; box((x-.3,8,z),(x+.3,9+sheer,z1),"hull"); box((x-.4,10+sheer,z),(x+.4,10.5+sheer,z1),"wood")
            if int(z)%3==0: box((x-.25,9+sheer,z),(x+.25,10+sheer,z+.6),"wood")
        z=z1
    box((7.6,0,-14.5),(8.4,9,-13),"wood")
    for i in range(6): box((7.6,9+i*.5,-14-i*.4),(8.4,9.8+i*.5,-13-i*.4),"wood")     # bowsprit
    box((7.2,7,-15.5),(8.8,9.5,-14),"trim"); box((7.4,9.5,-15.8),(8.6,10.8,-14.6),"trim")  # figurehead
    for x0 in(2.6,12.4):
        box((x0,8,24),(x0+1,12.3,32),"hull")
    box((2.6,8,31),(13.4,12.3,32),"hull"); box((2,12.3,24),(14,12.6,32),"deck")
    for x in(3.6,6.4,9.2): box((x,9,31.9),(x+2,11.2,32),"glass"); box((x+.9,9,31.95),(x+1.1,11.2,32),"black")
    for x in(2.2,13.2):
        for z in(25,28,31): box((x,12.6,z),(x+.6,14.4,z+.6),"wood")
        box((x,14.4,24),(x+.6,14.9,32),"trim")
        box((x-.2,14.9,30.8),(x+.8,16.6,31.8),"glass"); box((x-.3,16.6,30.7),(x+.9,17,31.9),"black")
    box((7.7,12.6,26),(8.3,14.6,26.6),"wood")                                    # helm
    for a,c in(((6.2,14.3),(9.8,14.8)),((7.75,13),(8.25,16.2))): box((a[0],a[1],25.8),(c[0],c[1],26.1),"trim")
    for i,z in enumerate({1:[7],2:[-2,17],3:[-5,7,19]}[masts]):
        top=32-(i%2)*2.5
        box((7.45,8,z),(8.55,top,z+1.1),"wood")
        for y,w,ht in((13,7.6,8.5),(23,5.6,6)):
            if y+ht>top: ht=top-y-.6
            box((8-w-.5,y+ht,z-.2),(8+w+.5,y+ht+.5,z+.2),"wood")
            for k in range(10):   # billowing canvas
                bulge=2.2*math.sin(math.pi*(k+.5)/10)
                for j in range(int(w)):
                    x=8-w+j*2*w/int(w); side=1-abs((j+.5)/int(w)*2-1)
                    d=z-.3-bulge*(.35+.65*side)
                    box((x,y+k*ht/10,d),(x+2*w/int(w),y+(k+1)*ht/10+.05,d+.3),"sail")
        for k in range(10):   # shrouds
            for x in(8-6+k*.56,8+6-k*.56-.2): box((x,10+k*(top-13)/10,z+1.2),(x+.2,10+(k+1)*(top-13)/10+.4,z+1.4),"rope")
        for k in range(5): box((8,top-2.2+.15*math.sin(k),z+1.1+k*1.3),(8.15,top-.4,z+2.4+k*1.3),"flag")
        box((6.6,top-6.5,z-.6),(9.4,top-5.8,z+1.6),"wood")
    for z in(1,12,21):   # cannons
        for x,d in((1.2,-1),(12.8,1)):
            box((x,8,z),(x+2,8.8,z+2),"wood"); box((x+(-1.6 if d<0 else .3),8.7,z+.5),(x+(1.7 if d<0 else 3.6),10,z+1.5),"black")
    for x,z in((4,22),(5.7,22.4),(10.6,3.5)):
        box((x,8,z),(x+1.5,10.2,z+1.5),"wood"); box((x-.1,8.4,z-.1),(x+1.6,8.7,z+1.6),"black"); box((x-.1,9.5,z-.1),(x+1.6,9.8,z+1.6),"black")
    for y in(1,2.6,4.2,5.8,7.4): box((5.5,y-1.6,32),(10.5,y-1.2,32.0),"rope") if y>2 else None
    return b
def pirate(style,captain):
    b=[]; box=lambda a,c,k: b.append((a,c,k))
    for x in(4.8,8.7):
        box((x,4,6.6),(x+2.5,12,9.4),"pants"); box((x-.2,0,6.3),(x+2.7,4.6,9.7),"black"); box((x-.4,4.2,6.1),(x+2.9,5.4,9.9),"wood")
        box((x-.2,0,5.2),(x+2.7,1.5,6.3),"black"); box((x+.7,3,6.1),(x+1.8,3.9,6.3),"trim")
    box((4.6,12,6),(11.4,15,10),"coat"); box((4.2,15,5.8),(11.8,21.5,10.2),"coat"); box((4.8,21.5,6.2),(11.2,22.5,9.8),"coat")
    box((6.6,14,5.6),(9.4,21.8,5.8),"white"); box((5.8,17,5.4),(6.8,22,5.8),"trim" if captain else "coat"); box((9.2,17,5.4),(10.2,22,5.8),"trim" if captain else "coat")
    for y in(15.4,17.2,19): box((6.1,y,5.3),(6.6,y+.6,5.6),"trim")
    box((4.4,13,5.6),(11.6,14.4,10.4),"black"); box((7.1,12.9,5.2),(8.9,14.5,5.6),"trim"); box((10,8.5,5.4),(11.4,13,5.9),"flag")
    for x in(4.3,8.4): box((x,7 if captain else 10,9.4),(x+3.3,12,10.6),"coat")      # coat tails
    for x,o in((2.2,-1),(11.8,1)):
        box((x,17,6.6),(x+2,21.8,9.4),"coat"); box((x+o*.4,12.5,6.6),(x+2+o*.4,17,9.4),"coat")
        box((x+o*.4-.2,12.3,6.4),(x+2.2+o*.4,13.6,9.6),"trim" if captain else "white"); box((x+o*.4+.3,10.4,7),(x+1.7+o*.4,12.3,8.8),"skin")
        if captain:
            box((x-.3,21.8,6.2),(x+2.3,22.6,9.8),"trim")
            for i in range(4): box((x+i*.6,20.8,6.1),(x+i*.6+.3,21.8,6.3),"trim")
    box((7,22.3,7),(9,23.3,9),"skin"); box((5.2,23,5.4),(10.8,29,10.6),"skin")
    box((7.5,25,4.6),(8.5,26.6,5.4),"skin")
    for x in(5.9,8.9):
        box((x,26.3,5.2),(x+1.2,27,5.4),"white"); box((x+.4,26.3,5.1),(x+.9,27,5.2),"black"); box((x-.2,27.3,5.1),(x+1.4,27.8,5.4),"beard")
    box((6,24.4,5),(10,25.1,5.4),"beard"); box((5.4,22.6,5),(10.6,24.2,6.6),"beard"); box((6.2,21,5.1),(9.8,22.6,5.8),"beard"); box((7,19.6,5.2),(9,21,5.6),"beard")
    box((5,23,9),(11,29,11),"beard"); box((4.8,23,7),(5.3,28,10),"beard"); box((10.7,23,7),(11.2,28,10),"beard")
    box((13,11,-1),(13.5,11.9,6),"steel"); box((13,11.5,-2.5),(13.5,12.6,-1),"steel"); box((12.3,10.2,6),(14.2,12.6,6.6),"trim"); box((12.9,10.9,6.6),(13.6,11.7,8.6),"wood")
    box((3.6,12.2,4.8),(4.6,13.4,7),"wood"); box((3.8,12.8,2.8),(4.4,13.4,5),"steel")
    hat={"tricorn":[((3.6,28.6,4),(12.4,29.4,12),"hat"),((3,29.4,5),(4,30.4,11),"hat"),((12,29.4,5),(13,30.4,11),"hat"),((5,29.4,11),(11,30.6,12.4),"hat"),((5.2,29.4,5.2),(10.8,31.6,10.8),"hat"),((7.2,29.8,4.9),(8.8,31,5.2),"white")],
        "feather":[((3,28.6,3.6),(13,29.2,12.4),"hat"),((5,29.2,5),(11,31.5,11),"hat"),((4.9,29.2,4.9),(11.1,29.9,11.1),"trim")]+[((11+i*.3,29.5+i*.45,8+i*1.1),(11.8+i*.3,30.5+i*.4,9.4+i*1.1),"white") for i in range(5)],
        "hood":[((4.6,28.6,4.8),(11.4,30.4,11.4),"hat"),((4.4,22,10.4),(11.6,29,11.8),"hat"),((4.4,23,6),(5,29,11),"hat"),((11,23,6),(11.6,29,11),"hat")],
        "crown":[((5,28.8,5.2),(11,30,10.8),"hat")]+[((x,30,z),(x+.9,31.8,z+.9),"hat") for x in(5,7.5,10.1) for z in(5.2,9.9)]+[((7.4,29,5),(8.6,29.9,5.2),"flag")],
        "bandana":[((5,28,5.2),(11,30,10.8),"hat"),((6.8,26,10.8),(8.2,28.6,12),"hat"),((8,24.5,11),(9,27,11.6),"hat")]}[style]
    b+=hat
    if not captain: box((8.8,25.9,4.9),(10.3,27.4,5.1),"black"); box((5.1,27.4,5.1),(10.9,27.7,5.3),"black")
    return b
# ---- weapons, body parts and animation
ROLES=["captain","gunner","marksman","sword"]   # one per deck slot
def weapon(role):   # right hand is at (13,11,8); barrels point down the arm so raising it aims them
    b=[]; box=lambda a,c,k: b.append((a,c,k))
    if role=="captain":
        box((12.6,5,7.4),(13.4,11,8.4),"steel"); box((12.4,4.6,7.2),(13.6,5.4,8.6),"trim"); box((12.5,9,8.4),(13.5,12.5,9.6),"wood"); box((12.8,10,6.9),(13.2,11,7.4),"black")
    if role=="gunner":
        box((12.3,4,7.1),(13.7,11,8.7),"steel"); box((11.8,2.2,6.6),(14.2,4,9.2),"trim"); box((11.3,.8,6.1),(14.7,2.2,9.7),"trim"); box((11.8,.6,6.6),(14.2,.8,9.2),"black")
        box((12.2,8,8.2),(13.8,15,10),"wood"); box((12,14,9),(14,17,11.4),"wood"); box((13.7,9,7.6),(14.3,10.6,8.6),"black")
    if role=="marksman":
        box((12.7,-4,7.5),(13.3,12,8.1),"steel"); box((12.5,1,8),(13.5,12,9),"wood"); box((12.3,11,8),(13.7,17,10.4),"wood")
        for y in(1,5,9): box((12.4,y,7.3),(13.6,y+.6,9.1),"trim")
    if role in("captain","sword"):
        x=13 if role=="sword" else 3
        for i in range(8): box((x-.25,10.8+max(0,i-4)*.35,6-i*1.3-1.3),(x+.25,12+max(0,i-4)*.45,6-i*1.3),"steel")
        box((x-1,10,5.8),(x+1,13,6.4),"trim"); box((x-.35,11,6.4),(x+.35,11.9,9),"wood"); box((x-.5,10.8,9),(x+.5,12.1,9.6),"trim")
    return b
def parts(boxes,role):
    out={k:[] for k in("legs","body","head","larm","rarm")}
    for a,c,k in boxes:
        if k=="steel" or a[0] in(12.3,12.9): continue      # old hand weapons
        cx=(a[0]+c[0])/2
        if a[1]>=22 or k=="beard": out["head"].append((a,c,k))
        elif (cx<4 or cx>12) and a[1]>=10: out["larm" if cx<8 else "rarm"].append((a,c,k))
        elif c[1]<=12 and k!="flag" and not(k=="coat"): out["legs"].append((a,c,k))
        else: out["body"].append((a,c,k))
    for a,c,k in weapon(role): out["larm" if (a[0]+c[0])/2<8 else "rarm"].append((a,c,k))
    return out
def rot(ax,ay,az):
    def m(i,d):
        c,n=math.cos(math.radians(d)),math.sin(math.radians(d))
        return [[(1,0,0),(0,c,-n),(0,n,c)],[(c,0,n),(0,1,0),(-n,0,c)],[(c,-n,0),(n,c,0),(0,0,1)]][i]
    mul=lambda A_,B_:[[sum(A_[i][k]*B_[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    return mul(mul(m(1,ay),m(0,ax)),m(2,az))
def quat(R):
    w=math.sqrt(max(1e-9,1+R[0][0]+R[1][1]+R[2][2]))/2
    return [(R[2][1]-R[1][2])/(4*w),(R[0][2]-R[2][0])/(4*w),(R[1][0]-R[0][1])/(4*w),w]
PIV={"legs":(8,0,8),"body":(8,12,8),"head":(8,23,8),"larm":(3,21,8),"rarm":(13,21,8)}
def merge(part,ang,lift=0):
    x,y,z=PIV[part]; v=[-(x-8)/16,(y-8)/16,-(z-8)/16]; R=rot(*ang)
    T=[(0,-1.45,0)[i]+v[i]-sum(R[i][j]*v[j] for j in range(3))+(lift if i==1 else 0) for i in range(3)]
    f=lambda q:"["+",".join(f"{n:.4f}f" for n in q)+"]"
    return f"execute if entity @s[tag=do_p_{part}] run data merge entity @s {{start_interpolation:0,interpolation_duration:2,transformation:{{translation:{f(T)},left_rotation:{f(quat(R))},scale:[1f,1f,1f],right_rotation:[0f,0f,0f,1f]}}}}"
REST={"captain":((-12,0,-6),(-18,0,6)),"gunner":((-30,-22,0),(-35,8,0)),"marksman":((-35,-30,0),(-38,8,0)),"sword":((-8,0,-8),(-30,0,10))}
AIM={"captain":((-10,0,-22),(-90,0,0)),"gunner":((-72,-35,0),(-82,6,0)),"marksman":((-88,-38,0),(-90,4,0)),"sword":((-35,0,-30),(-160,15,0))}
def ease(a,b,t): t=max(0,min(1,t)); t=t*t*(3-2*t); return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def attack(role,t):   # t = tick 0..30, the blow or shot lands at tick 16
    L,R=REST[role]; l,r=AIM[role]
    if role=="sword":
        low=(-20,-35,0)
        if t<12: l2,r2=ease(L,l,t/12),ease(R,r,t/12)
        elif t<18: l2,r2=l,ease(r,low,(t-12)/5)
        else: l2,r2=ease(l,L,(t-18)/12),ease(low,R,(t-18)/12)
        twist=ease((0,0,0),(0,25,0),t/12) if t<12 else ease((0,25,0),(0,-22,0),(t-12)/5) if t<18 else ease((0,-22,0),(0,0,0),(t-18)/12)
        head=(0,0,0); lean=(6 if 14<=t<22 else 0)
    else:
        up=t/12 if t<20 else 1-(t-20)/10
        l2,r2=ease(L,l,up),ease(R,r,up)
        kick=max(0,1-(t-16)/6) if t>=16 else 0
        power={"captain":22,"gunner":34,"marksman":18}[role]
        r2=(r2[0]-power*kick,r2[1],r2[2]); l2=(l2[0]-power*.6*kick,l2[1],l2[2]); twist=(0,0,0); lean=-9*kick; head=(6*up,0,0)
    return {"legs":((0,0,0),0),"body":((lean,twist[1],0),0),"head":((head[0],-twist[1]*.5,0),0),"larm":(l2,0),"rarm":(r2,0)}
def idle(role,f):
    a=math.tau*f/20; L,R=REST[role]; breathe=.018*math.sin(a)
    return {"legs":((0,0,0),0),"body":((1.5*math.sin(a),3*math.sin(a),0),breathe*.4),"head":((4*math.sin(a*2),28*math.sin(a),2*math.sin(a)),breathe),
            "larm":((L[0]+3*math.sin(a),L[1],L[2]-3*math.sin(a)),breathe),"rarm":((R[0]+4*math.sin(a-1),R[1],R[2]+3*math.sin(a)),breathe)}
P="@p[gamemode=!creative,gamemode=!spectator,distance=..{}]"
RANGE={"captain":18,"gunner":10,"marksman":30,"sword":3.5}
for role in ROLES:
    for i in range(16): fn(f"anim/{role}_a{i}",[merge(k,*v) for k,v in attack(role,i*2).items()])
    for i in range(20): fn(f"anim/{role}_i{i}",[merge(k,*v) for k,v in idle(role,i).items()])
    q=P.format(RANGE[role])
    fn(f"act/{role}",[f"execute at @s if entity {q} run rotate @s facing entity {q} feet","execute at @s run rotate @s ~ 0","execute at @s on passengers run rotate @s ~ 0",
        f"execute at @s unless score @s do_act matches 1.. if entity {q} run scoreboard players set @s do_act 1",
        f"execute if score @s do_act matches 16 at @s anchored eyes run function deepoceans:pirates/hit/{role}"]+
        [f"execute if score @s do_act matches {i*2+1} on passengers run function deepoceans:pirates/anim/{role}_a{i}" for i in range(16)]+
        [f"execute unless score @s do_act matches 1..32 if score #clock do_sid matches {i*2} on passengers run function deepoceans:pirates/anim/{role}_i{i%20}" for i in range(0)]+
        [f"execute unless score @s do_act matches 1..32 if score #idle do_sid matches {i*2} on passengers run function deepoceans:pirates/anim/{role}_i{i}" for i in range(20)]+
        ["execute if score @s do_act matches 1.. run scoreboard players add @s do_act 1",f"execute if score @s do_act matches {dict(captain=60,gunner=80,marksman=100,sword=36)[role]}.. run scoreboard players set @s do_act 0"])
snd=lambda n,v,pitch: f"playsound minecraft:{n} hostile @a ~ ~ ~ {v} {pitch}"
def hit(role,dmg,sounds,fx):
    q=P.format(RANGE[role]+1)
    fn(f"hit/{role}",sounds+fx+[f"damage {q} {dmg} minecraft:mob_attack by @s"])
muzzle="particle minecraft:{} ^-0.3 ^ ^{} {} {} {} {} {}"
hit("captain",4,[snd("entity.firework_rocket.blast",1.5,1.3)],[muzzle.format("flame",1.1,.05,.05,.05,.02,8),muzzle.format("smoke",1.2,.1,.1,.1,.02,12)])
hit("gunner",8,[snd("entity.generic.explode",1.2,1.7)],[muzzle.format("flame",1.3,.3,.2,.3,.08,25),muzzle.format("large_smoke",2,.6,.4,.6,.03,20),muzzle.format("crit",3,.9,.5,.9,.2,30)])
hit("marksman",6,[snd("entity.firework_rocket.large_blast",2,.8)],[muzzle.format("flame",1.6,.05,.05,.05,.02,6),muzzle.format("large_smoke",1.8,.15,.15,.15,.01,8)]+[f"particle minecraft:crit ^ ^ ^{d} 0 0 0 0 1" for d in range(3,16,2)])
hit("sword",5,[snd("entity.player.attack.sweep",1,.9)],["particle minecraft:sweep_attack ^ ^-0.4 ^1.4 0 0 0 0 1"])
def loot(name,pools): put(D/f"loot_table/pirates/{name}.json",{"type":M+"entity","pools":pools})
def pool(rolls,*e): return {"rolls":rolls,"entries":[{"type":M+"item","name":M+i,"weight":w,"functions":[{"function":M+"set_count","count":{"type":M+"uniform","min":a,"max":b}}]} for i,w,a,b in e]}
loot("crew",[pool(2,("gold_nugget",5,2,8),("emerald",3,1,3),("cooked_cod",3,1,3),("iron_ingot",3,1,3),("gunpowder",2,1,4))])
loot("captain",[pool(5,("gold_ingot",5,4,10),("emerald",5,4,12),("diamond",4,2,5),("golden_apple",2,1,2)),pool(1,("heart_of_the_sea",2,1,1),("trident",1,1,1),("totem_of_undying",1,1,1),("netherite_scrap",2,1,2))])
SPOTS=[(0,2.2,-4.8),(0.9,1,3.2),(-0.9,1,1.4),(0.8,1,-1.4)]   # captain at the stern, then three crew
prev=[]
for i,(key,(sname,cap,hull,trim,sail,coat,hat,style,masts)) in enumerate(CREWS.items()):
    cs={"deck":(160,122,78),"rope":(176,150,104),"hull":hull,"trim":trim,"wood":WOOD,"sail":sail,"flag":K if key!="blackbeard" else (170,30,30),"white":W,"black":K,"glass":(250,210,110)}
    sk=texture(f"ship_{key}",cs); sb=ship(masts); model(f"ship_{key}",sk,sb)
    people={}
    for role in ROLES:
        cap_=role=="captain"
        ps={"pants":(58,50,44),"black":K,"coat":coat if cap_ else tuple(int(v*.6+50) for v in coat),"white":W,"trim":trim,"wood":WOOD,"flag":(150,30,36),
            "skin":SKIN if key!="ghost" else (168,206,190),"beard":{"blackbeard":K,"scarlet":(150,40,24),"ghost":W,"gold":(130,86,40),"rover":(150,150,146)}[key],"steel":(180,188,196),"hat":hat}
        split=parts(pirate(style if cap_ else "bandana",cap_),role)
        for part,boxes in split.items():
            pk=texture(f"pirate_{key}_{role}_{part}",ps); model(f"pirate_{key}_{role}_{part}",pk,boxes)
        people[role]=sum(split.values(),[])
        if cap_: model(f"pirate_{key}_captain",texture(f"pirate_{key}_captain",ps),people[role])
    lines=[f"summon minecraft:item_display ~ ~ ~ {{Tags:[\"do_ship\",\"do_ship_new\",\"do_v2\"],view_range:5f,width:16f,height:10f,teleport_duration:3,item:{{id:\"minecraft:stick\",count:1,components:{{\"minecraft:item_model\":\"deepoceans:ship_{key}\"}}}},transformation:{{translation:[0f,1f,0f],left_rotation:[0f,0f,0f,1f],scale:[4f,4f,4f],right_rotation:[0f,0f,0f,1f]}}}}",
        "tp @e[type=minecraft:item_display,tag=do_ship_new] ~ ~ ~ ~ 0","scoreboard players add #next do_sid 1","scoreboard players operation @e[tag=do_ship_new] do_sid = #next do_sid"]
    for n,(x,y,z) in enumerate(SPOTS):
        role=ROLES[n]; title=cap if n==0 else f"{sname} Deckhand"; hp=60 if n==0 else 24
        disp=",".join(f"{{id:\"minecraft:item_display\",Tags:[\"do_pmodel\",\"do_p_{pt}\"],item:{{id:\"minecraft:stick\",count:1,components:{{\"minecraft:item_model\":\"deepoceans:pirate_{key}_{role}_{pt}\"}}}},transformation:{{translation:[0f,-1.45f,0f],left_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f],right_rotation:[0f,0f,0f,1f]}}}}" for pt in PIV)
        lines.append(f"summon minecraft:pillager ^{x} ^{y} ^{z} {{Tags:[\"do_pirate\",\"do_ship_new\",\"do_slot{n}\"],NoAI:1b,Silent:1b,PersistenceRequired:1b,CustomName:\"{title}\",Health:{hp}f,DeathLootTable:\"deepoceans:pirates/{'captain' if n==0 else 'crew'}\",attributes:[{{id:\"minecraft:max_health\",base:{hp}}}],active_effects:[{{id:\"minecraft:invisibility\",duration:-1,show_particles:0b}}],Passengers:[{disp}]}}")
    lines+=["scoreboard players operation @e[tag=do_ship_new] do_sid = #next do_sid","tag @e[tag=do_ship_new] remove do_ship_new"]
    fn(f"spawn/{key}",lines)
    fn(f"summon/{key}",[f"execute align y positioned over world_surface rotated ~ 0 run function deepoceans:pirates/spawn/{key}"])
    prev.append((sname,cap,sb,cs,people["captain"],ps|{"coat":coat,"hat":hat}))
SOLID=[(x,0,z) for x in(-1,0,1) for z in range(-5,5)]+[(0,0,5)]+[(x,1.15,z) for x in(-.9,0,.9) for z in(-5,-4)]+[(x,-.6,-7) for x in(-1,0,1)]
hid='active_effects:[{id:"minecraft:invisibility",duration:-1,show_particles:0b}]'
fn("solid",["tag @s add do_solid"]+[f'summon minecraft:item_display ~ ~ ~ {{Tags:["do_col","do_col_new","do_c{n}"],Passengers:[{{id:"minecraft:shulker",Tags:["do_hull"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,DeathLootTable:"minecraft:empty",{hid}}}]}}' for n in range(len(SOLID))]+
 ["scoreboard players operation @e[tag=do_col_new] do_sid = @s do_sid","tag @e[tag=do_col_new] remove do_col_new"])
mine="if score @s do_sid = #cur do_sid"
w="minecraft:water"
ahead=f"if block ^ ^-1 ^7 {w} if block ^1.5 ^-1 ^7 {w} if block ^-1.5 ^-1 ^7 {w} if block ^ ^-1 ^9 {w}"
fn("ship",["execute unless entity @s[tag=do_solid] run function deepoceans:pirates/solid","scoreboard players operation #cur do_sid = @s do_sid",
 "tag @a remove do_aboard",f"execute at @s as @e[tag=do_col,distance=..20] {mine} at @s positioned ~-0.5 ~0.8 ~-0.5 run tag @a[dx=0,dy=1,dz=0,gamemode=!spectator] add do_aboard",
 # with a player aboard the ship holds its heading, so nobody gets swung off the deck
 f"execute unless entity @a[tag=do_aboard] at @s unless block ^3 ^-1 ^8 {w} run rotate @s ~-2 0",
 f"execute unless entity @a[tag=do_aboard] at @s unless block ^-3 ^-1 ^8 {w} run rotate @s ~2 0",
 f"execute unless entity @a[tag=do_aboard] at @s unless block ^ ^-1 ^10 {w} run rotate @s ~4 0",
 f"execute at @s {ahead} run function deepoceans:pirates/move","function deepoceans:pirates/place_solid","scoreboard players set #alive do_sid 0"]+
 [f"execute at @s as @e[type=minecraft:pillager,tag=do_slot{n},distance=..20] {mine} run function deepoceans:pirates/hold{n}" for n in range(4)]+
 ["execute if score #alive do_sid matches 0 at @s run function deepoceans:pirates/sink","scoreboard players add @s do_gun 1",
  "execute if score @s do_gun matches 80.. at @s run function deepoceans:pirates/fire","tag @a remove do_aboard"])
fn("move",["tp @s ^ ^ ^0.07","execute as @a[tag=do_aboard] positioned as @s run tp @s ^ ^ ^0.07"])
fn("place_solid",[f"execute at @s as @e[type=minecraft:item_display,tag=do_c{n},distance=..20] {mine} run tp @s ^{x} ^{y} ^{z}" for n,(x,y,z) in enumerate(SOLID)])
fn("unsolid",["execute as @e[tag=do_col] if score @s do_sid = #cur do_sid run function deepoceans:pirates/drop"])
fn("drop",["execute on passengers run tp @s ~ -300 ~","kill @s"])
for n,(x,y,z) in enumerate(SPOTS):
    fn(f"hold{n}",[f"tp @s ^{x} ^{y} ^{z} ~ 0","scoreboard players add #alive do_sid 1","function deepoceans:pirates/act/"+ROLES[n]])
fn("fire",["scoreboard players set @s do_gun 0",
 "execute unless entity @p[gamemode=!creative,gamemode=!spectator,distance=..24] run return 0",
 "playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 2 1.4","particle minecraft:large_smoke ~ ~2 ~ 1.5 0.3 1.5 0.02 30",
 "execute at @p[gamemode=!creative,gamemode=!spectator,distance=..24] run particle minecraft:explosion ~ ~1 ~ 0.3 0.3 0.3 0 3",
 "damage @p[gamemode=!creative,gamemode=!spectator,distance=..24] 4 minecraft:explosion"])
fn("sink",["particle minecraft:splash ~ ~ ~ 3 0.5 3 0.1 200","playsound minecraft:entity.generic.splash hostile @a ~ ~ ~ 3 0.6","function deepoceans:pirates/unsolid","kill @s"])
fn("try",["execute if entity @e[tag=do_ship,distance=..110] run return 0",
 "execute store result score #n do_sid if entity @e[tag=do_ship]","execute if score #n do_sid matches 2.. run return 0",
 "execute store result score #dir do_sid run random value 0..7"]+
 [f"execute if score #dir do_sid matches {i} positioned ~{dx} ~ ~{dz} positioned over world_surface align y run function deepoceans:pirates/place" for i,(dx,dz) in enumerate([(48,0),(34,34),(0,48),(-34,34),(-48,0),(-34,-34),(0,-48),(34,-34)])])
fits=lambda a,b: " ".join(f"if block ~{x} ~-1 ~{z} {w}" for x,z in((0,0),(a,b),(-a,-b),(b,a),(-b,-a)))
fn("place",[f"execute {fits(0,8).split(' if block ~8')[0]} if block ~ ~-1 ~8 {w} if block ~ ~-1 ~-8 {w} if block ~2 ~-1 ~ {w} if block ~-2 ~-1 ~ {w} rotated 0 0 run return run function deepoceans:pirates/pick",
 f"execute if block ~ ~-1 ~ {w} if block ~8 ~-1 ~ {w} if block ~-8 ~-1 ~ {w} if block ~ ~-1 ~2 {w} if block ~ ~-1 ~-2 {w} rotated 90 0 run function deepoceans:pirates/pick"])
fn("pick",["execute store result score #kind do_sid run random value 0..4"]+[f"execute if score #kind do_sid matches {i} run function deepoceans:pirates/spawn/{k}" for i,k in enumerate(CREWS)])
fn("tick",["scoreboard players add #idle do_sid 1","execute if score #idle do_sid matches 40.. run scoreboard players set #idle do_sid 0",
 "execute as @e[type=minecraft:item_display,tag=do_ship,tag=!do_v2] at @s run function deepoceans:pirates/remove",
 "execute as @e[type=minecraft:item_display,tag=do_ship] at @s run function deepoceans:pirates/ship",
 "tag @e[type=minecraft:item_display,tag=do_pmodel] add do_porphan","execute as @e[type=minecraft:pillager,tag=do_pirate] on passengers run tag @s remove do_porphan","kill @e[type=minecraft:item_display,tag=do_porphan]",
 "scoreboard players add #clock do_sid 1","execute if score #clock do_sid matches 200.. run function deepoceans:pirates/slow"])
fn("slow",["scoreboard players set #clock do_sid 0",
 "execute as @e[tag=do_ship] at @s unless entity @a[distance=..140] run function deepoceans:pirates/remove",
 "execute in minecraft:overworld as @a[distance=0..,gamemode=!spectator] at @s run function deepoceans:pirates/try"])
fn("remove",["scoreboard players operation #cur do_sid = @s do_sid","execute as @e[tag=do_pirate] if score @s do_sid = #cur do_sid run tp @s ~ -200 ~","function deepoceans:pirates/unsolid","kill @s"])
with (D/"function/load.mcfunction").open("a") as f: f.write("scoreboard objectives add do_sid dummy\nscoreboard objectives add do_gun dummy\n")
with (D/"function/tick.mcfunction").open("a") as f: f.write("function deepoceans:pirates/tick\n")
# preview from the real model and texture files
def draw(name,W,H,k,cy,cz,yaw):
    tex=Image.open(A/f"textures/item/{name}.png").load(); tw=Image.open(A/f"textures/item/{name}.png").width/16
    im=Image.new("RGB",(W,H),(14,40,62)); px=im.load(); zb=[[1e9]*W for _ in range(H)]
    ca,sa=math.cos(yaw),math.sin(yaw); ce,se=math.cos(.35),math.sin(.35)
    for e in json.loads((A/f"models/item/{name}.json").read_text())["elements"]:
        a,b=e["from"],e["to"]; P=[]
        for i in range(8):
            x,y,z=(a[0],b[0])[i&1]-8,(a[1],b[1])[i>>1&1]-cy,(a[2],b[2])[i>>2&1]-cz
            x,z=x*ca-z*sa,x*sa+z*ca; y,z=y*ce-z*se,y*se+z*ce; P.append((W/2+x*k,H/2-y*k,z))
        for f,q,s in(("north",(0,1,3,2),1),("south",(4,5,7,6),.75),("west",(0,2,6,4),.85),("east",(1,3,7,5),.65),("up",(2,3,7,6),1.15),("down",(0,1,5,4),.5)):
            u=e["faces"][f]["uv"]; uv=[(u[0],u[1]),(u[2],u[1]),(u[2],u[3]),(u[0],u[3])]
            for t in((0,1,2),(0,2,3)):
                (x0,y0,z0),(x1,y1,z1),(x2,y2,z2)=[P[q[j]] for j in t]; den=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
                if abs(den)<1e-6: continue
                for y in range(max(0,int(min(y0,y1,y2))),min(H,int(max(y0,y1,y2))+2)):
                    for x in range(max(0,int(min(x0,x1,x2))),min(W,int(max(x0,x1,x2))+2)):
                        l0=((y1-y2)*(x-x2)+(x2-x1)*(y-y2))/den; l1=((y2-y0)*(x-x2)+(x0-x2)*(y-y2))/den; l=(l0,l1,1-l0-l1)
                        if min(l)>=-1e-6:
                            d=l[0]*z0+l[1]*z1+l[2]*z2
                            if d<zb[y][x]:
                                zb[y][x]=d; tu=sum(l[i]*uv[t[i]][0] for i in range(3)); tv=sum(l[i]*uv[t[i]][1] for i in range(3))
                                c=tex[int(min(15.99,tu)*tw),int(min(15.99,tv)*tw)]; px[x,y]=tuple(min(255,int(v*s)) for v in c[:3])
    return im
sheet=Image.new("RGB",(1100,2500),(14,40,62)); d=ImageDraw.Draw(sheet); font=ImageFont.load_default(size=24)
for i,(key,v) in enumerate(CREWS.items()):
    sheet.paste(draw(f"ship_{key}",760,500,12,13,8,1.15),(0,i*500)); sheet.paste(draw(f"pirate_{key}_captain",340,500,13,16,8,.5),(760,i*500))
    d.text((20,i*500+465),v[0],font=font,fill="white"); d.text((800,i*500+465),v[1],font=font,fill="white")
sheet.save("/mnt/user-data/outputs/pirate-fleet.png")
