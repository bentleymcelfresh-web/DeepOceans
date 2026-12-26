"""Deep Oceans creative menu (a dialog) and creative versions of the items. Safe to rerun."""
import json,glob,pathlib,re
D=pathlib.Path("src/data/deepoceans"); F=D/"function/creative"; M="minecraft:"
def put(p,t):
    p.parent.mkdir(parents=True,exist_ok=True); p.write_text(t if isinstance(t,str) else json.dumps(t,indent=1))
def split(s):
    out=[];d=0;q=False;cur=""
    for c in s:
        if c=='"': q=not q
        if not q:
            d+=c in "[{"; d-=c in "]}"
            if c=="," and d==0: out.append(cur);cur="";continue
        cur+=c
    return out+[cur]
def val(v):
    try: return json.loads(v)
    except ValueError: return v
def cmd(iid,c,n=1):
    return f"give @s {iid}["+",".join(f"{k}={v if isinstance(v,str) and v.startswith('{') else json.dumps(v)}" for k,v in c.items())+f"] {n}"
items={}
for l in (D/"function/items.mcfunction").read_text().splitlines():
    m=re.match(r"give @s (\S+?)\[(.*)\]$",l)
    if m:
        c={k.replace(M,""):val(v) for k,v in (x.split("=",1) for x in split(m[2]))}
        items[c["item_model"].split(":")[1]]=(m[1],c)
for f in glob.glob(str(D/"recipe/**/*.json"),recursive=True):
    r=json.load(open(f)).get("result",{}); c={k.replace(M,""):v for k,v in r.get("components",{}).items()}
    if "item_model" in c: items.setdefault(c["item_model"].split(":")[1],(r["id"],c))
def attr(t,a,slot,op="add_value"):
    return {"type":M+t,"id":f"deepoceans:cr_{t}_{slot}","amount":a,"operation":op,"slot":slot}
def creative(c):
    c=dict(c); c["item_name"]="Creative "+c["item_name"]; c.update(rarity="epic",enchantment_glint_override=True)
    c.pop("max_damage",None); c.pop("damage",None); return c
def addattr(c,new):
    have={a["type"] for a in new}
    c["attribute_modifiers"]=[a for a in c.get("attribute_modifiers",[]) if a["type"] not in have]+new
cats={k:[] for k in ("tools","armor","diving","food","materials")}
for key,(iid,c0) in sorted(items.items()):
    c=creative(c0); n=1
    slot=next((s for w,s in (("helmet","head"),("mask","head"),("chestplate","chest"),("tank","chest"),("leggings","legs"),("swimsuit","legs"),("boots","feet"),("flippers","feet")) if w in key),None)
    if re.search("_(sword|axe|pickaxe|shovel|hoe)$",key):
        cat="tools"
        addattr(c,[attr("attack_damage",1000,"mainhand"),attr("attack_speed",40,"mainhand"),attr("block_interaction_range",20,"mainhand"),
                   attr("entity_interaction_range",12,"mainhand"),attr("sweeping_damage_ratio",1,"mainhand")])
        c["tool"]={"default_mining_speed":1000.0,"damage_per_block":0,"rules":[{"blocks":"#minecraft:mineable/"+kind,"speed":1000.0,"correct_for_drops":True} for kind in ("pickaxe","axe","shovel","hoe")]}
    elif re.match("(dive_mask|oxygen_tank|swimsuit|flippers|propeller|sonar|upgrade_kit)_",key):
        if not key.endswith("_3") or key.startswith("upgrade"): continue  # tier 3 is the base of each creative gear
        cat="diving"; c["item_name"]=c["item_name"].replace("Abyssal ","")
        if slot:
            extra={"head":[attr("submerged_mining_speed",20,"head")],"chest":[attr("oxygen_bonus",1000,"chest"),attr("max_health",100,"chest")],
                   "legs":[attr("water_movement_efficiency",1,"legs")],"feet":[attr("movement_speed",9,"feet","add_multiplied_total"),attr("water_movement_efficiency",1,"feet")]}
            addattr(c,extra[slot]); c["custom_data"]={**c["custom_data"],"do_cr":slot}
    elif slot:
        cat="armor"
        addattr(c,[attr("armor",30,slot),attr("armor_toughness",20,slot),attr("max_health",40,slot),attr("knockback_resistance",1,slot)])
        c["custom_data"]={"do_cr":slot}
    elif "food" in c or "consumable" in c:
        cat="food"; n=64
        fx=[{"id":M+e,"duration":72000,"amplifier":a} for e,a in (("strength",9),("speed",4),("resistance",4),("regeneration",4),("water_breathing",0),("night_vision",0),("haste",4))]
        c["consumable"]={"consume_seconds":0.2,"on_consume_effects":[{"type":M+"apply_effects","effects":fx}]}
        c["food"]={"nutrition":20,"saturation":40,"can_always_eat":True}
    elif key=="tide_charm":
        cat="diving"; c["custom_data"]={"do_cr":"god"}; c["item_name"]="Creative Tide Charm (off hand)"
    else: cat="materials"; n=64
    cats[cat].append(cmd(iid,c,n))
