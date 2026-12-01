#!/usr/bin/env python3
"""Read-only exact Jelly Bean potion producer and consumption boundaries."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from zipfile import ZipFile

from alexscaves_1010_armor_material_audit import ClassReader, canonical, digest, require, verify_artifact, SHA1, SHA256, SIZE
from alexscaves_1010_enchantable_item_probe import disassemble
from alexscaves_1010_four_items_downstream_250_probe import projection, identified, verify_universal, ARTIFACTS

P = "com/github/alexmodguy/alexscaves/server/"
M = "net/minecraft/"
N = "net/neoforged/neoforge/"
J = P+"item/JellyBeanItem"
G = P+"entity/living/GummyBearEntity"
C = P+"misc/ACCompat"
ER = P+"potion/ACEffectRegistry"
IR = P+"item/ACItemRegistry"
FOOD = P+"item/ACFoods"
PC = M+"world/item/alchemy/PotionContents"
L = M+"world/entity/LivingEntity"
PINS = {
    J:"9842c28cd2eff05621a23be37ce5917ca88a19bf0bd99f0da9b5a5cc62a4355f",
    G:"46c685cfbe9273430ce95d8eda27a75b086978dd3e3a216b83e3d485ba1c2191",
    C:"333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b",
    ER:"f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82",
    IR:"114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1",
    L:"52130dfb8dc4b5c48ec1ef12bf19b40ff29f6e38fc25b02b94202553f75ce5f4",
}
CODE_PINS={
    (J,"finishUsingItem"):"285ba91b3197410e4ea9e455598f972ce7a7c2be1d1febc8aa9702959b493e18",
    (G,"createJellybean"):"32a3e91f97ff7fb2d1d43eca02dfdf79a41ad80bca76b93f80578165307788cd",
    (ER,"createJellybean"):"5726e6ef99a36f1d369980be69c04f1105182ca41f3e9c68bd6378f032626b18",
    (C,"potionEffects"):"cfb23f71a3385db6d2a487c4d733f5fdc6fec2e9be5177807a28c82c6610e704",
    (C,"applyInstantenousEffect"):"061e7ceb46bd78233f4e56ba3a28a9fa1eb1561754dd2e2fe2db2a143446cf1a",
    (IR,"lambda$static$198"):"546da6af37d6cc4834693c322a2cd13c1852123744a3bd55006b0bee3fd5ed63",
}
SELECT={
    IR:{"lambda$static$198"},
    G:{"createJellybean","addAdditionalSaveData","readAdditionalSaveData"},
    ER:{"createJellybean"},
    C:{"contentsOf","potionStack","potionEffects","potionColor","rawEffect","applyInstantenousEffect","getOrCreateTag","setTag"},
    P+"misc/ACPlatform":{"attributeModifiers","formatDuration"},
    M+"world/item/PotionItem":{"<init>","use","getUseAnimation","getUseDuration","finishUsingItem","getDefaultInstance"},
    M+"world/item/ItemUtils":{"startUsingInstantly"},
    M+"world/item/ItemStack":{"finishUsingItem","use","consume","shrink","grow"},
    PC:{"<init>","getAllEffects","getColor","withPotion","withEffect","forEachEffect","hasEffects"},
    M+"world/item/alchemy/Potion":{"getEffects"},
    M+"world/effect/MobEffect":{"applyInstantenousEffect","isInstantenous","getAttributeModifiers","addAttributeModifiers"},
    M+"world/effect/MobEffectInstance":{"<init>","update","getDuration","getAmplifier","endsWithin"},
    L:{"startUsingItem","completeUsingItem","addEffect","canBeAffected","onEffectAdded","onEffectUpdated"},
    N+"event/EventHooks":{"onItemUseStart","onItemUseTick","onItemUseFinish"},
    N+"common/CommonHooks":{"canMobEffectBeApplied"},
    M+"world/item/component/CustomData":{"of","copyTag"},
    M+"world/food/FoodData":{"eat"},
}
REQUIRED={
    J:{"<init>","finishUsingItem","getUseDuration","getBeanColor"},
    G:{"createJellybean"},
    ER:{"createJellybean"},
    C:{"contentsOf","potionStack","potionEffects","applyInstantenousEffect"},
    IR:{"lambda$static$198"},
    PC:{"getAllEffects"},
    L:{"completeUsingItem","addEffect"},
    M+"world/item/PotionItem":{"use"},
    M+"world/item/ItemStack":{"finishUsingItem"},
    N+"event/EventHooks":{"onItemUseFinish"},
    N+"common/CommonHooks":{"canMobEffectBeApplied"},
}
LIMITS={"static_contract":"NOT_CERTIFIED","mutation":"NO_MUTATION","mutating_hook":"NOT_VERIFIED",
        "physical_qa":"NOT_TESTED","runtime_loaded_bytes":"NOT_OBSERVED",
        "provider_universe_closed":False,"semantic_magic_roots_delta":0}
# Separate registry payload / acquisition discovery; selectors are not ABI claims.
# Reuses the already pinned publisher and engine distributions, without changing
# the historical Jelly Bean report or asserting the potion denominator.
BREW = P+"potion/ProperBrewingRecipe"
ROOT = "com/github/alexmodguy/alexscaves/AlexsCaves"
POTION_DESC = "()Lnet/minecraft/world/item/alchemy/Potion;"
POTION_SELECT = {
    ER:{"<clinit>","registerBrewing","createPotion"},
    BREW:{"<init>","isInput"},
    ROOT:{"<init>","registerBrewingRecipes"},
    C:{"effect","vanillaPotion","sameItemSameData","potionHolder","potionStack"},
    N+"event/brewing/RegisterBrewingRecipesEvent":{"<init>","getBuilder","getBrewingRecipeRegistry","addRecipe"},
    N+"common/brewing/BrewingRecipe":{"<init>","isInput","isIngredient","getOutput"},
    N+"common/brewing/BrewingRecipeRegistry":{"<init>","getOutput","hasOutput","isValidIngredient","isValidInput","addRecipe"},
    M+"world/item/alchemy/Potion":{"<init>","getEffects"},
    M+"world/item/alchemy/PotionBrewing":{"mix","hasMix","isIngredient"},
    M+"world/level/block/entity/BrewingStandBlockEntity":{"serverTick","isBrewable","doBrew"},
}
POTION_REQUIRED = {
    ER:{"<clinit>","registerBrewing","createPotion"},
    BREW:{"<init>","isInput"},
    ROOT:{"registerBrewingRecipes"},
    C:{"effect","vanillaPotion","sameItemSameData","potionStack"},
    M+"world/item/alchemy/Potion":{"<init>","getEffects"},
}
POTION_PINS = {
    ER:PINS[ER],
    C:PINS[C],
    BREW:"e10fb81be98d1089bd41166840bb7e87e226931b514f85b5d0d09f38b8682420",
    ROOT:"4f4dce8345d5161b2aa9f22aa5b859bcfc4611219a82480bd2856558442e0abe",
}
POTION_CODE_PINS = {
    (ROOT,"registerBrewingRecipes"):"d8ebce1d1a630e56bb95b07fc7f4a825410c037f7c826840cd1077cc3fe5e354",
}
# Narrow downstream follow-up: three vanilla holders, settlement and Strong Hunger producers.
# Candidate method names are not claims about the binary; unresolved ones are emitted.
ME = M+"world/effect/MobEffects"
PE = M+"world/entity/player/Player"
PI = M+"world/item/PotionItem"
VANILLA_SELECT = {
    ME:{"<clinit>"},
    M+"world/effect/MobEffectUtil":{"hasDigSpeed","getDigSpeedAmplification"},
    M+"world/effect/HungerMobEffect":{"applyEffectTick","shouldApplyEffectTickThisTick"},
    L:{"isCurrentlyGlowing","updateGlowingStatus"},
    M+"world/entity/Entity":{"isCurrentlyGlowing","setGlowingTag","setSharedFlag","getSharedFlag"},
    PE:{"getDestroySpeed","causeFoodExhaustion"},
    M+"world/food/FoodData":{"addExhaustion"},
    M+"world/effect/MobEffect":{"addAttributeModifier","getAttributeModifiers","createAttributeModifiers"},
    PI:{"finishUsingItem"},
}
VANILLA_FIELDS = {"GLOWING","DIG_SPEED","HUNGER"}
# Independent residual projection; preserve all prior report schemas and selections.
LIC = P+"entity/living/LicowitchEntity"
FD = M+"world/food/FoodData"
MO = M+"world/effect/MobEffect"
AT = MO+"$AttributeTemplate"
FINAL_SELECT = {
    ER:{"createSplashPotion"},
    PE:{"getDigSpeed"},
    FD:{"tick"},
    MO:{"createModifiers","addAttributeModifiers","lambda$createModifiers$3"},
    AT:{"create","createModifier"},
    M+"world/entity/ai/attributes/AttributeInstance":{"calculateValue"},
    M+"world/effect/MobEffectInstance":{"tick","applyEffect","mapDuration","endsWithin"},
    LIC:{"hungerPotion"},
    M+"world/entity/projectile/ThrownPotion":{"onHit","applySplash","makeAreaOfEffectCloud","lambda$applySplash$1","getEffectSource"},
    M+"world/entity/projectile/Projectile":{"getEffectSource"},
}
FINAL_REQUIRED = {ER:{"createSplashPotion"},M+"world/entity/projectile/ThrownPotion":{"lambda$applySplash$1"},PE:{"getDigSpeed"},FD:{"tick"},MO:{"createModifiers","addAttributeModifiers"},LIC:{"hungerPotion"}}
FINAL_PINS = {
    ER:PINS[ER],
    PE:"277a886c7267e82baa4378282e3c892f16338c0a6a779f1cf361a0af7d7b09fd",
    FD:"40f96f8f4f7f4194542370145cedb9908d4dc1630ee363b04503ee9153aff65c",
    MO:"d9378f0c0b3e34dc81dfc9bc82f8c97743e052bca900ec5c332d075a76e2ee8e",
    LIC:"1494f33375c1a97ecd9681b2990f77a7723a3c238ea3ad240b69bf1da7516123",
}
FINAL_CODE_PINS = {
    (M+"world/entity/projectile/ThrownPotion","lambda$applySplash$1"):"b61d322e41a3acbee90769b643f23f92d8f8adfcc7228ce2f1a67442effff078",
    (PE,"getDigSpeed"):"1241a431083b23bd462bd1619a36a364d794721973bcf2acfc43f294056b1ba6",
    (FD,"tick"):"5bd9b901ca6c65b1db68c6f8f6fbc135da9f15ac200bdf6b2758a2d4727b9021",
    (MO,"createModifiers"):"de04765e95fc1487b9a58b4b89d00e038fa0cf3bad7fce31444ddbc156972fe0",
    (MO,"addAttributeModifiers"):"7948e0a71fa756076442917937320b7df5714a9d8cea49a15602733d423ac448",
    (LIC,"hungerPotion"):"09071125f7f27f09dcf47d4760d89b94a2b0bc019facaaa8782f18ae087ffdd0",
}
MEMBER_KINDS={"field_reference","method_reference","interface_method_reference"}
OPS={"getstatic","putstatic","getfield","putfield","invokestatic","invokevirtual","invokespecial","invokeinterface","ldc","ldc_w","new","checkcast","instanceof"}

def matched_indices(rd):
    typed=rd.typed_refs(J)
    typed.extend(x for target in (IR,FOOD) for x in rd.typed_refs(target)
                 if x.get("kind")=="field_reference" and x.get("name")=="JELLY_BEAN")
    typed.extend(x for x in rd.typed_refs(G) if x.get("name") in {"digestingEffect","createJellybean"})
    typed.extend(x for x in rd.typed_refs(ER) if x.get("name")=="createJellybean")
    literals=[i for i,v in enumerate(rd.pool) if v and v[0]==8 and rd.resolve(i)=="Rainbow"]
    cp={x["index"] for x in typed if "index" in x and x["kind"] in MEMBER_KINDS|{"class_constant"}}
    return typed,literals,cp|set(literals)

def consumers(mod,jar,javap,paths):
    out=[]
    for path in paths:
        raw=mod.read(path)
        rd=ClassReader(raw)
        require(rd.name+".class"==path and rd.major==65,"publisher class identity")
        typed,literals,indices=matched_indices(rd)
        if not typed and not literals:
            continue
        require(len(out)<60,"consumer owner budget")
        methods=[]
        if indices:
            decls={(d["name"],d["descriptor"]):d for d in rd.methods}
            for key,body in sorted(disassemble(jar,javap,rd.name).items()):
                offsets=sorted(body)
                hits=[]
                for i,at in enumerate(offsets):
                    op,arg,_=body[at]
                    match=re.match(r"#(\d+)(?:\s|,|$)",arg)
                    if op not in OPS or not match or int(match[1]) not in indices:
                        continue
                    window=offsets[max(0,i-8):i+9]
                    hits.append({"offset":at,"opcode":op,"constant":rd.resolve(int(match[1])),
                                 "context":[{"offset":q,"opcode":body[q][0],"symbol":body[q][2]} for q in window]})
                if hits:
                    require(key in decls and len(hits)<=100,"consumer site budget")
                    methods.append({"name":key[0],"descriptor":key[1],"code_sha256":decls[key]["code_sha256"],"sites":hits})
        out.append({"owner":rd.name,"class_sha256":digest(raw),"typed_references":typed,
                    "rainbow_string_constant_indices":literals,"instruction_sites":methods})
    require(any(row["owner"]==G for row in out),"gummy producer census")
    return {"scope":"EXACT_TYPED_AND_STRING_CANDIDATES_WITH_LOCAL_SITES_NOT_DYNAMIC_DISPATCH",
            "class_entries_scanned":len(paths),"owners":out}

def strong_hunger_consumers(mod, jar, javap, paths):
    # Typed exact field references only; do not infer reflective/dynamic consumers.
    owners=[]
    for path in paths:
        rd=ClassReader(mod.read(path))
        refs=[x for x in rd.typed_refs(ER)
              if x.get("kind")=="field_reference" and x.get("name")=="STRONG_HUNGER_POTION"]
        if not refs:
            continue
        require(len(owners)<40,"Strong Hunger typed owner budget")
        indices={x["index"] for x in refs}
        decls={(d["name"],d["descriptor"]):d for d in rd.methods}
        sites=[]
        for key,body in sorted(disassemble(jar,javap,rd.name).items()):
            for at,(op,arg,sym) in sorted(body.items()):
                match=re.match(r"#(\d+)(?:\s|,|$)",arg)
                if op not in {"getstatic","putstatic","getfield","putfield"} or not match or int(match[1]) not in indices:
                    continue
                require(key in decls and len(sites)<100,"Strong Hunger site budget")
                sites.append({"name":key[0],"descriptor":key[1],"code_sha256":decls[key]["code_sha256"],
                              "offset":at,"opcode":op,"symbol":sym})
        owners.append({"owner":rd.name,"class_sha256":digest(rd.raw),"typed_references":refs,"sites":sites})
    return {"scope":"EXACT_TYPED_FIELD_REFERENCES_NOT_REFLECTION","class_entries_scanned":len(paths),"owners":owners}

def hunger_method_callers(mod, jar, javap, paths):
    """Find direct typed callers of the known native producer; no dynamic-dispatch claim."""
    owners=[]
    selected={}
    for path in paths:
        rd=ClassReader(mod.read(path))
        refs=[r for r in rd.typed_refs(LIC)
              if r.get("kind") in {"method_reference","interface_method_reference"}
              and r.get("name")=="hungerPotion"
              and r.get("descriptor")=="()Lnet/minecraft/world/item/ItemStack;"]
        if not refs:
            continue
        require(len(owners)<12,"hunger producer caller owner budget")
        indices={r["index"] for r in refs}
        sites=[]
        for key,body in sorted(disassemble(jar,javap,rd.name).items()):
            for at,(op,arg,sym) in sorted(body.items()):
                match=re.match(r"#(\d+)(?:\s|,|$)",arg)
                if op not in {"invokevirtual","invokestatic","invokespecial","invokeinterface"} or not match or int(match[1]) not in indices:
                    continue
                require(len(sites)<40,"hunger producer direct callsite budget")
                sites.append({"name":key[0],"descriptor":key[1],"offset":at,"opcode":op,"symbol":sym})
                selected.setdefault(rd.name,set()).add(key)
        owners.append({"owner":rd.name,"class_sha256":digest(rd.raw),"typed_references":refs,"sites":sites})
    return {"scope":"EXACT_DIRECT_METHOD_REFERENCES_NOT_REFLECTION_OR_DYNAMIC_DISPATCH",
            "class_entries_scanned":len(paths),"owners":owners},selected

def vanilla_registration_windows(rd, body, decl):
    # Retain only three relevant registration spans between consecutive field writes.
    writes=[]
    for at,(op,arg,sym) in sorted(body.items()):
        if op!="putstatic":
            continue
        match=re.match(r"#(\d+)(?:\s|,|$)",arg)
        if not match:
            continue
        ref=rd.resolve(int(match[1]))
        if isinstance(ref,(list,tuple)) and len(ref)==3 and ref[1]==ME:
            writes.append((at,ref[2][1]))
    windows=[]
    for i,(end,field) in enumerate(writes):
        if field not in VANILLA_FIELDS:
            continue
        lo=writes[i-1][0]+3 if i else 0
        window=[]
        for at,(op,arg,sym) in sorted(body.items()):
            if lo<=at<=end:
                match=re.match(r"#(\d+)(?:\s|,|$)",arg)
                window.append({"offset":at,"opcode":op,"operand":arg,"symbol":sym,
                               "constant":rd.resolve(int(match[1])) if match else None})
        require(len(window)<=200,"vanilla registration window budget")
        windows.append({"field":field,"start":lo,"end":end,"instructions":window})
    require({x["field"] for x in windows}==VANILLA_FIELDS,"three vanilla registry fields")
    return {"name":decl["name"],"descriptor":decl["descriptor"],"code_sha256":decl["code_sha256"],
            "coverage":"FIELD_REGISTRATION_WINDOWS_ONLY","windows":windows}

def inspect(a):
    potion_mode = a.potion_registry_only
    vanilla_mode = a.potion_vanilla_boundaries
    final_mode = a.potion_final_consumers
    require(sum((potion_mode,vanilla_mode,final_mode))<=1,"exclusive scope")
    selection = {k:set(v) for k,v in FINAL_SELECT.items()} if final_mode else VANILLA_SELECT if vanilla_mode else POTION_SELECT if potion_mode else SELECT
    required = FINAL_REQUIRED if final_mode else {ME:{"<clinit>"}} if vanilla_mode else POTION_REQUIRED if potion_mode else REQUIRED
    pins = FINAL_PINS if final_mode else {L:PINS[L]} if vanilla_mode else POTION_PINS if potion_mode else PINS
    code_pins = FINAL_CODE_PINS if final_mode else {} if vanilla_mode else POTION_CODE_PINS if potion_mode else CODE_PINS
    verify_artifact(a.publisher)
    verify_universal(a.universal,"universal")
    require(not a.output.exists(),"write-once report")
    artifact={"publisher":{"sha1":SHA1,"sha256":SHA256,"size_bytes":SIZE},
              "neoforge_version":"21.1.250",
              "installer":identified(a.installer,"0e47a91ba2139a8db4bf7627af081f7b5789b508bb039ee8dea1272b79693d60",6972109),
              "server":identified(a.server,"1808fab692dc44b2d474295d1cdd9f1fe8a7dceab4f594210873646fafdf1359",5675624),
              "srg":identified(a.srg,"26ca9c40d7e1681190b428583c38816852218e78df3f8bdb60a59a78503aec71",14246609),
              "universal":ARTIFACTS["universal"]}
    with ZipFile(a.server) as ov,ZipFile(a.universal) as uni,ZipFile(a.srg) as mc,ZipFile(a.publisher) as mod:
        archives=[("NEOFORGE_OVERLAY",ov),("NEOFORGE_UNIVERSAL",uni),("MINECRAFT_SRG",mc),("PUBLISHER",mod)]
        for _,z in archives:
            require(len(z.namelist())==len(set(z.namelist())),"duplicate archive path")
        roster=[(name,z,set(z.namelist())) for name,z in archives]
        paths=sorted(p for p in mod.namelist() if p.endswith(".class"))
        require(len(paths)==1555 and digest(("\n".join(paths)+"\n").encode())=="2296d31ecc7fabb375922b8ad23c7a25c3e969bdfd80d5e1aa602034ae5d62ed","publisher roster")
        caller_keys={}
        if final_mode:
            cs,caller_keys=hunger_method_callers(mod,a.publisher,a.javap,paths)
            for owner in caller_keys:
                selection.setdefault(owner,set())
        else:
            cs=(strong_hunger_consumers(mod,a.publisher,a.javap,paths) if vanilla_mode else
                {"scope":"NOT_REPEATED_IN_REGISTRY_PAYLOAD_DISCOVERY"} if potion_mode
                else consumers(mod,a.publisher,a.javap,paths))
        cp=":".join(map(str,(a.server,a.universal,a.srg,a.publisher)))
        classes={}
        owners = set(selection) if potion_mode or vanilla_mode or final_mode else {J}|set(selection)
        for owner in sorted(owners):
            found=[(name,z) for name,z,entries in roster if owner+".class" in entries]
            if not found:
                require(owner not in required,"required owner absent "+owner)
                classes[owner]={"present":False}
                continue
            source,z=found[0]
            raw=z.read(owner+".class")
            rd=ClassReader(raw)
            sha=digest(raw)
            require(rd.name==owner and rd.major==65 and (owner not in pins or sha==pins[owner]),"class identity "+owner)
            if owner==J:
                require(rd.parent==M+"world/item/PotionItem" and len(rd.methods)==9,"JellyBeanItem roster")
            decls=[d for d in rd.methods if owner==J or d["name"] in selection.get(owner,set())
                   or (potion_mode and owner==ER and d["descriptor"]==POTION_DESC)
                   or (vanilla_mode and owner==PI and d["name"].startswith("lambda$finishUsingItem$"))
                   or (final_mode and (d["name"],d["descriptor"]) in caller_keys.get(owner,set()))]
            if potion_mode and owner==ER:
                require(sum(d["descriptor"]==POTION_DESC for d in decls)>=6,
                        "known potion factory lower bound")
            require(required.get(owner,set())<={d["name"] for d in decls},"required declaration "+owner)
            require(len(decls)<=100,"method budget")
            for (o,name),expected in code_pins.items():
                if o==owner:
                    require(any(d["name"]==name and d.get("code_sha256")==expected for d in decls),"Code pin "+owner+"."+name)
            parsed=disassemble(cp,a.javap,owner)
            methods=[]
            for d in decls:
                key=(d["name"],d["descriptor"])
                if "code_sha256" not in d:
                    methods.append({"name":key[0],"descriptor":key[1],"executable":False})
                    continue
                require(key in parsed and bool(parsed[key]),"body absent "+owner+str(key))
                print("PROJECTING",owner,*key,flush=True)
                if vanilla_mode and owner==ME and d["name"]=="<clinit>":
                    methods.append({"executable":True,**vanilla_registration_windows(rd,parsed[key],d)})
                else:
                    methods.append({"executable":True,**projection(rd,key,parsed[key],d)})
            if owner==J:
                require({(d["name"],d["descriptor"]) for d in decls if "code_sha256" in d}=={k for k,v in parsed.items() if v},"complete JellyBeanItem body roster")
            classes[owner]={"present":True,"source":source,"class_sha256":sha,"parent":rd.parent,
                            "interfaces":rd.interfaces,"declarations":rd.methods,"fields":rd.fields,"methods":methods}
            if potion_mode or vanilla_mode or final_mode:
                classes[owner]["bootstrap_methods"]=rd.attributes.get("bootstrap_methods",[])
                classes[owner]["unresolved_selectors"]=sorted(selection[owner]-{d["name"] for d in rd.methods})
        resources={}
        candidates=([] if potion_mode or vanilla_mode or final_mode else sorted(p for p in mod.namelist() if p.endswith(".json") and ("jelly_bean" in p.rsplit("/",1)[-1] or "jellybean" in p.rsplit("/",1)[-1])))
        if vanilla_mode:
            # Raw substring is discovery only; check decoded exact string/key.
            def exact(obj):
                if isinstance(obj,dict):
                    return "alexscaves:strong_hunger" in obj or any(exact(v) for v in obj.values())
                if isinstance(obj,list):
                    return any(exact(v) for v in obj)
                return obj=="alexscaves:strong_hunger"
            for path in sorted(p for p in mod.namelist() if p.startswith("data/") and p.endswith(".json")):
                raw=mod.read(path)
                if b"alexscaves:strong_hunger" in raw and exact(json.loads(raw)):
                    require(len(resources)<40,"Strong Hunger resource budget")
                    resources[path]={"sha256":digest(raw),"bytes":len(raw),"exact_id":"alexscaves:strong_hunger"}
        require(len(candidates)<=40,"resource budget")
        for path in candidates:
            raw=mod.read(path)
            require(len(raw)<=100000,"resource byte budget")
            resources[path]={"sha256":digest(raw),"bytes":len(raw),"data":json.loads(raw)}
    scope=("POTION_FINAL_CONSUMERS_DISCOVERY_ONLY" if final_mode else
           "POTION_VANILLA_DOWNSTREAM_DISCOVERY_ONLY" if vanilla_mode else
           "POTION_REGISTRY_BREWING_DISCOVERY_ONLY" if potion_mode else "JELLY_BEAN_POTION_DISCOVERY_ONLY")
    report={"schema_version":1,"scope":scope,"artifact":artifact,"classes":classes,
            "publisher_consumers":cs,"resources":resources,"limits":LIMITS}
    data=canonical(report).encode()
    require(len(data)<=10000000,"report budget")
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open("xb") as f:
        f.write(data)
    print("REPORT_SHA256",digest(data),"BYTES",len(data),"OWNERS",len(classes))
    for owner,row in classes.items():
        print("OWNER",owner,row.get("source"),row.get("class_sha256"),"METHODS",len(row.get("methods",[])))
        if potion_mode or vanilla_mode or final_mode:
            print("REGISTRY_METADATA",json.dumps({"owner":owner,**{k:row[k] for k in
                  ("parent","fields","declarations","bootstrap_methods","unresolved_selectors") if k in row}},sort_keys=True))
        for method in row.get("methods",[]):
            print("SEMANTIC",json.dumps({"owner":owner,**method},sort_keys=True))
    print("PUBLISHER_CONSUMERS",json.dumps(cs,sort_keys=True))
    print("RESOURCES",json.dumps(resources,sort_keys=True))
    print("DISCOVERY_ONLY NO_MUTATION NO_PHYSICAL_QA")

def self_test():
    require(set(PINS)<={J}|set(SELECT),"pins scoped")
    require(all(o==J or n in SELECT[o] for o,n in CODE_PINS),"Code pin scope")
    require(REQUIRED[C]>={"contentsOf","potionStack"},"component boundaries")
    require(REQUIRED[L]>={"addEffect","completeUsingItem"},"settlement boundaries")
    require(LIMITS["mutation"]=="NO_MUTATION" and LIMITS["static_contract"]=="NOT_CERTIFIED","policy")
    require(set(POTION_PINS)<=set(POTION_SELECT),"potion pins scoped")
    require(all(o in POTION_SELECT and n in POTION_SELECT[o] for o,n in POTION_CODE_PINS),"potion Code pin scope")
    require(all(names<=POTION_SELECT[o] for o,names in POTION_REQUIRED.items()),"potion required scope")
    require(J not in POTION_SELECT and len(POTION_SELECT)<=12,"bounded distinct registry scope")
    require(ME in VANILLA_SELECT and len(VANILLA_SELECT)<=10 and len(VANILLA_FIELDS)==3,"vanilla scope")
    require(len(FINAL_SELECT)<=10 and set(FINAL_PINS)<=set(FINAL_SELECT),"residual scope and pins")
    require(all(names<=FINAL_SELECT[o] for o,names in FINAL_REQUIRED.items()),"residual required scope")
    require(all(o in FINAL_SELECT and n in FINAL_SELECT[o] for o,n in FINAL_CODE_PINS),"residual Code pins")
    print("PASS: discovery scope and policy")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("installer","server","srg","universal","publisher","output"):
        p.add_argument("--"+name,type=Path)
    p.add_argument("--javap",default="javap")
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--potion-registry-only",action="store_true")
    p.add_argument("--potion-vanilla-boundaries",action="store_true")
    p.add_argument("--potion-final-consumers",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    else:
        require(all(getattr(a,n) for n in ("installer","server","srg","universal","publisher","output")),"all inputs required")
        inspect(a)
