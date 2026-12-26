"""Diving gear: recipes, icons, worn textures, powers and upgrades. Run once from the project root."""
import json, pathlib
from PIL import Image, ImageDraw
D=pathlib.Path("src/data/deepoceans"); A=pathlib.Path("src/assets/deepoceans"); M="minecraft:"
def put(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(x if isinstance(x,str) else json.dumps(x,indent=1))
def mod(t,slot,v,name): return {"type":M+t,"id":f"deepoceans:{name}_{t}","amount":v,"operation":"add_value","slot":slot}
TIER=["","Reinforced ","Abyssal "]; COL=[(196,122,70),(236,190,60),(70,200,215)]
# key: name, slot, stats per tier, recipe pattern, recipe key
GEAR={
 "oxygen_tank":("Oxygen Tank","chest",[{"oxygen_bonus":3,"armor":2},{"oxygen_bonus":7,"armor":4},{"oxygen_bonus":15,"armor":6}],["ICI","IGI","III"],{"I":"iron_ingot","C":"copper_ingot","G":"glass"}),
 "dive_mask":("Dive Mask","head",[{"submerged_mining_speed":0.4,"oxygen_bonus":1,"armor":1},{"submerged_mining_speed":0.8,"oxygen_bonus":2,"armor":2},{"submerged_mining_speed":1.6,"oxygen_bonus":3,"armor":3}],["CCC","GLG"],{"C":"copper_ingot","G":"glass_pane","L":"leather"}),
 "swimsuit":("Swim Suit","legs",[{"water_movement_efficiency":0.25,"armor":2},{"water_movement_efficiency":0.4,"armor":4},{"water_movement_efficiency":0.6,"armor":6}],["KKK","L L","K K"],{"K":"dried_kelp_block","L":"leather"}),
 "flippers":("Flippers","feet",[{"water_movement_efficiency":0.2,"armor":1},{"water_movement_efficiency":0.3,"armor":2},{"water_movement_efficiency":0.4,"armor":3}],["S S","K K"],{"S":"slime_ball","K":"dried_kelp_block"}),
 "propeller":("Propeller Motor","mainhand",[{},{},{}],["I I","CRC","III"],{"I":"iron_ingot","C":"copper_block","R":"redstone_block"}),
 "sonar":("Sonar Pinger","mainhand",[{},{},{}],["CAC","ARA","CCC"],{"C":"copper_ingot","A":"amethyst_shard","R":"redstone_block"})}
SPEED=[0.18,0.28,0.4]; RANGE=[24,40,64]

def icon(g,c):
    im=Image.new("RGBA",(16,16)); d=ImageDraw.Draw(im); o=(30,34,44,255); c=c+(255,); g_=(170,230,255,255)
    if g=="oxygen_tank": d.rectangle([4,3,7,14],c,o); d.rectangle([9,3,12,14],c,o); d.rectangle([5,1,11,3],(150,150,160,255),o)
    elif g=="dive_mask": d.rectangle([2,5,13,11],c,o); d.rectangle([4,7,6,9],g_); d.rectangle([9,7,11,9],g_); d.line([13,8,14,2],o,2)
    elif g=="swimsuit": d.polygon([(4,1),(11,1),(12,14),(9,14),(8,8),(6,14),(3,14)],(40,44,60,255),o); d.line([5,3,4,12],c); d.line([10,3,11,12],c)
    elif g=="flippers":
        for x in(1,9): d.polygon([(x+1,2),(x+4,2),(x+6,14),(x,14)],c,o); d.line([x+2,7,x+2,13],o)
    elif g=="propeller": d.rectangle([5,6,10,14],(110,116,128,255),o); d.ellipse([6,1,9,6],c,o); d.ellipse([0,3,6,6],c,o); d.ellipse([9,3,15,6],c,o)
    elif g=="sonar": d.ellipse([2,2,13,13],(60,66,80,255),o); d.ellipse([4,4,11,11],outline=c); d.line([8,8,11,4],c); d.point((5,9),g_)
    else: d.rectangle([2,4,13,13],c,o); d.line([7,6,7,11],o,2); d.line([5,8,10,8],o,2)
    return im
def worn(g,slot,c):
    im=Image.new("RGBA",(64,32)); d=ImageDraw.Draw(im); c=c+(255,); s=(36,40,56,255); gl=(170,230,255,200)
    box=lambda x0,y0,x1,y1,col: d.rectangle([x0,y0,x1-1,y1-1],col)
    if slot=="chest":
        for x in(33,37): box(x,21,x+2,31,c); box(x,20,x+2,21,(170,170,180,255))
        for x in(21,25): box(x,20,x+1,28,s)
    elif slot=="head": box(8,11,16,14,c); box(9,11,11,13,gl); box(13,11,15,13,gl); box(0,12,8,13,s); box(16,12,32,13,s)
    elif slot=="legs": box(0,20,16,32,s); box(16,27,40,32,s); box(0,21,16,22,c); box(16,28,40,29,c)
    else: box(0,28,16,32,c); box(8,16,12,20,c)
    return im
def item(name,title,extra):
    put(A/f"items/{name}.json",{"model":{"type":M+"model","model":f"deepoceans:item/{name}"}})
    put(A/f"models/item/{name}.json",{"parent":M+"item/generated","textures":{"layer0":f"deepoceans:item/{name}"}})
    return {M+"item_model":f"deepoceans:{name}",M+"item_name":title,M+"max_stack_size":1,**extra}
(A/"textures/item").mkdir(parents=True,exist_ok=True)
recipes=[]; gives=[]; base=M+"flower_banner_pattern"
def recipe(name,pattern,key,comps):
    put(D/f"recipe/{name}.json",{"type":M+"crafting_shaped","category":"equipment","pattern":pattern,"key":{k:M+v for k,v in key.items()},"result":{"id":base,"count":1,"components":comps}})
    recipes.append(f"deepoceans:{name}")
def cmd(comps): return base+"["+",".join(f"{k[10:]}={json.dumps(v)}" for k,v in comps.items())+"]"
up={2:[],3:[]}
for g,(title,slot,stats,pat,key) in GEAR.items():
    prev=None
    for t in (1,2,3):
        name=f"{g}_{t}"; extra={M+"custom_data":{"do_gear":g,"do_tier":t}}
        if stats[t-1]: extra[M+"attribute_modifiers"]=[mod(a,slot,v,name) for a,v in stats[t-1].items()]
        if slot!="mainhand":
            extra[M+"equippable"]={"slot":slot,"asset_id":f"deepoceans:{name}"}
            layer="humanoid_leggings" if slot=="legs" else "humanoid"
            put(A/f"equipment/{name}.json",{"layers":{layer:[{"texture":f"deepoceans:{name}"}]}})
            p=A/f"textures/entity/equipment/{layer}/{name}.png"; p.parent.mkdir(parents=True,exist_ok=True); worn(g,slot,COL[t-1]).save(p)
        else:
            extra[M+"consumable"]={"consume_seconds":100000,"animation":"none","has_consume_particles":False}
        comps=item(name,TIER[t-1]+title,extra); icon(g,COL[t-1]).save(A/f"textures/item/{name}.png")
        gives.append("give @s "+cmd(comps))
        if t==1: recipe(name,pat,key,comps)
        else: up[t].append((g,cmd(comps)))
        if slot=="mainhand":
            adv={"criteria":{"use":{"trigger":M+"using_item","conditions":{"item":{"predicates":{M+"custom_data":{"do_gear":g,"do_tier":t}}}}}},"rewards":{"function":f"deepoceans:gear/{name}"}}
            put(D/f"advancement/gear/{name}.json",adv)
            head=f"advancement revoke @s only deepoceans:gear/{name}\n"
            if g=="propeller":
                v=SPEED[t-1]; w="if predicate deepoceans:in_water"
                body=(f"execute at @s {w} anchored eyes positioned ^ ^ ^0.8 {w} at @s positioned ^ ^ ^0.8 {w} at @s run tp @s ^ ^ ^{v}\n"
                      f"execute at @s {w} run particle minecraft:bubble ^ ^0.6 ^-1 0.2 0.2 0.2 0.05 4\n")
            else:
                body=(f"execute store result score @s do_ping run time query gametime\nscoreboard players operation @s do_ping %= #40 do\n"
                      f"execute if score @s do_ping matches 0 at @s run effect give @e[tag=do_base,distance=..{RANGE[t-1]}] minecraft:glowing 3 0 true\n"
                      f"execute if score @s do_ping matches 0 at @s run playsound minecraft:block.note_block.bell player @s ~ ~ ~ 1 2\n")
            put(D/f"function/gear/{name}.mcfunction",head+body)
# upgrade kits: hold the gear in the off hand and use the kit
KITS={2:("Reinforced Upgrade Kit",["GIG","IPI","GIG"],{"G":"gold_block","I":"iron_ingot","P":"prismarine"}),
      3:("Abyssal Upgrade Kit",["ODO","DND","ODO"],{"O":"obsidian","D":"diamond","N":"nautilus_shell"})}
for t,(title,pat,key) in KITS.items():
    name=f"upgrade_kit_{t}"
    comps=item(name,title+" (gear in off hand)",{M+"consumable":{"consume_seconds":1.5,"animation":"bow","has_consume_particles":False},M+"max_stack_size":1})
    icon("kit",COL[t-1]).save(A/f"textures/item/{name}.png"); recipe(name,pat,key,comps); gives.append("give @s "+cmd(comps))
    put(D/f"advancement/gear/{name}.json",{"criteria":{"eat":{"trigger":M+"consume_item","conditions":{"item":{"predicates":{M+"custom_data":{"do_kit":t}}}}}},"rewards":{"function":f"deepoceans:gear/{name}"}})
    rp=json.loads((D/f"recipe/{name}.json").read_text()); rp["result"]["components"][M+"custom_data"]={"do_kit":t}; put(D/f"recipe/{name}.json",rp)
    gives[-1]+="" ; gives[-1]=gives[-1][:-1]+f",custom_data={{do_kit:{t}}}]"
    lines=[f"advancement revoke @s only deepoceans:gear/{name}"]
    for g,new in up[t]:
        lines.append(f"execute if items entity @s weapon.offhand *[minecraft:custom_data~{{do_gear:\"{g}\",do_tier:{t-1}}}] run return run function deepoceans:gear/up/{g}_{t}")
        put(D/f"function/gear/up/{g}_{t}.mcfunction",f"item replace entity @s weapon.offhand with {new}\nplaysound minecraft:block.smithing_table.use player @s ~ ~ ~ 1 1\n")
    refund=gives[-1].replace("give @s ","give @s ")
    lines+=[refund,'title @s actionbar "Hold the previous tier of gear in your off hand"']
    put(D/f"function/gear/{name}.mcfunction","\n".join(lines)+"\n")
put(D/"predicate/in_water.json",{"condition":M+"location_check","predicate":{"fluid":{"fluids":"#minecraft:water"}}})
has=lambda slot,g,t: f"execute as @a at @s if predicate deepoceans:in_water if items entity @s armor.{slot} *[minecraft:custom_data~{{do_gear:\"{g}\",do_tier:{t}}}] run effect give @s "
with (D/"function/tick.mcfunction").open("a") as f:
    f.write(has("head","dive_mask",3)+"minecraft:night_vision 12 0 true\n"+has("feet","flippers",3)+"minecraft:dolphins_grace 1 0 true\n")
with (D/"function/load.mcfunction").open("a") as f: f.write("scoreboard objectives add do_ping dummy\nscoreboard players set #40 do 40\n")
with (D/"function/items.mcfunction").open("a") as f: f.write("\n".join(gives)+"\n")
adv=json.loads((D/"advancement/recipes.json").read_text())
if "recipes" in adv.get("rewards",{}): adv["rewards"]["recipes"]+=recipes; put(D/"advancement/recipes.json",adv)
else: print("unlock file:",str(adv)[:300])
rows=["\n## Diving gear (crafted from vanilla materials)\n","| Result | Rows | Where |","|---|---|---|"]
for n,p,k in [(v[0],v[3],v[4]) for v in GEAR.values()]+[(v[0],v[1],v[2]) for v in KITS.values()]:
    rows.append(f"| {n} | "+" / ".join(f"`{r.replace(' ','.')}`" for r in p)+" | "+", ".join(f"{a} = {b.replace('_',' ')}" for a,b in k.items())+" |")
with open("RECIPES.md","a") as f: f.write("\n".join(rows)+"\n")