# extra powers: name, model, lore, components
def extra(name,model,lore,cd,ats=(),use=False):
    c={"item_model":"deepoceans:"+model,"item_name":name,"max_stack_size":1,"rarity":"epic","enchantment_glint_override":True,"custom_data":cd,"lore":[lore]}
    if ats: c["attribute_modifiers"]=list(ats)
    if use: c["consumable"]={"consume_seconds":100000,"animation":"none","has_consume_particles":False}
    return cmd(M+"flower_banner_pattern",c)
X=[]
X.append(extra("God Charm","tide_charm","Off hand: no damage, air, food, fire immunity",{"do_cr":"god"}))
X.append(extra("10x Speed Fin","flippers_3","Off hand: 10x walking, fast swimming",{"do_cr":"fast"},[attr("movement_speed",9,"offhand","add_multiplied_total"),attr("water_movement_efficiency",1,"offhand"),attr("step_height",1,"offhand")]))
X.append(extra("Kraken Leap Charm","jelly_gel","Off hand: huge jumps, no fall damage",{"do_cr":"leap"},[attr("jump_strength",1,"offhand"),attr("safe_fall_distance",1000,"offhand")]))
X.append(extra("Giant Heart","leviathan_heart","Off hand: become a giant",{"do_cr":"size"},[attr("scale",4,"offhand"),attr("step_height",2,"offhand")]))
X.append(extra("Shrinking Pearl","abyss_pearl","Off hand: become tiny",{"do_cr":"size"},[attr("scale",-0.75,"offhand")]))
X.append(extra("Long Arm","trench_fang","Hold: reach 60 blocks",{"do_cr":"reach"},[attr("block_interaction_range",60,"mainhand"),attr("entity_interaction_range",60,"mainhand")]))
powers={"storm":("Storm Caller","sonar_3","Hold right click: lightning where you look"),
        "nuke":("Cannon of the Deep","propeller_3","Hold right click: explosion where you look"),
        "erase":("Sea Cleanser","sea_scale","Hold right click: slay mod creatures within 64"),
        "sink":("Ship Sinker","trench_fang","Hold right click: sink pirate ships within 64"),
        "dash":("Torpedo Charm","swimsuit_3","Hold right click: fly where you look")}
for k,(n,m,l) in powers.items():
    X.append(extra(n,m,l,{"do_power":k},use=True))
    put(D/f"advancement/creative/{k}.json",{"criteria":{"use":{"trigger":M+"using_item","conditions":{"item":{"predicates":{M+"custom_data":{"do_power":k}}}}}},"rewards":{"function":f"deepoceans:creative/power/{k}"}})
boom="particle minecraft:explosion_emitter ~ ~ ~ 2 2 2 0 6 force\nplaysound minecraft:entity.generic.explode player @a ~ ~ ~ 4 0.7\nexecute as @e[type=!minecraft:player,distance=..8] run damage @s 1000 minecraft:explosion"
put(F/"ray.mcfunction","scoreboard players add #ray do_sid 1\nexecute if score #ray do_sid matches 100.. run return run function deepoceans:creative/impact\nexecute unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:water run return run function deepoceans:creative/impact\nparticle minecraft:end_rod ~ ~ ~ 0 0 0 0 1 force\nexecute positioned ^ ^ ^1 run function deepoceans:creative/ray\n")
put(F/"impact.mcfunction","execute if score #mode do_sid matches 1 run summon minecraft:lightning_bolt\nexecute if score #mode do_sid matches 2 run function deepoceans:creative/boom\n")
put(F/"boom.mcfunction",boom+"\n")
body={"storm":["scoreboard players set #mode do_sid 1","scoreboard players set #ray do_sid 0","execute at @s anchored eyes positioned ^ ^ ^3 run function deepoceans:creative/ray"],
 "nuke":["scoreboard players set #mode do_sid 2","scoreboard players set #ray do_sid 0","execute at @s anchored eyes positioned ^ ^ ^3 run function deepoceans:creative/ray"],
 "erase":["execute at @s as @e[tag=do_base,distance=..64] at @s run damage @s 100000"],
 "sink":["execute at @s as @e[type=minecraft:item_display,tag=do_ship,distance=..64] run scoreboard players set @s do_hp 0"],
 "dash":["execute at @s anchored eyes positioned ^ ^ ^1.5 if block ~ ~ ~ #minecraft:air run return run tp @s ^ ^ ^1.2","execute at @s anchored eyes positioned ^ ^ ^1.5 if block ~ ~ ~ minecraft:water run tp @s ^ ^ ^1.2"]}
