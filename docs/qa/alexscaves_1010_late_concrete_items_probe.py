#!/usr/bin/env python3
"""Exact read-only discovery of bounded late item outer classes, 1.0.10."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path
from zipfile import ZipFile
from alexscaves_1010_armor_material_audit import ClassReader, canonical, digest, require, verify_artifact, SHA1, SHA256, SIZE
from alexscaves_1010_enchantable_item_probe import disassemble
from alexscaves_1010_four_items_downstream_250_probe import projection

ROOT = "com/github/alexmodguy/alexscaves/server/item/"
REG = ROOT + "ACItemRegistry"
TARGETS = {ROOT + x for x in ["SackOfSatingItem","SeekingArrowItem","SharpenedCandyCaneItem","SodaBottleRocketItem","SubmarineItem","SweetishFishBucketItem","tooltip/SackOfSatingTooltip"]}
FACTORIES = {
    "lambda$static$191": (ROOT + "SodaBottleRocketItem", "4dc589cd486b67dc65677e0388911cb53182ffdfb49ca2459bf226a07bb96d72"),
    "lambda$static$183": (ROOT + "SackOfSatingItem", "9dcd9c444f05df03a91cce7f516726bc079f55db87d018ef5a704b5d83365d9b"),
    "lambda$static$18": (ROOT + "SeekingArrowItem", "f8ce2e07f40753612f56ebe56edb49e12174a8c1042dbf16864db018597cf438"),
    "lambda$static$172": (ROOT + "SharpenedCandyCaneItem", "8566af6220458047a5bcd4b371172601c61fac9f8574338bf463d0220a9469f1"),
    "lambda$static$98": (ROOT + "SubmarineItem", "230455d831544af1585d3aa7b09b67eae3496a0ea6e124691121a4427c13f618"),
    "lambda$static$151": (ROOT + "SweetishFishBucketItem", "2cf146833c4613f3c6038bd925527e834d419dad1399b796fa484062d7341773"),
    "lambda$static$150": (ROOT + "SweetishFishBucketItem", "a90039a60a0bc10b2d11d2ccc0faa534b6c9e1bc6dc48daf9f42f409fae8a3d1"),
    "lambda$static$153": (ROOT + "SweetishFishBucketItem", "b679636ea7c47b3b75cebed47103963c4c5088e28c3e89d1d572e5bbea20c813"),
    "lambda$static$149": (ROOT + "SweetishFishBucketItem", "ef1b8448d9d33e5c71ab2d445960e3321419a7113df99662978c5bb17b49dfe2"),
    "lambda$static$152": (ROOT + "SweetishFishBucketItem", "55645415c36c0551bd0e31b7bafcc45d52cdd5d7ecd1107c5ed0e48e936b6d79"),
}
REG_SHA = "114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1"
ROSTER_SHA = "2296d31ecc7fabb375922b8ad23c7a25c3e969bdfd80d5e1aa602034ae5d62ed"
LIMITS = {"scope":"STATIC_DISCOVERY_ONLY","static_contract":"NOT_CERTIFIED",
          "mutating_hook":"NOT_VERIFIED","physical_qa":"NOT_TESTED","mutation":"NO_MUTATION",
          "provider_universe_closed":False,"semantic_magic_roots_delta":0,
          "resource_scope":"PATH_NAME_MATCH_ONLY","consumer_scope":"TYPED_REFS_AND_DIRECT_SITES_ONLY"}

def resource_match(path):
    return path.endswith(".json") and any(token in path.lower() for token in ("purple_soda_bottle_rocket","sack_of_sating","seeking_arrow","sharpened_candy_cane","submarine","sweetish_fish_blue_bucket","sweetish_fish_green_bucket","sweetish_fish_pink_bucket","sweetish_fish_red_bucket","sweetish_fish_yellow_bucket","sweetish_fish","soda_bottle_rocket"))

def inspect(jar,javap):
    verify_artifact(jar)
    classes={};consumers={};resources={}
    with ZipFile(jar) as z:
        paths=z.namelist()
        roster=sorted(p for p in paths if p.endswith(".class"))
        require(len(paths)==len(set(paths)) and len(roster)==1555,"publisher roster")
        require(digest(("\n".join(roster)+"\n").encode())==ROSTER_SHA,"class path roster pin")
        candidates={}
        for path in roster:
            rd=ClassReader(z.read(path))
            require(rd.name+".class"==path,"class identity")
            matches={}
            for target in sorted(TARGETS):
                refs=rd.typed_refs(target)
                if refs or rd.parent==target or target in rd.interfaces:
                    matches[target]={"refs":refs,"extends_directly":rd.parent==target,"implements_directly":target in rd.interfaces}
            if matches:candidates[rd.name]=matches
        require(1<=len(candidates)<=180,"typed consumer owner budget")
        for owner in sorted(TARGETS|{REG}):
            raw=z.read(owner+".class");rd=ClassReader(raw)
            require(rd.name==owner and rd.major==65,"owner identity")
            if owner==REG:require(digest(raw)==REG_SHA,"previous registry class pin")
            parsed=disassemble(jar,javap,owner)
            rows=[]
            for d in rd.methods:
                if owner==REG and d["name"] not in FACTORIES:continue
                key=(d["name"],d["descriptor"])
                if "code_sha256" not in d:
                    rows.append({"name":key[0],"descriptor":key[1],"executable":False})
                    continue
                require(key in parsed and bool(parsed[key]) and len(parsed[key])<=1200,"method scope")
                row=projection(rd,key,parsed[key],d);row["executable"]=True
                if owner==REG:
                    target,pin=FACTORIES[key[0]]
                    require(d["code_sha256"]==pin,"factory Code drift")
                    require(any(x["owner"]==target and x["opcode"]=="new" for x in row["type_operands"]),"factory target absent")
                rows.append(row)
            require(len(rows)<=100,"per-owner method budget")
            classes[owner]={"class_sha256":digest(raw),"parent":rd.parent,"interfaces":rd.interfaces,"fields":rd.fields,"methods":rows}
        require(len(classes[REG]["methods"])==len(FACTORIES),"factory roster")
        for owner,matches in sorted(candidates.items()):
            raw=z.read(owner+".class");rd=ClassReader(raw)
            parsed=disassemble(jar,javap,owner)
            sites=[]
            cp={x["index"] for v in matches.values() for x in v["refs"] if "index" in x and x["kind"] in {"field_reference","method_reference","interface_method_reference","class_constant"}}
            for key,body in sorted(parsed.items()):
                offsets=sorted(body);hits=[]
                for i,at in enumerate(offsets):
                    op,arg,_=body[at]
                    match=re.match(r"#(\d+)(?:\s|,|$)",arg)
                    if match and int(match[1]) in cp:
                        hits.append({"offset":at,"opcode":op,"constant":rd.resolve(int(match[1])),
                                     "window":[{"offset":q,"opcode":body[q][0],"operand":body[q][1],"symbol":body[q][2]} for q in offsets[max(0,i-6):i+7]]})
                if hits:
                    d=next(d for d in rd.methods if (d["name"],d["descriptor"])==key)
                    sites.append({"name":key[0],"descriptor":key[1],"code_sha256":d["code_sha256"],"sites":hits})
            consumers[owner]={"class_sha256":digest(raw),"parent":rd.parent,"interfaces":rd.interfaces,"typed_references":matches,"method_sites":sites}
        require(sum(len(s["sites"]) for v in consumers.values() for s in v["method_sites"])<=1200,"site budget")
        for path in sorted(p for p in paths if resource_match(p)):
            raw=z.read(path)
            require(len(raw)<=100000,"resource budget")
            resources[path]={"sha256":digest(raw),"size":len(raw),"decoded":json.loads(raw)}
        require(len(resources)<=180,"resource roster budget")
    require(sum(len(v["methods"]) for v in classes.values())<=320,"method budget")
    return {"schema":1,"artifact":{"sha1":SHA1,"sha256":SHA256,"size":SIZE},"class_roster_sha256":ROSTER_SHA,
            "classes":classes,"consumers":consumers,"resources":resources,"limits":LIMITS}

def self_test():
    require(len(TARGETS)==7 and len(FACTORIES)==10,"scope")
    require(resource_match("data/alexscaves/recipe/sack_of_sating.json"),"recipe")
    require(resource_match("assets/alexscaves/models/item/sack_of_sating.json"),"model")
    require(not resource_match("assets/alexscaves/textures/item/sack_of_sating.png"),"resource type")
    require(not resource_match("data/alexscaves/recipe/remote_detonator.json"),"unrelated")
    require(resource_match("data/alexscaves/recipe/purple_soda_bottle_rocket.json"),"second matching resource")
    require(len({target for target, _ in FACTORIES.values()})==6,"target roster")
    require(LIMITS["mutation"]=="NO_MUTATION" and LIMITS["static_contract"]=="NOT_CERTIFIED","policy")
    print("PASS eight scope and policy checks")


# Optional continuation; the historical sealed report stays unchanged.
def inspect_remaining(jar,javap):
    from alexscaves_1010_nuclear_explosion_effect_probe import bootstrap
    from alexscaves_1010_primordial_soup_probe import goal_record
    from alexscaves_1010_armor_material_audit import AuditError
    verify_artifact(jar)
    server=ROOT.rsplit("item/",1)[0]
    er=server+"entity/ACEntityRegistry"
    tag=server+"misc/ACTagRegistry"
    compat=server+"misc/ACCompat"
    fields={"SEA_PIG","TRILOCARIS","TRIPODFISH","SWEETISH_FISH"}
    transport={"<init>","mobInteract","interact","getBucketItemStack","saveToBucketTag","loadFromBucketTag","setFromBucket","fromBucket","getPickupSound","addAdditionalSaveData","readAdditionalSaveData","defineSynchedData","requiresCustomPersistence","removeWhenFarAway","finalizeSpawn","createAttributes","getGummyColor","setGummyColor"}
    tags={"RESTRICTED_FROM_SACK_OF_SATING","EXPLODES_SACK_OF_SATING"}
    ids={"alexscaves:"+n.lower() for n in fields}
    ids.update("alexscaves:"+n for n in ["sea_pig_bucket","trilocaris_bucket","tripodfish_bucket","sweetish_fish_blue_bucket","sweetish_fish_green_bucket","sweetish_fish_pink_bucket","sweetish_fish_red_bucket","sweetish_fish_yellow_bucket","sack_of_sating","serene_salad"])
    out={"scope":"BOUNDED_TRANSPORT_AND_FOOD_DISCOVERY_ONLY","mutation":"NO_MUTATION","static_contract":"NOT_CERTIFIED","physical_qa":"NOT_TESTED","classes":{},"registry_sites":{},"resources":{},"external_lineage":{}}
    with ZipFile(jar) as z:
        paths=z.namelist();roster=sorted(p for p in paths if p.endswith(".class"))
        require(len(paths)==len(set(paths)) and len(roster)==1555,"remaining roster")
        require(digest(("\n".join(roster)+"\n").encode())==ROSTER_SHA,"remaining roster digest")
        entries=set(roster);cache={};selected={}
        def load(owner):
            if owner not in cache:
                require(owner+".class" in entries,"remaining owner "+owner)
                raw=z.read(owner+".class");rd=ClassReader(raw)
                require(rd.name==owner and rd.major==65,"remaining class identity")
                cache[owner]=(rd,digest(raw),disassemble(jar,javap,owner))
            return cache[owner]
        def add(owner,key):
            rd,_,bodies=load(owner)
            if any((m["name"],m["descriptor"])==key and "code_sha256" in m for m in rd.methods):
                require(key in bodies and 0<len(bodies[key])<=5000,"remaining method budget "+owner+str(key))
                selected.setdefault(owner,set()).add(key)
        def select(owner,names,predicate=lambda n:False):
            rd,_,_=load(owner)
            for m in rd.methods:
                if m["name"] in names or predicate(m["name"]):
                    add(owner,(m["name"],m["descriptor"]))
        def named_owner(basename):
            matches=[p[:-6] for p in roster if p.endswith("/"+basename+".class")]
            require(len(matches)==1,"unique candidate "+basename)
            return matches[0]
        def sites(owner,fields,width):
            rd,_,bodies=load(owner);body=bodies[("<clinit>","()V")];offsets=sorted(body);rows={}
            for i,at in enumerate(offsets):
                op,arg,_=body[at]
                m=re.match(r"#(\d+)(?:\s|,|$)",arg)
                if op!="putstatic" or not m:continue
                v=rd.resolve(int(m[1]))
                if not isinstance(v,list) or len(v)!=3 or v[0]!=9 or v[1]!=owner or v[2][1] not in fields:continue
                field=v[2][1]
                require(field not in rows,"duplicate registry write "+field)
                win={q:body[q] for q in offsets[max(0,i-width):i+1]}
                rows[field]={"offset":at,"window":[[q,*b] for q,b in win.items()],"bootstrap":bootstrap(rd,win)}
            require(set(rows)==fields,"missing registry write "+owner)
            out["registry_sites"][owner]=rows
            return rows
        for field,rec in sorted(sites(er,fields,4).items()):
            handles=[h for b in rec["bootstrap"] for h in b["handles"] if h["owner"]==er and h["kind"]==6 and h["descriptor"]=="()Lnet/minecraft/world/entity/EntityType;"]
            require(len(handles)==1,"entity factory "+field)
            h=handles[0];key=(h["name"],h["descriptor"]);add(er,key)
            rd,_,bodies=load(er)
            constructors=[h for b in bootstrap(rd,bodies[key]) for h in b["handles"]
                          if h["kind"]==8 and h["name"]=="<init>" and h["descriptor"]=="(Lnet/minecraft/world/entity/EntityType;Lnet/minecraft/world/level/Level;)V" and h["owner"]+".class" in entries]
            require(len(constructors)==1,"entity constructor "+field)
            cursor=constructors[0]["owner"];visited=set()
            rec["entity_owner"]=cursor
            while cursor and cursor+".class" in entries:
                require(cursor not in visited and len(visited)<12,"transport lineage")
                visited.add(cursor)
                select(cursor,transport,lambda n:"bucket" in n.lower())
                cursor=load(cursor)[0].parent
            out["external_lineage"][field]=cursor
        ir,_,irb=load(REG)
        factories={"lambda$static$88","lambda$static$28","lambda$static$84","lambda$static$149","lambda$static$150","lambda$static$151","lambda$static$152","lambda$static$153"}
        select(REG,factories)
        require({k[0] for k in selected[REG]}==factories,"bucket factory roster")
        for key in sorted(selected[REG]):
            for b in bootstrap(ir,irb[key]):
                for h in b["handles"]:
                    if h["kind"]==6 and h["owner"]==REG and h["descriptor"].endswith("Lnet/minecraft/world/level/material/Fluid;"):
                        add(REG,(h["name"],h["descriptor"]))
        fr=named_owner("ACFluidRegistry")
        rd,_,_=load(fr)
        soda={m["name"] for m in rd.fields if "PURPLE_SODA" in m["name"]}
        require(bool(soda),"soda fields")
        for rec in sites(fr,soda,8).values():
            for b in rec["bootstrap"]:
                for h in b["handles"]:
                    if h["kind"]==6 and h["owner"]==fr:add(fr,(h["name"],h["descriptor"]))
        select(fr,set(),lambda n:"soda" in n.lower())
        select(ROOT+"ModFishBucketItem",{"<init>","checkExtraContent","spawnFish","addExtraAttributes"})
        select(ROOT+"SweetishFishBucketItem",{"<init>","addExtraAttributes"})
        sites(tag,tags,8)
        select(compat,{"getTag","getOrCreateTag","setTag","isEdible","returnsBowl","food","nutrition","createEntity"})
        for basename,terms,names in (
            ("AtlatitanEntity",("rideable","passenger"),{"onFeedMixture","mobInteract","tick","addAdditionalSaveData","readAdditionalSaveData","defineSynchedData"}),
            ("TremorsaurusEntity",("tameattempt",),{"onFeedMixture","addAdditionalSaveData","readAdditionalSaveData","defineSynchedData"}),
            ("VallumraptorEntity",("relaxed","command"),{"onFeedMixture","mobInteract","tick","addAdditionalSaveData","readAdditionalSaveData","defineSynchedData"})):
            select(named_owner(basename),names,lambda n:any(t in n.lower() for t in terms))
        require(len(selected)<=35 and sum(map(len,selected.values()))<=240,"remaining selection budget")
        for owner,keys in sorted(selected.items()):
            rd,sha,bodies=load(owner);rows=[]
            for key in sorted(keys):
                decl=next(m for m in rd.methods if (m["name"],m["descriptor"])==key)
                try:row=projection(rd,key,bodies[key],decl)
                except AuditError:row=goal_record(rd,key,bodies[key])
                rows.append(row)
            out["classes"][owner]={"class_sha256":sha,"parent":rd.parent,"interfaces":rd.interfaces,"declarations":rd.methods,"methods":rows}
        def contains(v):
            if isinstance(v,str):return v in ids
            if isinstance(v,list):return any(contains(x) for x in v)
            if isinstance(v,dict):return any(k in ids or contains(x) for k,x in v.items())
            return False
        for path in sorted(p for p in paths if p.startswith("data/") and p.endswith(".json")):
            raw=z.read(path)
            named=any(t.lower() in path.lower() for t in tags) or any(path.endswith("/"+n.lower()+".json") for n in fields)
            if not named and not any(x.encode() in raw for x in ids):continue
            value=json.loads(raw)
            if named or contains(value):
                require(len(raw)<=1500000,"remaining resource budget")
                out["resources"][path]={"sha256":digest(raw),"decoded":value}
        require(len(out["resources"])<=180,"remaining resource roster")
    return out


# Small remaining dependency closure; do not alter either sealed report.
def inspect_tail(jar,javap):
    verify_artifact(jar)
    from alexscaves_1010_primordial_soup_probe import goal_record
    from alexscaves_1010_armor_material_audit import AuditError
    with ZipFile(jar) as z:
        paths=z.namelist();roster=sorted(p for p in paths if p.endswith(".class"))
        require(len(paths)==len(set(paths)) and len(roster)==1555,"tail roster")
        require(digest(("\n".join(roster)+"\n").encode())==ROSTER_SHA,"tail roster digest")
        selected={"PurpleSodaFluidType":None,"GummyColors":{"fromOrdinal","<clinit>"},
                  "SweetishFishEntity$2":{"<clinit>"},"ACCompat":{"lambda$returnsBowl$3"}}
        out={}
        for basename,names in sorted(selected.items()):
            owners=[p[:-6] for p in roster if p.endswith("/"+basename+".class")]
            require(len(owners)==1,"tail owner "+basename)
            owner=owners[0];raw=z.read(owner+".class");rd=ClassReader(raw)
            require(rd.name==owner and rd.major==65,"tail identity")
            bodies=disassemble(jar,javap,owner)
            keys={(d["name"],d["descriptor"]) for d in rd.methods if "code_sha256" in d and (names is None or d["name"] in names)}
            require(bool(keys) and len(keys)<=40 and keys<=set(bodies),"tail selection "+owner)
            if names is not None:require({k[0] for k in keys}==names,"tail required members "+owner)
            methods=[]
            for key in sorted(keys):
                d=next(m for m in rd.methods if (m["name"],m["descriptor"])==key)
                require(0<len(bodies[key])<=1000,"tail method budget")
                try:row=projection(rd,key,bodies[key],d)
                except AuditError:row=goal_record(rd,key,bodies[key])
                methods.append(row)
            out[owner]={"class_sha256":digest(raw),"parent":rd.parent,"declarations":rd.methods,"methods":methods}
        return {"scope":"TARGETED_TAIL_DISCOVERY_ONLY","mutation":"NO_MUTATION","classes":out}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--jar",type=Path);p.add_argument("--output",type=Path)
    p.add_argument("--javap",default="javap");p.add_argument("--self-test",action="store_true")
    p.add_argument("--remaining-output",type=Path)
    p.add_argument("--tail-output",type=Path)
    a=p.parse_args()
    if a.self_test:self_test()
    else:
        require(a.jar is not None and a.output is not None and not a.output.exists(),"write once")
        report=inspect(a.jar,a.javap);raw=canonical(report).encode()
        require(len(raw)<=8000000,"report byte budget")
        a.output.parent.mkdir(parents=True,exist_ok=True)
        with a.output.open("xb") as f:f.write(raw)
        print("REPORT_SHA256",digest(raw),"BYTES",len(raw))
        for owner,row in report["classes"].items():
            print("OWNER",owner,row["class_sha256"],"PARENT",row["parent"],"METHODS",len(row["methods"]))
            for method in row["methods"]:print("SEMANTIC",json.dumps({"owner":owner,**method},sort_keys=True))
        for owner,row in report["consumers"].items():
            print("CONSUMER",json.dumps({"owner":owner,**row},sort_keys=True))
        for path,row in report["resources"].items():print("RESOURCE",json.dumps({"path":path,**row},sort_keys=True))
        print("DISCOVERY_ONLY NO_MUTATION")
        if a.remaining_output:
            report=inspect_remaining(a.jar,a.javap);data=canonical(report).encode()
            require(len(data)<=12000000,"remaining report budget")
            with a.remaining_output.open("xb") as f:f.write(data)
            print("REMAINING_REPORT_SHA256",digest(data),"BYTES",len(data))
            for owner,row in report["classes"].items():
                print("REMAINING_OWNER",json.dumps({"owner":owner,"parent":row["parent"],"class_sha256":row["class_sha256"],"declarations":row["declarations"]},sort_keys=True))
                for method in row["methods"]:print("REMAINING_METHOD",json.dumps({"owner":owner,**method},sort_keys=True))
            for owner,row in report["registry_sites"].items():print("REMAINING_REGISTRY",json.dumps({"owner":owner,**row},sort_keys=True))
            for path,row in report["resources"].items():print("REMAINING_RESOURCE",json.dumps({"path":path,**row},sort_keys=True))
            print("REMAINING_EXTERNAL_LINEAGE",json.dumps(report["external_lineage"],sort_keys=True))
            print("END_REMAINING_DISCOVERY NO_MUTATION")
        if a.tail_output:
            report=inspect_tail(a.jar,a.javap);data=canonical(report).encode()
            require(len(data)<=1000000,"tail report budget")
            with a.tail_output.open("xb") as f:f.write(data)
            print("TAIL_REPORT_SHA256",digest(data),"BYTES",len(data))
            for owner,row in report["classes"].items():
                print("TAIL_OWNER",json.dumps({"owner":owner,"parent":row["parent"],"class_sha256":row["class_sha256"],"declarations":row["declarations"]},sort_keys=True))
                for method in row["methods"]:print("TAIL_METHOD",json.dumps({"owner":owner,**method},sort_keys=True))
            print("END_TAIL_DISCOVERY NO_MUTATION")
