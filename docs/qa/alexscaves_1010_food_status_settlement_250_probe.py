#!/usr/bin/env python3
"""Read-only exact chocolate consumption and status/phantom event boundaries.
Distributed server classes, not physical consumption or accepted effects.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

from alexscaves_1010_armor_material_audit import ClassReader, canonical, digest, require, verify_artifact, SHA1, SHA256, SIZE
from alexscaves_1010_enchantable_item_probe import disassemble, summarize
from alexscaves_1010_galena_211248_spawn_denial_guards_probe import analyze
from alexscaves_1010_nuclear_explosion_effect_probe import bootstrap, numeric, MATH
from alexscaves_1010_destroyed_item_engine_reference import verify_artifact as verify_universal

MC = "net/minecraft/"
NF = "net/neoforged/neoforge/"
P = "com/github/alexmodguy/alexscaves/server/"
HOT=P+"item/HotChocolateBottleItem"
BOTTLE=P+"item/DrinkableBottledItem"
LIVING=MC+"world/entity/LivingEntity"
PLAYER=MC+"world/entity/player/Player"
FOOD=MC+"world/food/FoodProperties"
HOOKS=NF+"event/EventHooks"
COMMON=NF+"common/CommonHooks"
PHANTOM=NF+"event/entity/player/PlayerSpawnPhantomsEvent"
EFFECT=NF+"event/entity/living/MobEffectEvent"
STAT=NF+"event/StatAwardEvent"
PIN = {
    HOT:"69f1d7676c60ede59dc3cb552b7877914d95fa94b89e6d8ce753bdec41191d39",
    BOTTLE:"2d51cafe21c91f964887b30b3ebf262bd8d5944d0879fd08df668623763bd713",
    LIVING:"52130dfb8dc4b5c48ec1ef12bf19b40ff29f6e38fc25b02b94202553f75ce5f4",
    HOOKS:"f810377f87c95c04bb4de7a7ac68e8f4862f9ca33a34cc74e067e65e2a92d66b",
    COMMON:"86c8a56c77fff474bf4fe90f0354ad32698f018b5e19dc52a2725ee5ff96c73e",
    MC+"stats/StatsCounter":"e769405f3dd11b371e307efe0e55cb60f59a6190cb3f501fcd1eb50f6c48a449",
}
UNIVERSAL_SHA="1f9cc68fe9ec0416475d34ce76e95a696b9721d5d338168563dab0632c3d2956"
UNIVERSAL_SIZE=3551255
ALL_BODIES={HOT,BOTTLE,PHANTOM,STAT,EFFECT+"$Applicable",EFFECT+"$Added",EFFECT+"$Remove",FOOD+"$PossibleEffect"}
SELECTED={
    P+"item/SackOfSatingItem":{"overrideOtherStackedOnMe","calculateWholeStackHungerValue"},
    P+"item/ACFoods":{"lambda$static$39"},
    MC+"world/item/Item":{"finishUsingItem","use","getFoodProperties"},
    MC+"world/item/ItemUtils":{"startUsingInstantly"},
    MC+"world/item/ItemStack":{"finishUsingItem","consume","getFoodProperties","use"},
    LIVING:{"eat","addEatEffect","completeUsingItem","startUsingItem","addEffect","removeEffect"},
    PLAYER:{"eat","addItem","drop"},
    MC+"world/food/FoodData":{"eat","add"},
    FOOD:{"eatDurationTicks","<init>"},
    NF+"common/extensions/IItemExtension":{"getFoodProperties"},
    NF+"common/extensions/IItemStackExtension":{"getFoodProperties"},
    HOOKS:{"onEffectRemoved","onStatAward","firePlayerSpawnPhantoms","onItemUseFinish","onItemUseStart","onItemUseTick"},
    COMMON:{"canMobEffectBeApplied"},
    MC+"stats/StatsCounter":{"getValue","setValue"},
    MC+"stats/ServerStatsCounter":{"setValue"},
    MC+"server/level/ServerPlayer":{"resetStat"},
    MC+"world/damagesource/DamageSources":{"thrown","source"},
    MC+"world/damagesource/DamageSource":{"<init>","getEntity","getDirectEntity","isIndirect"},
    MC+"world/effect/MobEffectInstance":{"<init>","update","isShorterDurationThan","getDuration","getAmplifier","mapDuration"},
}
REQUIRED={
    HOT:{"<init>","finishUsingItem"},
    BOTTLE:{"<init>","finishUsingItem","getUseDuration","use"},
    P+"item/ACFoods":{"lambda$static$39"},
    MC+"world/item/Item":{"finishUsingItem"},
    MC+"world/item/ItemUtils":{"startUsingInstantly"},
    MC+"world/item/ItemStack":{"consume"},
    LIVING:{"eat","addEatEffect","completeUsingItem","addEffect","removeEffect"},
    PLAYER:{"eat"},
    MC+"world/food/FoodData":{"eat"},
    FOOD+"$PossibleEffect":{"effect"},
    HOOKS:{"onEffectRemoved","onStatAward","firePlayerSpawnPhantoms","onItemUseFinish"},
    COMMON:{"canMobEffectBeApplied"},
    PHANTOM:{"shouldSpawnPhantoms","getPhantomsToSpawn","getResult"},
    STAT:{"getStat","getValue"},
    MC+"world/damagesource/DamageSources":{"thrown","source"},
}
LIMITS={"static_contract":"NOT_CERTIFIED","mutating_hook":"NOT_VERIFIED","physical_qa":"NOT_TESTED",
        "mutation":"NO_MUTATION","provider_universe_closed":False,"semantic_magic_roots_delta":0,
        "actual_food_and_container_settlement":"NOT_VERIFIED","actual_effect_acceptance":"NOT_VERIFIED",
        "actual_phantom_spawn":"NOT_VERIFIED","runtime_loaded_bytes":"NOT_OBSERVED"}
def selected(owner,name):
    return owner in ALL_BODIES or name in SELECTED.get(owner,())


# Supplemental causal selection on the same pinned distributed artifacts.
# Candidate names are discovery selectors, not assertions of presence.
REMAINING_ENGINE = {
    MC+"world/inventory/AbstractContainerMenu":{"clicked","doClick","tryItemClickBehaviourOverride"},
    MC+"world/inventory/Slot":{"mayPlace","mayPickup","allowModification","setChanged","safeTake","safeInsert"},
    MC+"world/entity/player/Inventory":{"add","addResource","getSlotWithRemainingSpace","getFreeSlot"},
    PLAYER:{"canEat","attack","getAttackStrengthScale","getCurrentItemAttackStrengthDelay"},
    MC+"world/food/FoodConstants":{"saturationByModifier"},
    MC+"world/item/ItemStack":{"overrideStackedOnOther","overrideOtherStackedOnMe","hurtEnemy","getAttributeModifiers","forEachModifier"},
    MC+"world/item/Item":{"overrideStackedOnOther","overrideOtherStackedOnMe","hurtEnemy","getDefaultAttributeModifiers"},
    LIVING:{"knockback","getAttributeValue","setHealth"},
    MC+"world/entity/ai/attributes/AttributeInstance":{"calculateValue"},
    MC+"world/entity/projectile/AbstractArrow":{"<init>","tick","canHitEntity","onHitEntity","onHitBlock","tickDespawn","addAdditionalSaveData","readAdditionalSaveData","playerTouch","tryPickup","getPickupItem","getBaseDamage"},
    MC+"world/entity/projectile/Projectile":{"setOwner","getOwner","ownedBy","canHitEntity","shoot","shootFromRotation","addAdditionalSaveData","readAdditionalSaveData"},
    MC+"world/item/ProjectileWeaponItem":{"createProjectile","useAmmo","draw","shoot","shootProjectile"},
    MC+"world/item/BowItem":{"releaseUsing","getPowerForTime","shootProjectile","getAllSupportedProjectiles"},
    MC+"world/item/CrossbowItem":{"performShooting","shootProjectile","tryLoadProjectiles","releaseUsing","getAllSupportedProjectiles"},
    MC+"world/item/ArrowItem":{"createArrow","asProjectile"},
    MC+"world/item/BlockItem":{"useOn","place","getPlacementState","canPlace","placeBlock"},
    MC+"world/level/block/FallingBlock":{"tick","onPlace","updateShape","isFree"},
    COMMON:{"onPlayerTossEvent"},
    NF+"common/extensions/IItemExtension":{"getDefaultAttributeModifiers","onLeftClickEntity"},
}
REMAINING_NATIVE = {
    "ACCompat":{"itemAttributes","getInt","getDouble"},
    "GammaroachEntity":{"mobInteract","isFed","setFed","tick","aiStep","defineSynchedData","addAdditionalSaveData","readAdditionalSaveData","registerGoals","canAttack"},
    "SubmarineEntity":{"tick"},
    "NuclearFurnaceBlockEntity":{"destroyWhileCritical","tick","canFitInResultSlot"},
    "AcidFluidType":{"onVaporize"},
    "TremorzillaEntity":{"createEggBeddingBlockState","mobInteract"},
    "BrainiacEntity":{"dropEquipment"},
    "BrainiacEntity$PickupBarrelGoal":{"isValidTarget","tick","canUse","canContinueToUse","stop"},
}
REMAINING_REQUIRED = {
    MC+"world/inventory/AbstractContainerMenu":{"doClick"},
    PLAYER:{"attack"},
    MC+"world/entity/projectile/AbstractArrow":{"onHitEntity"},
}
def remaining_scope(mod):
    selected_map={owner:set(names) for owner,names in REMAINING_ENGINE.items()}
    roster=sorted(p for p in mod.namelist() if p.endswith(".class"))
    require(len(roster)==1555,"remaining publisher roster")
    require(digest(("\n".join(roster)+"\n").encode())=="2296d31ecc7fabb375922b8ad23c7a25c3e969bdfd80d5e1aa602034ae5d62ed","remaining publisher roster pin")
    unresolved={}
    for basename,names in sorted(REMAINING_NATIVE.items()):
        hits=[p[:-6] for p in roster if p.endswith("/"+basename+".class")]
        if len(hits)!=1:
            unresolved[basename]=hits
            continue
        selected_map[hits[0]]=set(names)
    require(len(selected_map)<=35,"remaining owner budget")
    return selected_map,unresolved


# Final three partial cards only. Names are discovery selectors, not claims of ABI.
FINAL_NATIVE = {
    "GammaroachEntity":{"requiresCustomPersistence","<clinit>"},
    "ACCompat":{"targetSelector","isInWaterOrBubble","supportsBoating"},
    "SubmarineEntity":{"<init>","resetOxidizeTime","addPassenger","canAddPassenger","getMaxPassengers"},
    "ACFluids":{"waterHeight","fluidHeight"},
    "BrainiacEntity":{"tick","<clinit>","hasBarrel","setHasBarrel","addAdditionalSaveData","readAdditionalSaveData"},
    "BrainiacEntity$MeleeGoal":{"tick"},
    "ThrownWasteDrumEntity":{"<init>","tick","defineSynchedData","getOnGroundFor","setOnGroundFor","addAdditionalSaveData","readAdditionalSaveData","<clinit>"},
    "TremorzillaEntity":{"tick","getTameAttempts","setTameAttempts","addAdditionalSaveData","readAdditionalSaveData"},
    "NuclearFurnaceBlockEntity":{"getWastePerBarrel","<clinit>"},
}
FINAL_ENGINE = {
    MC+"world/entity/Entity":{"canAddPassenger","startRiding","addPassenger","isInWaterOrBubble","isInWater","isInBubbleColumn"},
    MC+"world/entity/ai/goal/target/NearestAttackableTargetGoal":{"<init>","canUse","findTarget"},
}
FINAL_CENSUS = {
    "GammaroachEntity":{"FED","isFed","setFed","IRRADIATED_TARGET"},
    "ACTagRegistry":{"MAGNETIC_BLOCKS","MAGNETIC_ITEMS","RAYCAT_SLEEPS_ON","GALENA_GAUNTLET_CRYSTALLIZATION_ITEMS"},
    "ACEntityRegistry":{"SUBMARINE","THROWN_WASTE_DRUM"},
    "TremorzillaEntity":{"lastFedPlayer","ANIMATION_CHEW","getTameAttempts","setTameAttempts"},
}

def final_scope(archives, classpath, javap, identity):
    import re
    from alexscaves_1010_primordial_soup_probe import goal_record
    mod=archives[-1][1]
    roster=sorted(n for n in mod.namelist() if n.endswith(".class"))
    require(len(roster)==1555 and digest(("\n".join(roster)+"\n").encode())=="2296d31ecc7fabb375922b8ad23c7a25c3e969bdfd80d5e1aa602034ae5d62ed","final publisher roster")
    owners={};missing={}
    for name in sorted(set(FINAL_NATIVE)|set(FINAL_CENSUS)):
        matches=[n[:-6] for n in roster if n.endswith("/"+name+".class")]
        if len(matches)==1:
            owners[name]=matches[0]
        else:
            missing[name]=matches
    require(all(k in owners for k in ("GammaroachEntity","SubmarineEntity","BrainiacEntity","TremorzillaEntity","ThrownWasteDrumEntity","ACTagRegistry","ACEntityRegistry")),"required final native owner absent")
    entries=[(name,z,set(z.namelist())) for name,z in archives]
    cache={};selected_keys={};absent_methods={}
    def get(owner):
        if owner not in cache:
            found=[(name,z) for name,z,paths in entries if owner+".class" in paths]
            if not found:return None
            source,z=found[0]
            raw=z.read(owner+".class");rd=ClassReader(raw)
            require(rd.name==owner and rd.major==65,"final class identity "+owner)
            cache[owner]=(rd,digest(raw),source,disassemble(classpath,javap,owner))
        return cache[owner]
    def add(owner,key):
        obj=get(owner)
        if obj is None:return
        rd,_,_,bodies=obj
        if any((m["name"],m["descriptor"])==key and "code_sha256" in m for m in rd.methods):
            require(key in bodies and 0<len(bodies[key])<=5000,"final body bound "+owner+str(key))
            selected_keys.setdefault(owner,set()).add(key)
    named={**FINAL_ENGINE,**{owners[n]:names for n,names in FINAL_NATIVE.items() if n in owners}}
    for owner,names in sorted(named.items()):
        obj=get(owner)
        if obj is None:
            absent_methods[owner]=sorted(names);continue
        rd,_,_,_=obj
        present={m["name"] for m in rd.methods}
        if names-present:absent_methods[owner]=sorted(names-present)
        for m in rd.methods:
            if m["name"] in names:add(owner,(m["name"],m["descriptor"]))
    # Classfile census for the exact fields/methods, then actual typed instruction sites.
    target_names={owners[n]:names for n,names in FINAL_CENSUS.items() if n in owners}
    census={}
    for path in roster:
        rd=ClassReader(mod.read(path))
        require(rd.name+".class"==path and rd.major==65,"final publisher class identity")
        refs=[]
        for target,names in target_names.items():
            refs.extend({"target":target,**v} for v in rd.typed_refs(target)
                        if v["kind"] in ("field_reference","method_reference","interface_method_reference") and v["name"] in names)
        if refs:census[rd.name]=refs
    require(1<=len(census)<=100,"final census owner bound")
    sites={}
    gamm=owners["GammaroachEntity"]
    reg=owners["ACEntityRegistry"]
    for owner,refs in sorted(census.items()):
        rd,sha,source,bodies=get(owner)
        indices={v["index"]:v for v in refs}
        records=[]
        for key,body in sorted(bodies.items()):
            offsets=sorted(body)
            decl=next((m for m in rd.methods if (m["name"],m["descriptor"])==key),None)
            for j,at in enumerate(offsets):
                op,arg,_=body[at]
                match=re.match(r"#(\d+)(?:\s|,|$)",arg)
                if not match or int(match[1]) not in indices:continue
                ref=indices[int(match[1])]
                require(decl is not None and "code_sha256" in decl,"final site without Code")
                window={q:body[q] for q in offsets[max(0,j-24):j+13]}
                records.append({"method":list(key),"code_sha256":decl["code_sha256"],"offset":at,"opcode":op,
                                "reference":ref,"window":[[q,*v] for q,v in window.items()]})
                # FED readers/writers not already sealed: retain entire relevant body.
                if ref["target"]==gamm and key[0] not in {"mobInteract","defineSynchedData","isFed","setFed","registerGoals"}:
                    add(owner,key)
                # Registry initializer's factory handles; avoid dumping the whole registry.
                if owner==reg and op=="putstatic" and ref["target"]==reg:
                    for row in bootstrap(rd,window):
                        if row["offset"]>=at:continue
                        for h in row["handles"]:
                            if h["owner"]==reg:add(reg,(h["name"],h["descriptor"]))
        sites[owner]={"class_sha256":sha,"source":source,"references":refs,"sites":records}
    require(sum(len(v["sites"]) for v in sites.values())<=1000,"final site bound")
    # Resolve lambda predicates selected by actual bootstrap handles (not guessed lambda numbers).
    for owner in (gamm,owners.get("ACCompat")):
        if owner is None or owner not in selected_keys:continue
        rd,_,_,bodies=get(owner)
        for key in sorted(selected_keys[owner]):
            for link in bootstrap(rd,bodies[key]):
                for h in link["handles"]:
                    if h["owner"]==owner:add(owner,(h["name"],h["descriptor"]))
    require(len(selected_keys)<=35 and sum(map(len,selected_keys.values()))<=130,"final method selection bound")
    classes={}
    for owner,keys in sorted(selected_keys.items()):
        rd,sha,source,bodies=get(owner)
        rows=[]
        for key in sorted(keys):
            row=goal_record(rd,key,bodies[key])
            row["bootstrap_links"]=bootstrap(rd,bodies[key])
            row["executable"]=True
            rows.append(row)
        classes[owner]={"present":True,"source":source,"class_sha256":sha,"parent":rd.parent,
                        "interfaces":rd.interfaces,"fields":rd.fields,
                        "declared_methods":[{"name":m["name"],"descriptor":m["descriptor"]} for m in rd.methods],"methods":rows}
    require(any(m["name"]=="tick" for m in classes.get(owners["TremorzillaEntity"],{}).get("methods",[])),"CHEW consumer not projected")
    require(any(m["name"]=="tick" for m in classes.get(owners["ThrownWasteDrumEntity"],{}).get("methods",[])),"thrown drum consumer not projected")
    require(gamm in sites,"FED census absent")
    return {"schema_version":1,"scope":"FINAL_THREE_ITEMS_CAUSAL_DISCOVERY_ONLY","artifact":identity,
            "class_path_roster_sha256":digest(("\n".join(roster)+"\n").encode()),
            "class_entries_scanned":len(roster),"classes":classes,"typed_consumer_sites":sites,
            "unresolved_native_owners":missing,"unresolved_method_candidates":absent_methods,"limits":LIMITS}

def scan(installer,server,srg,universal,publisher,javap,remaining_only=False,final_only=False):
    identity={'neoforge_version':'21.1.250','minecraft_version':'1.21.1'}
    for label,path,expected,expected_size in (
        ('installer',installer,'0e47a91ba2139a8db4bf7627af081f7b5789b508bb039ee8dea1272b79693d60',6972109),
        ('server',server,'1808fab692dc44b2d474295d1cdd9f1fe8a7dceab4f594210873646fafdf1359',5675624),
        ('srg',srg,'26ca9c40d7e1681190b428583c38816852218e78df3f8bdb60a59a78503aec71',14246609)):
        raw=path.read_bytes()
        require(digest(raw)==expected and len(raw)==expected_size,'physical-ledger distribution pin '+label)
        identity[label]={'sha256':expected,'bytes':expected_size}
    verify_universal(universal,'universal')
    verify_artifact(publisher)
    identity['publisher']={'sha1':SHA1,'sha256':SHA256,'size_bytes':SIZE}
    data=universal.read_bytes()
    require(len(data)==UNIVERSAL_SIZE and hashlib.sha256(data).hexdigest()==UNIVERSAL_SHA,"universal pin mismatch")
    identity.update({"universal_sha256":UNIVERSAL_SHA,"universal_bytes":UNIVERSAL_SIZE})
    with ZipFile(server) as overlay, ZipFile(universal) as uni, ZipFile(srg) as vanilla, ZipFile(publisher) as mod:
        archives=[("NEOFORGE_OVERLAY",overlay),("NEOFORGE_UNIVERSAL",uni),("INSTALLED_MINECRAFT_SRG",vanilla),("PUBLISHER",mod)]
        for _,z in archives:
            require(len(z.namelist())==len(set(z.namelist())),"duplicate archive entry")
        roster=[(name,z,set(z.namelist())) for name,z in archives]
        classpath=":".join(map(str,(server,universal,srg,publisher)))
        if final_only:
            return final_scope(archives,classpath,javap,identity)
        classes={}
        selection,unresolved=remaining_scope(mod) if remaining_only else (SELECTED,{})
        all_bodies=set() if remaining_only else ALL_BODIES
        required=REMAINING_REQUIRED if remaining_only else REQUIRED
        owners=sorted(all_bodies|set(selection))
        for owner in owners:
            found=[(name,z) for name,z,entries in roster if owner+".class" in entries]
            if not found:
                require(owner not in required,"required owner absent "+owner)
                classes[owner]={"present":False}
                continue
            source,z=found[0]
            raw=z.read(owner+".class")
            sha=digest(raw)
            require(owner not in PIN or sha==PIN[owner],"class SHA drift "+owner)
            reader=ClassReader(raw)
            require(reader.name==owner and reader.major==65,"owner/Java drift "+owner)
            declarations=[m for m in reader.methods if owner in all_bodies or m["name"] in selection.get(owner,())]
            missing=required.get(owner,set())-{m["name"] for m in declarations}
            require(not missing,"required declared method absent "+owner+" "+str(sorted(missing)))
            require(len(declarations)<=100,"method roster budget "+owner)
            parsed=disassemble(classpath,javap,owner)
            methods=[]
            for d in declarations:
                key=(d["name"],d["descriptor"])
                if "code_sha256" not in d:
                    methods.append({"name":key[0],"descriptor":key[1],"executable":False})
                    continue
                require(key in parsed and bool(parsed[key]),"missing body "+owner+str(key))
                body=parsed[key]
                print("PROJECT_METHOD",owner,*key,flush=True)
                if remaining_only:
                    from alexscaves_1010_armor_material_audit import AuditError
                    from alexscaves_1010_four_items_downstream_250_probe import projection
                    from alexscaves_1010_primordial_soup_probe import goal_record
                    try:
                        row=projection(reader,key,body,d)
                    except AuditError:
                        row=goal_record(reader,key,body)
                    row["executable"]=True
                    methods.append(row)
                    continue
                row=analyze(reader,body,d)
                row["instruction_sha256"]=summarize(reader,key,body)["instruction_sha256"]
                row["executable"]=True
                row["numeric_operands"]=[{"offset":at,"opcode":op,"operand":arg,"symbol":sym} for at,(op,arg,sym) in sorted(body.items()) if numeric(op,sym)]
                row["strings"]=[{"offset":at,"symbol":sym} for at,(op,_,sym) in sorted(body.items()) if op.startswith("ldc") and sym.startswith("String ")]
                row["bootstrap_links"]=bootstrap(reader,body)
                row["arithmetic"]=[{"offset":at,"opcode":op} for at,(op,_,_) in sorted(body.items()) if op in MATH]
                row["local_accesses"]=[{"offset":at,"opcode":op,"slot_operand":arg} for at,(op,arg,_) in sorted(body.items()) if op.startswith(("dload","dstore","fload","fstore","iload","istore","aload","astore")) or op=="iinc"]
                methods.append(row)
            classes[owner]={"present":True,"source":source,"available_sources":[name for name,_ in found],"class_sha256":sha,
                            "parent":reader.parent,"interfaces":reader.interfaces,
                            "declared_methods":[{"name":m["name"],"descriptor":m["descriptor"]} for m in reader.methods],
                            "methods":methods}
        food_dispatch={}
        for owner in (MC+"world/item/ItemStack",MC+"world/item/Item",NF+"common/extensions/IItemStackExtension",NF+"common/extensions/IItemExtension"):
            food_dispatch[owner]=[m for m in classes.get(owner,{}).get("methods",[]) if m["name"]=="getFoodProperties"]
        if remaining_only:
            absent={o:sorted(selection[o]-{m["name"] for m in classes[o].get("methods",[])}) for o in owners}
            require(sum(len(c.get("methods",[])) for c in classes.values())<=220,"remaining method budget")
            return {"schema_version":1,"scope":"REMAINING_ITEM_CAUSAL_BOUNDARIES_DISCOVERY_ONLY","artifact":identity,"classes":classes,"unresolved_native_owners":unresolved,"unresolved_method_candidates":{o:n for o,n in absent.items() if n},"limits":LIMITS}
        require(any(v for v in food_dispatch.values()),"contextual food properties entrypoint absent")
    return {"schema_version":1,"scope":"FOOD_STATUS_SETTLEMENT_250_DISTRIBUTED_DISCOVERY_ONLY","artifact":identity,"classes":classes,"food_properties_declarations":{o:[{"name":m["name"],"descriptor":m["descriptor"],"code_sha256":m.get("code_sha256")} for m in ms] for o,ms in food_dispatch.items()},"limits":LIMITS}

def self_test():
    require(selected(HOT,"finishUsingItem"),"hot chocolate override")
    require(selected(BOTTLE,"finishUsingItem"),"bottle base")
    require(selected(COMMON,"canMobEffectBeApplied"),"effect admission")
    require(selected(PHANTOM,"shouldSpawnPhantoms"),"phantom rule")
    require(not selected("foreign/ItemStack","consume"),"owner scope")
    require(LIMITS["mutation"]=="NO_MUTATION","policy")
    require("doClick" in REMAINING_ENGINE[MC+"world/inventory/AbstractContainerMenu"],"remaining click selector")
    require(REMAINING_NATIVE["SubmarineEntity"]=={"tick"},"remaining submarine scope")
    require("isFed" in REMAINING_NATIVE["GammaroachEntity"],"remaining feed state")
    print("PASS: five scope checks, policy and three remaining scope checks")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--installer",type=Path)
    p.add_argument("--server",type=Path)
    p.add_argument("--srg",type=Path)
    p.add_argument("--universal",type=Path)
    p.add_argument("--publisher",type=Path)
    p.add_argument("--javap",default="javap")
    p.add_argument("--output",type=Path)
    p.add_argument("--self-test",action="store_true")
    modes=p.add_mutually_exclusive_group()
    modes.add_argument("--remaining-only",action="store_true")
    modes.add_argument("--final-only",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    else:
        require(all((a.installer,a.server,a.srg,a.universal,a.publisher,a.output)) and not a.output.exists(),"write-once report and artifacts required")
        result=scan(a.installer,a.server,a.srg,a.universal,a.publisher,a.javap,a.remaining_only,a.final_only)
        data=canonical(result).encode()
        require(len(data)<=(16_000_000 if a.remaining_only or a.final_only else 4_000_000),"report budget")
        a.output.parent.mkdir(parents=True,exist_ok=True)
        with a.output.open("xb") as f:
            f.write(data)
        print("REPORT_SHA256",digest(data),"BYTES",len(data))
        for owner,row in result["classes"].items():
            print("OWNER",owner,row.get("source"),row.get("class_sha256"))
            for m in row.get("methods",[]):
                print("METHOD",owner,m["name"],m["descriptor"],m.get("code_sha256"),m.get("instruction_count"))
                if m["executable"]:
                    print("SEMANTIC",json.dumps({"owner":owner,**m},sort_keys=True))
        if a.final_only:
            for owner,row in result["typed_consumer_sites"].items():
                print("FINAL_SITES",json.dumps({"owner":owner,**row},sort_keys=True))
        if a.remaining_only or a.final_only:
            print("UNRESOLVED_CANDIDATES",json.dumps({"owners":result["unresolved_native_owners"],"methods":result["unresolved_method_candidates"]},sort_keys=True))
        print("DISCOVERY_ONLY NO_MUTATION")