for k,L in body.items():
    every=[] if k=="dash" else ["execute store result score @s do_cool run time query gametime","scoreboard players operation @s do_cool %= #ten do_sid","execute unless score @s do_cool matches 0 run return 0"]
    put(F/f"power/{k}.mcfunction","\n".join([f"advancement revoke @s only deepoceans:creative/{k}"]+every+L)+"\n")
# worn effects
def worn(v,fx): return [f"execute as @a if items entity @s {s} *[minecraft:custom_data~{{do_cr:\"{v}\"}}] run effect give @s minecraft:{e} 12 {a} true" for s in ("armor.*","weapon.offhand") for e,a in fx]
T=worn("god",[("resistance",4),("regeneration",4),("saturation",0),("water_breathing",0),("fire_resistance",0),("night_vision",0),("conduit_power",0)])
T+=worn("head",[("night_vision",0),("water_breathing",0)])+worn("chest",[("water_breathing",0),("regeneration",4)])+worn("legs",[("dolphins_grace",0),("resistance",4)])+worn("feet",[("dolphins_grace",0)])+worn("fast",[("dolphins_grace",0)])
# menu
def btn(label,act): return {"label":label,"width":200,"action":act}
def run(n): return {"type":M+"run_command","command":f"/trigger do_menu set {n}"}
gives={"Tools and weapons":cats["tools"],"Armor":cats["armor"],"Diving gear":cats["diving"],"Food":cats["food"],"Materials":cats["materials"],"Power items":X,
       "Creature eggs":["function deepoceans:eggs/creatures"],"Giant eggs":["function deepoceans:eggs/giants"]}
buttons=[]; n=0
for title,L in gives.items():
    n+=1; put(F/f"give/{n}.mcfunction","\n".join(L)+"\n"); buttons.append(btn(title,run(n)))
    T.append(f"execute as @a[scores={{do_menu={n}}},gamemode=creative] run function deepoceans:creative/give/{n}")
for k in ("gold","blackbeard","scarlet","ghost","rover"):
    n+=1; buttons.append(btn(f"Summon {k} pirate ship",run(n)))
    T.append(f"execute as @a[scores={{do_menu={n}}},gamemode=creative] at @s rotated ~ 0 positioned ^ ^ ^30 run function deepoceans:pirates/summon/{k}")
T+=["execute as @a[scores={do_menu=1..},gamemode=!creative] run tellraw @s \"Switch to creative mode to use the Deep Oceans menu.\"",
    "scoreboard players set @a do_menu 0","scoreboard players enable @a do_menu"]
put(F/"tick.mcfunction","\n".join(T)+"\n")
put(D/"dialog/creative.json",{"type":M+"multi_action","title":"Deep Oceans Creative","columns":2,"actions":buttons,"exit_action":{"label":"Close"}})
for tag in ("pause_screen_additions","quick_actions"):
    put(pathlib.Path(f"src/data/minecraft/tags/dialog/{tag}.json"),{"values":["deepoceans:creative"]})
for name,line in (("tick","function deepoceans:creative/tick"),("load","scoreboard objectives add do_menu trigger\nscoreboard objectives add do_cool dummy\nscoreboard players set #ten do_sid 10")):
    p=D/f"function/{name}.mcfunction"; t=p.read_text()
    if line not in t: p.write_text(t.rstrip()+"\n"+line+"\n")
print({k:len(v) for k,v in gives.items()}); print(cats["materials"][:1])
