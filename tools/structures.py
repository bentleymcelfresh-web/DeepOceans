"""30 deep-ocean sites: structure templates, worldgen files, loot tables and a preview picture."""
import json, gzip, struct, pathlib, random, math
from PIL import Image, ImageDraw, ImageFont
D=pathlib.Path("src/data/deepoceans"); M="minecraft:"
def put(p,x): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(x,indent=1))
# name: shape, floor, wall, accent, light, loot tier
SITES="""sunken_temple temple sandstone prismarine_bricks dark_prismarine sea_lantern 2
drowned_galleon ship sand spruce_planks dark_oak_log ochre_froglight 2
merchant_wreck ship gravel oak_planks spruce_planks ochre_froglight 1
pirate_flagship ship sand dark_oak_planks gold_block shroomlight 3
atlantis_plaza colonnade quartz_block quartz_pillar gold_block sea_lantern 3
coral_palace temple sand brain_coral_block tube_coral_block sea_lantern 2
abyssal_vault vault deepslate_tiles obsidian crying_obsidian sea_lantern 3
diver_outpost dome stone_bricks iron_block weathered_cut_copper ochre_froglight 1
research_dome dome smooth_basalt oxidized_copper iron_block sea_lantern 2
pearl_dome dome calcite quartz_block purpur_block pearlescent_froglight 2
kraken_altar ring blackstone polished_blackstone_bricks gilded_blackstone shroomlight 3
moon_circle ring calcite end_stone_bricks amethyst_block pearlescent_froglight 2
rune_stones ring gravel mossy_stone_bricks deepslate_bricks verdant_froglight 1
leviathan_graveyard skeleton gravel bone_block smooth_basalt sea_lantern 3
whale_fall skeleton sand bone_block calcite verdant_froglight 1
watch_tower tower stone_bricks stone_bricks cracked_stone_bricks sea_lantern 1
lighthouse_ruin tower sandstone bricks quartz_block glowstone 2
obsidian_spire tower basalt obsidian crying_obsidian shroomlight 3
desert_pyramid pyramid sand cut_sandstone gold_block glowstone 2
prism_pyramid pyramid prismarine dark_prismarine prismarine_bricks sea_lantern 2
black_pyramid pyramid blackstone deepslate_bricks gilded_blackstone shroomlight 3
kelp_village huts mud_bricks mud_bricks spruce_planks ochre_froglight 1
fisher_hamlet huts gravel oak_planks stone_bricks ochre_froglight 1
frozen_shrine temple packed_ice blue_ice calcite sea_lantern 2
magma_forge vault basalt nether_bricks magma_block shroomlight 3
amethyst_grotto mound smooth_basalt calcite amethyst_block pearlescent_froglight 2
sculk_hollow mound sculk deepslate_tiles sculk verdant_froglight 3
coral_cavern mound sand dead_brain_coral_block brain_coral_block sea_lantern 1
copper_works vault tuff_bricks weathered_cut_copper copper_block ochre_froglight 2
emperor_court colonnade red_sandstone purpur_pillar gold_block glowstone 3"""
def build(shape,floor,wall,acc,light,rng):
    B={}; chests=[]
    def s(x,y,z,n):
        if 0<=x<31 and 0<=z<31 and 0<=y<32: B[(x,y,z)]=n
    def fill(x0,y0,z0,x1,y1,z1,n):
        for x in range(x0,x1+1):
            for y in range(y0,y1+1):
                for z in range(z0,z1+1): s(x,y,z,n)
    def room(x0,z0,x1,z1,h,w=wall,y=2):   # hollow, water filled, with a door
        fill(x0,y,z0,x1,y+h,z1,w); fill(x0+1,y,z0+1,x1-1,y+h-1,z1-1,"water")
        fill((x0+x1)//2-1,y,z0,(x0+x1)//2+1,y+2,z0,"water")
        for x in(x0,x1):
            for z in(z0,z1): fill(x,y,z,x,y+h,z,acc); s(x,y+h+1,z,light)
    # the site's own grounds: a paved disc, broken rim wall and lamp posts
    for x in range(31):
        for z in range(31):
            r=math.hypot(x-15,z-15)
            if r<=15.3:
                fill(x,0,z,x,1,z,floor)
                if r>14 and rng.random()<.55: fill(x,2,z,x,2+rng.randrange(2),z,wall)
    for dx,dz in((-10,-10),(10,-10),(-10,10),(10,10)): fill(15+dx,2,15+dz,15+dx,5,15+dz,acc); s(15+dx,6,15+dz,light)
    fill(14,1,0,16,1,9,acc)
    if shape=="temple":
        room(7,9,23,23,7); room(10,12,20,20,5,acc,10)
        for x in(9,21):
            for z in(5,7): fill(x,2,z,x,7,z,acc); s(x,8,z,light)
        chests=[(9,2,21),(21,2,21),(15,11,18)]
    elif shape=="ship":
        for z in range(4,27):
            w=1+round(5*math.sin(math.pi*(z-3)/25))
            fill(15-w,2,z,15+w,2,z,wall)
            for y in range(3,7):
                e=w+(1 if y>3 else 0); s(15-e,y,z,wall); s(15+e,y,z,wall); fill(16-e,y,z,14+e,y,z,"water")
            if rng.random()<.8: fill(15-w,7,z,15+w,7,z,wall)
        for z,h in((10,19),(19,16)): fill(15,3,z,15,h,z,acc); fill(10,h-3,z,20,h-3,z,acc); s(15,h+1,z,light)
        fill(12,3,4,18,6,4,wall); room(11,20,19,26,4,wall,8)
        fill(20,3,13,22,5,16,"water"); chests=[(15,3,6),(15,3,23),(15,9,24)]
    elif shape=="colonnade":
        for x in range(6,26,4):
            for z in(7,23): h=rng.randrange(5,12); fill(x,2,z,x,h,z,wall); s(x,h+1,z,acc)
        room(10,11,20,19,5); fill(13,8,14,17,9,16,acc); s(15,10,15,light); chests=[(12,2,17),(18,2,17),(15,2,17)]
    elif shape=="dome":
        for x in range(31):
            for y in range(2,13):
                for z in range(31):
                    r=math.sqrt((x-15)**2+(y-2)**2+(z-15)**2)
                    if r<=9.5: s(x,y,z,(acc if (x-15)%5==0 or (z-15)%5==0 else wall) if r>8.4 else "water")
        fill(13,2,5,17,5,9,"water"); s(15,12,15,light); fill(15,13,15,15,17,15,acc); s(15,18,15,light)
        fill(14,2,14,16,2,16,acc); chests=[(15,3,15),(9,2,15),(21,2,15)]
    elif shape=="ring":
        for i in range(10):
            x,z=round(15+10*math.cos(i*math.tau/10)),round(15+10*math.sin(i*math.tau/10)); h=rng.randrange(6,11)
            fill(x,2,z,x+1,h,z+1,wall); s(x,h+1,z,light)
        for i,r in enumerate((5,4,3)): fill(15-r,2+i,15-r,15+r,2+i,15+r,acc if i%2 else wall)
        fill(15,5,15,15,11,15,acc); s(15,12,15,light); chests=[(13,5,15),(17,5,15),(15,5,17)]
    elif shape=="skeleton":
        for z in range(5,26):
            s(15,9,z,wall)
            if z%3==0:
                for side in(-1,1):
                    for dx,y in((1,9),(2,9),(3,8),(4,7),(5,6),(5,5),(5,4),(4,3),(4,2)): s(15+side*dx,y,z,wall)
        room(12,1,18,7,4,wall,2); fill(13,4,1,13,4,1,light); fill(17,4,1,17,4,1,light)
        fill(14,2,14,16,2,16,acc); s(15,3,16,light); chests=[(15,2,5),(15,3,14),(15,2,24)]
    elif shape=="tower":
        for i in range(3):
            room(10+i,10+i,20-i,20-i,6,wall,2+i*7)
            fill(14,8+i*7,14,16,8+i*7,16,"water")
        fill(15,24,15,15,27,15,acc); s(15,28,15,light); chests=[(12,2,18),(13,9,17),(14,16,16)]
    elif shape=="pyramid":
        for i in range(11):
            r=11-i; fill(15-r,2+i,15-r,15+r,2+i,15+r,acc if i in(3,7,10) else wall)
        fill(11,2,11,19,5,19,"water"); fill(14,2,3,16,4,11,"water"); s(15,13,15,light)
        for x in(11,19): s(x,5,11,light); s(x,5,19,light)
        chests=[(12,2,18),(18,2,18),(15,2,18)]
    elif shape=="huts":
        for x0,z0 in((5,9),(19,7),(8,20),(19,19)):
            room(x0,z0,x0+6,z0+6,4); fill(x0+1,7,z0+1,x0+5,7,z0+5,acc); chests.append((x0+3,2,z0+4))
        fill(14,2,14,16,2,16,wall); s(15,3,15,light); chests=chests[:3]
    elif shape=="mound":
        for x in range(31):
            for y in range(2,14):
                for z in range(31):
                    r=math.sqrt((x-15)**2+((y-2)*1.3)**2+(z-16)**2)+rng.random()*1.6
                    if r<=12: s(x,y,z,(acc if rng.random()<.2 else wall) if r>8 else "water")
        fill(13,2,3,17,5,10,"water")
        for _ in range(14): x,z=rng.randrange(10,21),rng.randrange(11,22); s(x,2,z,acc)
        for x,z in((11,16),(19,16),(15,21)): s(x,2,z,light)
        chests=[(12,2,19),(18,2,19),(15,2,20)]
    elif shape=="vault":
        room(7,8,23,24,8); room(11,13,19,21,5,acc)
        for x in range(9,23,4): fill(x,10,8,x,10,24,acc); s(x,11,16,light)
        chests=[(13,2,19),(17,2,19),(15,2,19),(9,2,22)]
    for p in chests:
        s(*p,"chest"); B[(p[0],p[1]-1,p[2])]=light
    return B,chests
# --- minimal NBT writer
def name(t): b=t.encode(); return struct.pack(">H",len(b))+b
def tag(v):
    if isinstance(v,int): return 3,struct.pack(">i",v)
    if isinstance(v,str): return 8,name(v)
    if isinstance(v,list):
        items=[tag(i) for i in v]; return 9,bytes([items[0][0] if items else 0])+struct.pack(">i",len(items))+b"".join(i[1] for i in items)
    out=b""
    for k,x in v.items(): t,d=tag(x); out+=bytes([t])+name(k)+d
    return 10,out+b"\0"
def template(path,B,site):
    pal=[]; idx={}; blocks=[]
    for (x,y,z),n in sorted(B.items()):
        if n not in idx:
            idx[n]=len(pal); st={"Name":M+n}
            if n=="chest": st["Properties"]={"facing":"north","type":"single","waterlogged":"true"}
            if n in("quartz_pillar","purpur_pillar","bone_block","dark_oak_log","basalt"): st["Properties"]={"axis":"y"}
            pal.append(st)
        b={"state":idx[n],"pos":[x,y,z]}
        if n=="chest": b["nbt"]={"id":M+"chest","LootTable":f"deepoceans:chests/{site}"}
        blocks.append(b)
    root={"DataVersion":5136,"size":[31,32,31],"palette":pal,"blocks":blocks,"entities":[]}
    path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(gzip.compress(b"\x0a\0\0"+tag(root)[1],mtime=0))
# --- loot
def entry(item,weight=1,count=None,comps=None,extra=()):
    f=list(extra)
    if count: f.append({"function":M+"set_count","count":{"type":M+"uniform","min":count[0],"max":count[1]}})
    if comps: f.append({"function":M+"set_components","components":comps})
    return {"type":M+"item","name":M+item,"weight":weight,**({"functions":f} if f else {})}
def ours(recipe): r=json.loads((D/f"recipe/{recipe}.json").read_text())["result"]; return r["id"][10:],r["components"]
def gear(g,t):
    base,c=ours(f"{g}_1"); c=json.loads(json.dumps(c).replace(f"{g}_1",f"{g}_{t}"))
    c[M+"custom_data"]={"do_gear":g,"do_tier":t}
    c[M+"item_name"]=["","","Reinforced ","Abyssal "][t]+c[M+"item_name"]
    for m in c.get(M+"attribute_modifiers",[]):
        table={"oxygen_tank":{"oxygen_bonus":[3,7,15],"armor":[2,4,6]},"dive_mask":{"submerged_mining_speed":[.4,.8,1.6],"oxygen_bonus":[1,2,3],"armor":[1,2,3]},
               "swimsuit":{"water_movement_efficiency":[.25,.4,.6],"armor":[2,4,6]},"flippers":{"water_movement_efficiency":[.2,.3,.4],"armor":[1,2,3]}}
        m["amount"]=table[g][m["type"][10:]][t-1]
    return entry(base,1,comps=c)
def mat(item,model,title,rarity="common"): return (item,{M+"item_model":"deepoceans:"+model,M+"item_name":title,M+"max_stack_size":64,M+"rarity":rarity})
MATS=[mat("poisonous_potato","sea_scale","Sea Scale"),mat("piglin_banner_pattern","trench_fang","Trench Fang","uncommon"),mat("globe_banner_pattern","leviathan_heart","Leviathan Heart","epic")]
GEARS="oxygen_tank dive_mask swimsuit flippers propeller sonar".split()
book=entry("book",3,extra=[{"function":M+"enchant_with_levels","levels":30,"options":"#minecraft:on_random_loot"}])
def loot(site,tier):
    rng=random.Random(site)
    treasure=[entry("diamond",8,(2*tier,4*tier)),entry("emerald",8,(3,6*tier)),entry("gold_ingot",10,(4,8*tier)),entry("iron_ingot",10,(5,12)),
        entry("golden_apple",4,(1,tier)),entry("experience_bottle",6,(4,8*tier)),book,entry(MATS[tier-1][0],6,(1,5-tier),MATS[tier-1][1])]
    jack=[entry("heart_of_the_sea",4),entry("trident",2),gear(rng.choice(GEARS),tier),gear(rng.choice(GEARS),min(3,tier+1))]
    kit=ours(f"upgrade_kit_{2 if tier<3 else 3}"); jack.append(entry(kit[0],4,comps=kit[1]))
    if tier>=2: jack+= [entry("netherite_scrap",4,(1,tier)),entry("totem_of_undying",2)]
    if tier==3: jack+= [entry("enchanted_golden_apple",2),entry("netherite_upgrade_smithing_template",2),entry("elytra",1)]
    put(D/f"loot_table/chests/{site}.json",{"type":M+"chest","pools":[{"rolls":4+tier,"entries":treasure},{"rolls":tier,"entries":jack}]})
# --- preview
COL=dict(sandstone=(216,203,155),sand=(219,207,160),prismarine_bricks=(99,172,158),prismarine=(99,156,151),dark_prismarine=(52,92,76),sea_lantern=(200,235,230),
 spruce_planks=(115,85,49),dark_oak_log=(60,46,26),ochre_froglight=(250,235,170),gravel=(131,127,126),oak_planks=(162,131,79),dark_oak_planks=(67,43,20),gold_block=(246,208,61),
 shroomlight=(240,146,71),quartz_block=(236,230,223),quartz_pillar=(228,222,214),brain_coral_block=(207,91,159),tube_coral_block=(49,87,206),deepslate_tiles=(54,54,55),
 obsidian=(28,18,44),crying_obsidian=(90,30,160),stone_bricks=(122,121,122),iron_block=(220,220,220),weathered_cut_copper=(109,145,107),smooth_basalt=(72,72,78),
 oxidized_copper=(82,162,132),calcite=(223,224,220),purpur_block=(170,126,170),purpur_pillar=(172,130,172),pearlescent_froglight=(240,215,240),blackstone=(42,36,41),
 polished_blackstone_bricks=(48,43,50),gilded_blackstone=(120,95,45),end_stone_bricks=(218,224,162),amethyst_block=(133,97,191),mossy_stone_bricks=(115,121,105),
 deepslate_bricks=(70,70,71),verdant_froglight=(205,245,200),bone_block=(209,206,179),cracked_stone_bricks=(110,108,108),bricks=(150,97,83),glowstone=(255,210,130),
 basalt=(80,81,86),cut_sandstone=(218,206,159),mud_bricks=(137,103,79),packed_ice=(141,180,250),blue_ice=(116,167,253),nether_bricks=(58,27,32),magma_block=(170,80,30),
 sculk=(12,36,44),dead_brain_coral_block=(124,117,114),tuff_bricks=(98,103,95),copper_block=(192,107,79),red_sandstone=(186,99,29),chest=(255,60,60))
def draw(B):
    im=Image.new("RGB",(500,460),(12,30,50)); d=ImageDraw.Draw(im); solid={p:n for p,n in B.items() if n!="water"}
    for (x,y,z) in sorted(solid,key=lambda p:p[0]+p[2]*1+p[1]):
        X,Z=30-x,30-z; X,Z=x,30-z
        px,py=250+(X-Z)*7.5, 200+(X+Z)*4-y*8.5; c=COL[solid[(x,y,z)]]
        d.polygon([(px,py-4),(px+7.5,py),(px,py+4),(px-7.5,py)],tuple(min(255,int(v*1.12)) for v in c))
        d.polygon([(px-7.5,py),(px,py+4),(px,py+12.5),(px-7.5,py+8.5)],tuple(int(v*.8) for v in c))
        d.polygon([(px+7.5,py),(px,py+4),(px,py+12.5),(px+7.5,py+8.5)],tuple(int(v*.62) for v in c))
    return im.resize((300,276),Image.LANCZOS)
sheet=Image.new("RGB",(1500,1800),(12,30,50)); d=ImageDraw.Draw(sheet); font=ImageFont.load_default(size=18); entries=[]
for i,line in enumerate(SITES.split("\n")):
    site,shape,floor,wall,acc,light,tier=line.split(); tier=int(tier)
    B,ch=build(shape,floor,wall,acc,light,random.Random(site))
    assert all(B[p]=="chest" for p in ch)
    template(D/f"structure/{site}.nbt",B,site); loot(site,tier)
    put(D/f"worldgen/template_pool/{site}.json",{"fallback":M+"empty","elements":[{"weight":1,"element":{"element_type":M+"single_pool_element","location":f"deepoceans:{site}","processors":M+"empty","projection":"rigid"}}]})
    put(D/f"worldgen/structure/{site}.json",{"type":M+"jigsaw","biomes":"#deepoceans:has_deep_site","step":"surface_structures","spawn_overrides":{},"terrain_adaptation":"beard_thin",
        "start_pool":f"deepoceans:{site}","size":1,"start_height":{"absolute":-2},"project_start_to_heightmap":"OCEAN_FLOOR_WG","max_distance_from_center":80,"use_expansion_hack":False})
    entries.append({"structure":f"deepoceans:{site}","weight":1})
    x,y=i%5*300,i//5*300; sheet.paste(draw(B),(x,y)); d.text((x+150,y+284),f"{site.replace('_',' ').title()}  {'*'*tier}",font=font,fill="white",anchor="mm")
put(D/"worldgen/structure_set/deep_sites.json",{"structures":entries,"placement":{"type":M+"random_spread","spacing":20,"separation":9,"salt":73190455}})
put(D/"tags/worldgen/biome/has_deep_site.json",{"values":[M+b for b in("deep_ocean","deep_cold_ocean","deep_frozen_ocean","deep_lukewarm_ocean")]})
sheet.save("/mnt/user-data/outputs/deep-sea-sites.png"); print(len(entries))
