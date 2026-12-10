#!/usr/bin/env python3
"""Read-only differential triage of exact Alex's Mobs 2.1.13/2.3.0 artifacts.

Reuses the existing ClassReader and javap parser. A class/hash match is not a
transitive behavior certificate. No third-party code is executed or committed.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path
from zipfile import ZipFile
from alexscaves_1010_armor_material_audit import ClassReader, canonical, digest, require
from alexscaves_1010_enchantable_item_probe import disassemble, summarize

PREFIX = "com/github/alexthe666/alexsmobs/"
PINS = {
    "2.1.13": (27452738, "50ddafdf3d12b33331e4eecb4ab514ae451baadd",
               "eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8", 1270, 5584),
    "2.3.0": (27476475, "334e83466ebbe1f9261cbe0a313066142c283472",
              "6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898", 1279, 5606),
}
# Existing certified roots plus historically excluded, independently useful
# combat/mobility candidates. Class basenames are located, not assumed paths.
ROOTS = {
    "ItemDimensionalCarver": {"use", "onUseTick", "onPortalOpen", "rayTracePortal", "getUseDuration", "releaseUsing", "releaseUsingImpl"},
    "EntityVoidPortal": {"tick", "teleportEntityFromDimension", "createAndSetSister", "link", "setDestination", "addAdditionalSaveData", "readAdditionalSaveData"},
    "AMTeleportQueue": set(),
    "ServerEvents": {"onLevelTick"},
    "ItemMysteriousWorm": {"onEntityItemUpdate"},
    "EntityVoidWorm": {"finalizeSpawn", "setBaseMaxHealth", "setSegmentCount"},
    "MenuTransmutationTable": {"transmute", "clickMenuButton", "stillValid", "slotsChanged", "removed"},
    "TileEntityTransmutationTable": {"tick", "commonTick", "postTransmute", "getPossibility", "rollPossiblity", "hasPossibilities", "randomizeResults", "loadAdditional", "saveAdditional"},
    "MessageTransmuteFromMenu": {"read", "write"},
    "MessageTransmuteFromMenu$Handler": {"handle", "lambda$handle$0"},
    "AMNeoNetwork$1": {"enqueueWork", "getSender", "isClientSide", "setPacketHandled"},
    "BlockTransmutationTable": {"useItemOn", "useWithoutItem", "explodeOnDestroy"},
    "TransmutationData": {"fromNBT", "saveAsNBT", "onTransmuteItem", "getTotalWeight", "getRandomItem"},
    "AMCompat": {"kill", "getOrCreateTag", "setTag", "addCooldown", "hurtAndBreak", "isMultipart", "create"},
    "AMItemRegistry": set(),
    "AMEntityRegistry": set(),
    "AMConfig": set(),
    "CommonConfig": set(),
}
CANDIDATES = (
    "ItemBloodSprayer", "ItemEnderiophageRocket", "ItemHemolymphBlaster",
    "ItemPocketSand", "ItemShieldOfTheDeep", "ItemSquidGrapple",
    "ItemStinkRay", "ItemTendonWhip", "ItemVineLasso",
)
ACTIVATION = {"use", "useOn", "onUseTick", "releaseUsing", "releaseUsingImpl",
              "hurtEnemy", "postHurtEnemy", "inventoryTick", "getUseDuration",
              "getUseAnimation", "interactLivingEntity", "finishUsingItem"}
TARGETS = {**ROOTS, **{name: ACTIVATION for name in CANDIDATES}}

def fingerprint(path, version):
    raw = path.read_bytes()
    size, sha1, sha256, _, _ = PINS[version]
    require(len(raw) == size and hashlib.sha1(raw).hexdigest() == sha1
            and digest(raw) == sha256, "artifact identity mismatch: " + version)
    return {"version": version, "size_bytes": size, "sha1": sha1, "sha256": sha256}

def snapshot(path, version, javap):
    identity = fingerprint(path, version)
    with ZipFile(path) as z:
        names = z.namelist()
        require(len(names) == len(set(names)) == PINS[version][4], "ZIP roster drift")
        paths = sorted(n for n in names if n.endswith(".class"))
        require(len(paths) == PINS[version][3], "class roster drift")
        data = {n: digest(z.read(n)) for n in sorted(names)
                if n.startswith("data/alexsmobs/") and not n.endswith("/")}
        classes = {}
        for name, selected in sorted(TARGETS.items()):
            matches = [n for n in paths if n.startswith(PREFIX)
                       and n.rsplit("/", 1)[-1] == name + ".class"]
            require(len(matches) <= 1, "ambiguous class: " + name)
            if not matches:
                classes[name] = {"status": "NOT_FOUND_BY_EXACT_BASENAME"}
                continue
            raw = z.read(matches[0])
            reader = ClassReader(raw)
            require(reader.name + ".class" == matches[0], "class name mismatch")
            decls = {m["name"] + m["descriptor"]: m for m in reader.methods}
            obj = {"path": matches[0], "class_sha256": digest(raw),
                   "superclass": reader.parent, "interfaces": reader.interfaces,
                   "methods": {k: {"access": m["access"], "code_sha256": m.get("code_sha256")}
                               for k, m in sorted(decls.items())}, "selected": {}}
            if selected:
                bodies = disassemble(path, javap, reader.name)
                for key, body in sorted(bodies.items()):
                    if key[0] not in selected or not body:
                        continue
                    m = summarize(reader, key, body)
                    # Localizers and operands only; not full implementation bodies.
                    anchors = [row for row in m["instructions"]
                               if row["opcode"].startswith(("invoke", "getfield", "putfield", "getstatic", "putstatic",
                                                           "ldc", "bipush", "sipush", "if", "goto"))]
                    obj["selected"][key[0] + key[1]] = {
                        "instruction_count": m["instruction_count"],
                        "instruction_sha256": m["instruction_sha256"],
                        "anchors": anchors[:200], "anchor_count": len(anchors)}
            classes[name] = obj
        return {"artifact": identity, "class_paths": paths, "data_hashes": data, "classes": classes}

def compare(old, new):
    out = {}
    for name in sorted(TARGETS):
        a, b = old["classes"][name], new["classes"][name]
        if "path" not in a or "path" not in b:
            out[name] = {"disposition": "MISSING_IN_ONE_OR_BOTH", "old": a.get("path"), "new": b.get("path")}
            continue
        same = a["class_sha256"] == b["class_sha256"]
        keys = sorted(set(a["methods"]) | set(b["methods"]))
        changed = [k for k in keys if a["methods"].get(k) != b["methods"].get(k)]
        out[name] = {"disposition": "CLASS_BYTES_EQUAL" if same else "CLASS_BYTES_DIFFER",
                     "old_sha256": a["class_sha256"], "new_sha256": b["class_sha256"],
                     "added_methods": sorted(set(b["methods"]) - set(a["methods"])),
                     "removed_methods": sorted(set(a["methods"]) - set(b["methods"])),
                     "changed_declarations_or_code_hashes": changed,
                     "selected_projection_changes": [k for k in sorted(set(a["selected"]) | set(b["selected"]))
                         if a["selected"].get(k, {}).get("instruction_sha256") !=
                            b["selected"].get(k, {}).get("instruction_sha256")]}
    return out

# Consumer pass: one finite set of effect-bearing classes already identified
# in the first report's class roster. Renderers and unrelated AI are excluded.
CONSUMERS = (
    "EntityMosquitoSpit", "EntityEnderiophageRocket", "EntityHemolymph",
    "EntitySandShot", "EntitySquidGrapple", "EntityFart", "EntityTendonSegment",
    "EntityVineLasso", "SquidGrappleUtil", "TendonWhipUtil", "VineLassoUtil",
)
EXTRA_ITEM = {"<init>", "<clinit>", "findAmmo", "isUsable", "lambda$static$0",
              "getPowerForTime", "canPerformAction", "isValidRepairItem",
              "launchTendonsAt", "onLeftClick", "isActive", "isCharged",
              "getMaxDamage", "isItemInUse", "inventoryTickImpl"}
CONFIG_PATTERN = re.compile(r"(?i)(voidWormSummonable|voidWormSpawnDimensions|voidWormMaxHealth|transmuting|transmutationBlacklist|limitTransmutingToLootTables)")
EFFECT_METHOD = re.compile(r"(?i)(^<init>$|^<clinit>$|tick|hit|hurt|damage|shoot|owner|target|life|discard|remove|save|load|readAdditional|addAdditional|attach|hook|retract|return|grapple|tendon|lasso|launch|pull|push|ride|set|get|can|is|create|spawn|effect|collid|impact)")
def consumer_pass(jar, javap, output, version="2.3.0"):
    require(not output.exists(), "consumer output must be new")
    identity = fingerprint(jar, version)
    with ZipFile(jar) as z:
        names = z.namelist()
        require(len(names) == len(set(names)) == PINS[version][4], "ZIP roster drift")
        paths = sorted(n for n in names if n.endswith(".class"))
        require(len(paths) == PINS[version][3], "class roster drift")
        targets = set(CANDIDATES) | set(CONSUMERS) | {
            "AMDamageTypes", "AMItemRegistry", "AMEntityRegistry", "AMCompat",
            "AMConfig", "CommonConfig", "ServerEvents", "ItemShatteredDimensionalCarver",
            "EntityCrimsonMosquito", "MenuTransmutationTable$1", "MenuTransmutationTable$2", "AMMenuRegistry", "AMBlockRegistry", "AlexsMobs"
        }
        records = {}
        for name in sorted(targets):
            matches = [p for p in paths if p.startswith(PREFIX) and p.rsplit("/", 1)[-1] == name+".class"]
            require(len(matches)==1, "missing/ambiguous consumer: "+name)
            raw = z.read(matches[0])
            reader = ClassReader(raw)
            require(reader.name+".class" == matches[0], "class identity mismatch")
            bodies = disassemble(jar, javap, reader.name)
            record = {"path":matches[0], "class_sha256":digest(raw),
                      "superclass":reader.parent, "interfaces":reader.interfaces,
                      "fields":reader.fields, "methods":{}}
            # Registry factories whose resolved body references an audited class,
            # plus exact registration windows and bootstrap handles for those factories.
            factory_ids = set()
            if name in {"AMItemRegistry", "AMEntityRegistry"}:
                wanted = set(CANDIDATES) | set(CONSUMERS) | {"ItemDimensionalCarver", "EntityVoidPortal", "EntityVoidWorm", "ItemMysteriousWorm"}
                for key, body in bodies.items():
                    if key[0].startswith("lambda$") and any(any("/"+v in row[2] for v in wanted) for row in body.values()):
                        factory_ids.add(key[0])
                boot = reader.attributes.get("bootstrap_methods", [])
                # Entity constructor method handles are nested bootstraps, not
                # necessarily explicit new/invokespecial in a registry factory.
                if name == "AMEntityRegistry":
                    owners = {PREFIX + "entity/" + v for v in wanted if v.startswith("Entity")}
                    ctor_boot = {i for i, value in enumerate(boot)
                                 if any('"' + owner + '"' in json.dumps(value) for owner in owners)}
                    for key, body in bodies.items():
                        if key[0].startswith("lambda$") and any(
                            row[0] == "invokedynamic" and any(row[2].startswith("InvokeDynamic #" + str(i) + ":") for i in ctor_boot)
                            for row in body.values()):
                            factory_ids.add(key[0])
                    require(factory_ids, "entity registry constructor factories not located")
                selected_boot = {i for i, value in enumerate(boot)
                                 if any('"' + v + '"' in json.dumps(value) for v in factory_ids)}
                if name == "AMEntityRegistry":
                    record["constructor_bootstraps"] = {str(i):boot[i] for i in sorted(ctor_boot)}
                record["selected_bootstraps"] = {str(i):boot[i] for i in sorted(selected_boot)}
            for key, body in sorted(bodies.items()):
                method = key[0]
                if not body:
                    continue
                if name in CANDIDATES:
                    keep = method in ACTIVATION | EXTRA_ITEM
                elif name in CONSUMERS:
                    keep = (method in {"defineSynchedData","onJoinWorld","hasLineOfSight","sync"} or bool(EFFECT_METHOD.search(method))) and not re.search(r"(?i)(render|texture|particle|sound|animation|model|tooltip)",method)
                elif name == "AMCompat":
                    keep = method in ROOTS["AMCompat"] | {"swing","drop","swingingArm","shieldProperties","getDamageBonus","hurt","enchantDamageEffects","attackDamageOf","spawnAtLocation","consume","repairableWith","attributeModifier","lambda$attackDamageOf$0","getInt","getUUID","putUUID"}
                elif name == "ServerEvents":
                    keep = method in {"onLevelTick","onUseItem","onUseItemAir","interactWithEntity"} or any("SHIELD_OF_THE_DEEP" in row[2] or "LassoRemovedAlexsMobs" in row[2] for row in body.values()) or any(
                        any("/"+v in row[2] for v in ("TendonWhipUtil","VineLassoUtil","SquidGrappleUtil","ItemTendonWhip","ItemShieldOfTheDeep")) for row in body.values())
                elif name in {"AMConfig","CommonConfig"}:
                    keep = method in {"<init>","<clinit>","bake","refresh"} and any(CONFIG_PATTERN.search(row[2]) for row in body.values())
                elif name in {"AMItemRegistry","AMEntityRegistry"}:
                    keep = method in factory_ids or method in {"<clinit>","regItem","registerEntity"}
                elif name == "EntityCrimsonMosquito":
                    keep = method in {"getBloodLevel","setBloodLevel","defineSynchedData"}
                elif name in {"MenuTransmutationTable$1", "MenuTransmutationTable$2"}:
                    keep = True
                elif name in {"AMMenuRegistry", "AMBlockRegistry", "AlexsMobs"}:
                    keep = method in {"<clinit>", "setup"}
                elif name == "ItemShatteredDimensionalCarver":
                    keep = method in {"onPortalOpen","<init>"}
                else:
                    keep = True
                if not keep:
                    continue
                projected = summarize(reader,key,body)
                ins = projected.pop("instructions")
                if name in {"AMConfig","CommonConfig"}:
                    indices = {i for j,row in enumerate(ins) if CONFIG_PATTERN.search(row["symbol"])
                               for i in range(max(0,j-18),min(len(ins),j+8))}
                    ins = [ins[i] for i in sorted(indices)]
                elif name in {"AMItemRegistry","AMEntityRegistry"} and method=="<clinit>":
                    indices = {i for j,row in enumerate(ins) if (row["opcode"]=="invokedynamic" and
                               any(row["symbol"].startswith("InvokeDynamic #"+str(k)+":") for k in selected_boot))
                               for i in range(max(0,j-4),min(len(ins),j+8))}
                    ins = [ins[i] for i in sorted(indices)]
                elif name in {"AMMenuRegistry", "AMBlockRegistry", "AlexsMobs"}:
                    indices = {i for j,row in enumerate(ins) if re.search(r"(?i)transmut",row["symbol"])
                               for i in range(max(0,j-8),min(len(ins),j+12))}
                    ins = [ins[i] for i in sorted(indices)]
                projected["rows"] = ins
                projected["retained_rows"] = len(ins)
                record["methods"][method+key[1]] = projected
            # Resolve dynamic bindings in the bounded retained method rows.
            used = {int(match.group(1))
                    for method_data in record["methods"].values()
                    for row in method_data["rows"]
                    if (match := re.match(r"InvokeDynamic #(\d+):", row["symbol"]))}
            boots = reader.attributes.get("bootstrap_methods", [])
            require(all(i < len(boots) for i in used), "invalid bootstrap index")
            record["retained_bootstraps"] = {str(i):boots[i] for i in sorted(used)}
            record["declared_methods"] = [{"name":x["name"], "descriptor":x["descriptor"],
                                           "code_sha256":x.get("code_sha256")} for x in reader.methods]
            require(record["methods"], "no relevant method selected: "+name)
            records[name] = record
        resources = {}
        for p in sorted(names):
            if p.startswith("data/alexsmobs/") and not p.endswith("/") and (
                any(re.search(r"(?i)(blood_sprayer|enderiophage_rocket|hemolymph_blaster|pocket_sand|shield_of_the_deep|squid_grapple|stink_ray|tendon_whip|vine_lasso|dimensional_carver|void_worm|transmutation_table|mysterious_worm)",p) for _ in [0])
                or "/damage_type/" in p):
                if p.endswith(".json"):
                    raw=z.read(p)
                    resources[p]={"sha256":digest(raw),"data":json.loads(raw)}
    report={"artifact":identity,"scope":"STATIC_CAUSAL_CONSUMER_DISCOVERY_ONLY",
            "records":records,"resources":resources,"mutation":"NO_MUTATION",
            "physical_qa":"NOT_TESTED","mutating_hook":"NOT_VERIFIED","universe_closed":False}
    blob=canonical(report).encode("utf8")
    require(len(blob)<12_000_000,"consumer report exceeds bound")
    with output.open("xb") as f:
        f.write(blob)
    for name, obj in records.items():
        print("CONSUMER",name,obj["class_sha256"],len(obj["methods"]),
              sum(v["retained_rows"] for v in obj["methods"].values()))
    print("CONSUMER_REPORT_BYTES",len(blob),"CONSUMER_REPORT_SHA256",digest(blob))


# Final bounded pass: only missing native consumers and changed historical
# roots. Retain the earlier report modes for reproduction; do not repeat them.
CLOSURE_ROOTS = {
    "ItemDimensionalCarver": {"onPortalOpen", "releaseUsing", "releaseUsingImpl", "onUseTick"},
    "AMCompat": {"swing", "hurt", "getDamageBonus", "attackDamageOf", "lambda$attackDamageOf$0"},
    "MenuTransmutationTable$1": None,
    "MenuTransmutationTable$2": None,
    "AMMenuRegistry": {"<clinit>", "lambda$static$0"},
    "AMBlockRegistry": {"<clinit>", "registerBlockAndItem", "regBlock", "lambda$registerBlockAndItem$25"},
    "AlexsMobs": {"setup", "registerMessage"},
    "AMNeoNetwork": {"registerMessage", "registerPayloads", "register", "lambda$register$0"},
    "EffectExsanguination": None,
    "AMEffectRegistry": {"<clinit>"},
    "ILeftClick": None,
    "ServerEvents": {"onPlayerLeftClick", "onLivingAttack", "onPlayerAttackEntityEvent"},
}
CLOSURE_TOKENS = ("transmut", "exsanguination", "ileftclick", "onleftclick", "shield_of_the_deep")
def closure_snapshot(jar, version, javap):
    identity = fingerprint(jar, version)
    with ZipFile(jar) as z:
        names = z.namelist()
        require(len(names) == len(set(names)) == PINS[version][4], "ZIP roster drift")
        paths = sorted(n for n in names if n.endswith(".class"))
        require(len(paths) == PINS[version][3], "class roster drift")
        roots = {}
        for name, selected in CLOSURE_ROOTS.items():
            matches = [p for p in paths if p.startswith(PREFIX) and p.rsplit("/",1)[-1] == name+".class"]
            require(len(matches) == 1, "missing/ambiguous root "+name)
            roots[matches[0]] = selected
        # Read typed constants only, not every method body. Select genuine
        # ILeftClick/Exsanguination and field consumers, not string mentions.
        targets = (PREFIX+"item/ILeftClick", PREFIX+"effect/EffectExsanguination")
        field_names = {"SHIELD_OF_THE_DEEP", "EXSANGUINATION"}
        callers = {}
        for path in paths:
            if not path.startswith(PREFIX):
                continue
            reader = ClassReader(z.read(path))
            refs = []
            for i, entry in enumerate(reader.pool):
                if entry is None or entry[0] not in (9,10,11):
                    continue
                ref = reader.resolve(i)
                if ref[1] in targets or (entry[0]==9 and ref[2][1] in field_names):
                    refs.append({"index":i,"reference":ref})
            if refs:
                callers[path] = refs
        require(len(callers) <= 60, "material consumer roster exceeds bound")
        records = {}
        for path in sorted(set(roots)|set(callers)):
            raw = z.read(path)
            reader = ClassReader(raw)
            short = reader.name.rsplit("/",1)[-1]
            selected = roots.get(path,set())
            coded = any("code_sha256" in method for method in reader.methods)
            bodies = disassemble(jar,javap,reader.name) if coded else {}
            boots = reader.attributes.get("bootstrap_methods", [])
            # Discover suppliers from the actual transmutation/effect
            # registry windows, then retain their named factories.
            factory_names = set()
            if short in {"AMBlockRegistry","AMEffectRegistry","AMMenuRegistry"}:
                for (name,desc),body in bodies.items():
                    if name != "<clinit>":
                        continue
                    ins = sorted(body.items())
                    for i,(_,row) in enumerate(ins):
                        if any(t in row[2].lower() for t in ("transmutation_table","exsanguination")):
                            for _, nearby in ins[max(0,i-6):i+14]:
                                match = re.match(r"InvokeDynamic #(\d+):",nearby[2])
                                if match:
                                    boot = boots[int(match.group(1))]
                                    for method in reader.methods:
                                        if method["name"].startswith("lambda$") and '"'+method["name"]+'"' in json.dumps(boot):
                                            factory_names.add(method["name"])
                # Nested handles in factory bodies are retained below.
            record = {"class_sha256":digest(raw),"path":path,"parent":reader.parent,
                      "interfaces":reader.interfaces,"fields":reader.fields,
                      "declared_methods":[{"name":m["name"],"descriptor":m["descriptor"],
                                           "code_sha256":m.get("code_sha256")} for m in reader.methods],
                      "methods":{}, "typed_calls":callers.get(path,[])}
            for key,body in sorted(bodies.items()):
                if not body:
                    continue
                name = key[0]
                exact_ref = any(any(t in row[2].lower() for t in CLOSURE_TOKENS) for row in body.values())
                # No blanket audit of unrelated registry/setup bodies.
                if not ((path in roots and (selected is None or name in selected or name in factory_names))
                        or (path in callers and exact_ref)):
                    continue
                method = summarize(reader,key,body)
                ins = method.pop("instructions")
                if name in {"<clinit>","setup"} and short in {"AMBlockRegistry","AMEffectRegistry","AMMenuRegistry","AlexsMobs"}:
                    indices = {i for j,row in enumerate(ins) if any(t in row["symbol"].lower() for t in ("transmut","exsanguination","swingarm"))
                               for i in range(max(0,j-8),min(len(ins),j+15))}
                    ins = [ins[i] for i in sorted(indices)]
                # Record semantic projection: only remove a leading constant
                # pool index when javap resolved its symbolic meaning; retain
                # all other operands, offsets, branch targets and call kind.
                normal = []
                for row in ins:
                    operand = row["operand"]
                    if row["symbol"]:
                        operand = re.sub(r"^#\d+", "#CP", operand)
                    normal.append([row["offset"],row["opcode"],operand,row["symbol"]])
                used = {int(match.group(1)) for row in ins
                        if (match := re.match(r"InvokeDynamic #(\d+):",row["symbol"]))}
                require(all(i<len(boots) for i in used),"bad bootstrap index")
                method["retained_rows"] = len(ins)
                method["rows"] = ins
                method["resolved_projection_sha256"] = digest(canonical(normal).encode())
                method["bootstraps"] = {str(i):boots[i] for i in sorted(used)}
                record["methods"][name+key[1]] = method
            records[short] = record
        return {"artifact":identity,"class_count":len(paths),"typed_caller_paths":sorted(callers),"records":records}

def closure_pass(old, new, javap, output):
    require(not output.exists(), "closure output must be new")
    prior = closure_snapshot(old,"2.1.13",javap)
    current = closure_snapshot(new,"2.3.0",javap)
    carver = {}
    for key, row in prior["records"]["ItemDimensionalCarver"]["methods"].items():
        other = current["records"]["ItemDimensionalCarver"]["methods"].get(key)
        carver[key] = {"old":row["resolved_projection_sha256"],
                       "new":other["resolved_projection_sha256"] if other else None,
                       "equal":bool(other and row["resolved_projection_sha256"]==other["resolved_projection_sha256"])}
    report = {"scope":"BOUNDED_REMAINING_NATIVE_CAUSAL_EVIDENCE_ONLY",
              "old":prior,"new":current,"carver_projection_comparison":carver,
              "mutation":"NO_MUTATION","physical_qa":"NOT_TESTED","mutating_hook":"NOT_VERIFIED",
              "universe_closed":False}
    blob = canonical(report).encode("utf8")
    require(len(blob)<8_000_000,"closure report exceeds bound")
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("xb") as f:
        f.write(blob)
    print("CARVER_PROJECTIONS",json.dumps(carver,sort_keys=True))
    for version,data in (("old",prior),("new",current)):
        print("CLOSURE_CALLERS",version,json.dumps(data["typed_caller_paths"]))
        for name,obj in data["records"].items():
            print("CLOSURE_CLASS",version,name,obj["class_sha256"],len(obj["methods"]))
    print("CLOSURE_REPORT_BYTES",len(blob),"CLOSURE_REPORT_SHA256",digest(blob))



# Additional independent objects discovered in the exact archive roster.
# Full native methods are retained for the small effect/enchantment/damage
# classes, plus methods with direct typed references. This does not establish
# indirect call-graph closure or a certificate by itself.
def independent_objects_pass(jar, javap, output, version="2.3.0"):
    identity = fingerprint(jar, version)
    require(not output.exists(), "independent output must be new")
    with ZipFile(jar) as z:
        names = z.namelist()
        require(len(names) == len(set(names)) == PINS[version][4], "ZIP roster drift")
        paths = sorted(n for n in names if n.endswith(".class"))
        require(len(paths) == PINS[version][3], "class roster drift")
        roots = {
            p for p in paths if p.startswith(PREFIX) and (
                p.startswith(PREFIX + "effect/")
                or p.startswith(PREFIX + "enchantment/")
                or p.startswith(PREFIX + "misc/AMDamageTypes")
            )
        }
        if version == "2.3.0":
            require(sum(p.startswith(PREFIX + "effect/Effect") for p in roots) == 18,
                    "effect implementation roster drift")
        owners = {p.removesuffix(".class") for p in roots}
        # Exsanguination implementation and direct users already have a
        # certified read-only proof. Registry is retained for all identities.
        skip_owner = PREFIX + "effect/EffectExsanguination"
        roots.remove(skip_owner + ".class")
        owners.remove(skip_owner)
        callers = {}
        records = {}
        for path in paths:
            if not path.startswith(PREFIX):
                continue
            raw = z.read(path)
            reader = ClassReader(raw)
            require(reader.name + ".class" == path, "class name mismatch")
            refs = []
            for i, entry in enumerate(reader.pool):
                if entry is None or entry[0] not in (9, 10, 11):
                    continue
                ref = reader.resolve(i)
                if ref[1] not in owners:
                    continue
                if ref[1] == PREFIX + "effect/AMEffectRegistry" and ref[2][1] == "EXSANGUINATION":
                    continue
                refs.append({"index": i, "reference": ref})
            if refs:
                callers[path] = refs
        require(len(callers) <= 200, "independent typed consumer roster exceeds bound")
        for path in sorted(roots | set(callers)):
            raw = z.read(path)
            reader = ClassReader(raw)
            refs = callers.get(path, [])
            boots = reader.attributes.get("bootstrap_methods", [])
            record = {"path": path, "class_sha256": digest(raw),
                      "parent": reader.parent, "interfaces": reader.interfaces,
                      "fields": reader.fields, "typed_calls": refs,
                      "declared_methods": [{"name": m["name"], "descriptor": m["descriptor"],
                                            "code_sha256": m.get("code_sha256")} for m in reader.methods],
                      "methods": {}}
            bodies = disassemble(jar, javap, reader.name) if any(
                "code_sha256" in m for m in reader.methods) else {}
            for key, body in sorted(bodies.items()):
                if not body:
                    continue
                matched = any(
                    ref["reference"][1] + "." + ref["reference"][2][1] in row[2]
                    or ref["reference"][1] + '."' + ref["reference"][2][1] + '"' in row[2]
                    for row in body.values() for ref in refs)
                # Some javap references are local/unqualified; a root is
                # fully retained, and missing consumer methods stay explicit.
                if path not in roots and not matched:
                    continue
                method = summarize(reader, key, body)
                ins = method.pop("instructions")
                used = {int(m.group(1)) for row in ins
                        if (m := re.match(r"InvokeDynamic #(\d+):", row["symbol"]))}
                require(all(i < len(boots) for i in used), "bad bootstrap index")
                method["rows"] = ins
                method["retained_rows"] = len(ins)
                method["bootstraps"] = {str(i): boots[i] for i in sorted(used)}
                record["methods"][key[0] + key[1]] = method
            records[path] = record
        resources = {}
        for path in sorted(names):
            if not path.startswith("data/") or not path.endswith(".json"):
                continue
            if not any("/" + kind + "/" in path for kind in ("damage_type", "enchantment", "mob_effect", "potion")):
                continue
            raw = z.read(path)
            if not path.startswith("data/alexsmobs/") and b"alexsmobs:" not in raw:
                continue
            resources[path] = {"sha256": digest(raw), "data": json.loads(raw)}
    report = {"artifact": identity, "scope": "INDEPENDENT_EFFECT_ENCHANTMENT_DAMAGE_STATIC_DISCOVERY_ONLY",
              "root_paths": sorted(roots), "typed_caller_paths": sorted(callers),
              "records": records, "resources": resources,
              "new_certificates": 0, "universe_closed": False,
              "mutation": "NO_MUTATION", "physical_qa": "NOT_TESTED", "mutating_hook": "NOT_VERIFIED"}
    blob = canonical(report).encode("utf8")
    require(len(blob) < 24_000_000, "independent report exceeds bound")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as f:
        f.write(blob)
    print("INDEPENDENT_ROOTS", len(roots), "TYPED_CALLERS", len(callers),
          "RESOURCES", len(resources), "REPORT_SHA256", digest(blob))



# Follow only known, materially missing producer/consumer methods. The previous
# independent.json remains the evidence for 2.3.0 root bodies, not replayed here.
GAP_METHODS = {
    "AMCompat": {"isArthropod", "attrModId", "hasModifier", "rl", "isEdible",
                 "getFoodProperties", "isMeat", "enchantLevel", "enchantHolder", "effect"},
    "AMBlockPos": {"fromCoords"},
    "EffectDebilitatingSting": {"isEntityInsideOpaqueBlock"},
    "ClientEvents": {"clientTick", "tickClinging", "onRenderWorldLastEvent", "updateAllChunks",
                     "flipUpsideDown", "onGetStarBrightness"},
    "CameraMixin": None,
    "LivingEntityMixin": None,
    "LavaVisionFluidRenderer": None,
    "LavaVisionFluidRenderer$1": None,
    "EntitySunbird": {"getScorchArea", "getScorchingMobs", "setScorching", "isScorching", "defineSynchedData"},
    "EntityStraddleboard": {"getEnchant", "getItemBoard", "getItemStack", "setItemStack",
                           "canJump", "onPlayerJump", "tickMovement", "hurt", "isRemoveLogic",
                           "getControllingPassenger", "getControllingPlayer", "addAdditionalSaveData",
                           "readAdditionalSaveData", "interact", "defineSynchedData"},
    "EntityEnderiophage": {"onSpawnFromEffect", "setStandardFleeTime", "setSkinForDimension", "isMissingEye"},
    "EntityRockyRoller": {"isHangingDripstone", "handleRoll", "launch", "tick"},
    "EntityTiger": {"getChanceForEffect", "registerGoals", "defineSynchedData", "<clinit>"},
    "EntityTiger$AIMelee": {"<init>", "canUse", "stop"},
    "EntityCrimsonMosquito": {"registerGoals", "<clinit>"},
    "EntityOrca": {"registerGoals"},
    "EntityOrca$SwimWithPlayerGoal": None,
    "EntityJerboa": {"isFood"},
    "EntityTarantulaHawk$AIMelee": {"<init>", "canUse", "start", "stop"},
    "EntityTarantulaHawk": {"registerGoals", "spawnChildFromBreeding"},
    "EntityFarseer$AttackGoal": {"willLaserHit", "canUse", "stop"},
    "GrizzlyBearAIAprilFools": {"<init>", "canUse", "canContinueToUse", "start", "stop"},
    "EntityGrizzlyBear": {"registerGoals"},
    "AlexsMobs": {"isAprilFools", "setup", "setupClient", "<clinit>"},
    "CommonProxy": {"init", "commonInit", "setup"},
    "ClientProxy": {"init", "clientInit", "setup"},
    "ServerEvents": {"onInteractWithEntity", "onInteractWithEntitySpecific",
                     "lambda$onInteractWithEntity$2", "lambda$onInteractWithEntitySpecific$3"},
    "AMItemRegistry": {"<clinit>"},
}
GAP_CALL_NAMES = {"shouldSerpentFriend", "earthquake", "isFlippedUpsideDown", "isUpsideDown",
                  "applyEarthquakeShake", "tickClinging"}
GAP_FIELD_NAMES = {"LAST_SCARED_MOB_ID", "jumpFor", "removeIn", "returnToPlayer"}
GAP_REGISTRY_FIELDS = {"GAZELLE_HORN", "ENDER_FLU", "MOSQUITO_REPELLENT"}
def gap_snapshot(jar, version, javap, gap_methods=None, call_names=None, field_names=None):
    gap_methods = GAP_METHODS if gap_methods is None else gap_methods
    call_names = GAP_CALL_NAMES if call_names is None else call_names
    field_names = GAP_FIELD_NAMES if field_names is None else field_names
    identity = fingerprint(jar, version)
    with ZipFile(jar) as z:
        names = z.namelist()
        require(len(names) == len(set(names)) == PINS[version][4], "ZIP roster drift")
        paths = sorted(n for n in names if n.endswith(".class"))
        require(len(paths) == PINS[version][3], "class roster drift")
        roots = {}
        absent = []
        for name, selected in gap_methods.items():
            found = [p for p in paths if p.startswith(PREFIX) and p.rsplit("/",1)[-1] == name+".class"]
            require(len(found) <= 1, "ambiguous gap root " + name)
            if found:
                roots[found[0]] = selected
            else:
                absent.append(name)
        callers = {}
        for path in paths:
            if not path.startswith(PREFIX):
                continue
            reader = ClassReader(z.read(path))
            refs = []
            for i, entry in enumerate(reader.pool):
                if entry is None or entry[0] not in (9,10,11):
                    continue
                ref = reader.resolve(i)
                owner, name = ref[1], ref[2][1]
                if owner.startswith(PREFIX) and ((entry[0] in (10,11) and name in call_names)
                                                  or (entry[0] == 9 and name in field_names)):
                    refs.append({"index":i,"reference":ref})
            if refs:
                callers[path] = refs
        require(len(callers) <= 60, "gap caller roster exceeds bound")
        records = {}
        for path in sorted(set(roots) | set(callers)):
            raw = z.read(path)
            reader = ClassReader(raw)
            short = reader.name.rsplit("/",1)[-1]
            selected = roots.get(path,set())
            boots = reader.attributes.get("bootstrap_methods", [])
            refs = callers.get(path, [])
            members = [{"name":m["name"],"descriptor":m["descriptor"],"code_sha256":m.get("code_sha256")}
                       for m in reader.methods]
            record = {"path":path,"class_sha256":digest(raw),"parent":reader.parent,
                      "interfaces":reader.interfaces,"fields":reader.fields,
                      "typed_calls":refs,"declared_methods":members,"methods":{},
                      "selected_missing":sorted(set(selected or ()) - {m["name"] for m in members})}
            bodies = disassemble(jar,javap,reader.name) if any("code_sha256" in m for m in reader.methods) else {}
            factories = set()
            if short == "AMItemRegistry":
                # Discover the two effect-food factories and the gazelle horn
                # binding from actual symbols, not fixed lambda numbers.
                for key, body in bodies.items():
                    if key[0].startswith("lambda$") and any(
                            any(re.search(r"\b"+f+r":", row[2]) for f in ("ENDER_FLU","MOSQUITO_REPELLENT"))
                            for row in body.values()):
                        factories.add(key[0])
            for key, body in sorted(bodies.items()):
                if not body:
                    continue
                name = key[0]
                matches = any(any(
                    ref["reference"][1]+"."+ref["reference"][2][1]+":" in row[2]
                    or (ref["reference"][1] == reader.name and
                        (" "+ref["reference"][2][1]+":") in row[2])
                    for ref in refs) for row in body.values())
                if not ((path in roots and (selected is None or name in selected or name in factories)) or matches):
                    continue
                method = summarize(reader,key,body)
                ins = method.pop("instructions")
                if short == "AMItemRegistry" and name == "<clinit>":
                    # Preserve exact registry windows and resolved bootstrap
                    # targets, not the unrelated item registry body.
                    factory_boots = {i for i, boot in enumerate(boots)
                                     if any('"'+f+'"' in json.dumps(boot) for f in factories)}
                    hits = set()
                    for i,row in enumerate(ins):
                        m = re.match(r"InvokeDynamic #(\d+):",row["symbol"])
                        if (m and int(m.group(1)) in factory_boots) or "GAZELLE_HORN:" in row["symbol"]:
                            hits.update(range(max(0,i-9),min(len(ins),i+10)))
                        if "TARANTULA_HAWK_ELYTRA:" in row["symbol"]:
                            hits.update(range(max(0,i-48),min(len(ins),i+12)))
                    ins = [ins[i] for i in sorted(hits)]
                used = {int(m.group(1)) for row in ins
                        if (m:=re.match(r"InvokeDynamic #(\d+):",row["symbol"]))}
                require(all(i<len(boots) for i in used),"invalid gap bootstrap")
                method["rows"] = ins
                method["retained_rows"] = len(ins)
                method["bootstraps"] = {str(i):boots[i] for i in sorted(used)}
                record["methods"][name+key[1]] = method
            records[path] = record
        resources = {}
        # Damage tags may reference other tags. Retain all damage_type tags
        # shipped by this exact provider archive, not only direct ID hits.
        for path in sorted(names):
            if not path.endswith(".json"):
                continue
            raw = z.read(path) if path.startswith("data/") else None
            keep = (raw is not None and (
                "/tags/damage_type/" in path or "/damage_type/" in path
                or ("/tags/" in path and (any(x in path.lower() for x in
                    ("straddleboard_enchantable","jerboa_begs_for","endergrade_breedables","arthropod","meat"))
                    or any(x in raw for x in (b"alexsmobs:board_return",b"alexsmobs:lavawax",
                        b"alexsmobs:serpentfriend",b"alexsmobs:straddle_jump"))))))
            if keep:
                resources[path] = {"sha256":digest(raw),"data":json.loads(raw)}
        return {"artifact":identity,"absent_roots":absent,
                "typed_caller_paths":sorted(callers),"records":records,"resources":resources}
def remaining_pass(old,new,javap,output):
    require(not output.exists(), "remaining output must be new")
    a=gap_snapshot(old,"2.1.13",javap)
    b=gap_snapshot(new,"2.3.0",javap)
    report={"scope":"BOUNDED_MISSING_HELPERS_AND_TAGS_ONLY","old":a,"new":b,
            "mutation":"NO_MUTATION","physical_qa":"NOT_TESTED","mutating_hook":"NOT_VERIFIED",
            "universe_closed":False,"new_certificates":0}
    blob=canonical(report).encode("utf8")
    require(len(blob)<18_000_000,"gap report exceeds bound")
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("xb") as f:
        f.write(blob)
    for v,data in (("old",a),("new",b)):
        print("GAPS",v,"classes",len(data["records"]),"resources",len(data["resources"]),
              "absent",data["absent_roots"])
    print("GAP_REPORT_BYTES",len(blob),"GAP_REPORT_SHA256",digest(blob))



# The previous remaining/independent reports are immutable evidence. This
# pass only retains missing native helper/predicate/goal bodies and material
# config windows; no replay of completed independent effects.
LAST_GAP_METHODS = {
    "AMCompat": {"attributeModifier", "spawnAtLocation", "isInvulnerableTo", "getNearestPlayer"},
    "AMCompat$Meats": {"<clinit>"},
    "EntityStraddleboard": {"isOnLava", "isInLava"},
    "EntityBoneSerpent": {"<clinit>", "registerGoals"},
    "EntitySunbird": {"<clinit>"},
    "EntityOrca": {"<clinit>"},
    "EntityCrimsonMosquito$FlyAwayFromTarget": {"<init>", "canUse", "canContinueToUse", "start", "stop", "tick"},
    "EntityCrimsonMosquito$FlyTowardsTarget": {"<init>", "canUse", "canContinueToUse", "start", "stop", "tick"},
    "EntityAINearestTarget3D": {"<init>", "canUse", "findTarget"},
    "EntityFarseer": {"calculateLaserHit", "canUseLaser"},
    "AMConfig": {"<clinit>", "bake", "refresh"},
    "CommonConfig": {"<init>", "<clinit>"},
}
LAST_GAP_CALLS = {"isOnLava", "shouldSerpentFriend", "calculateLaserHit", "canUseLaser"}
LAST_GAP_FIELDS = {"REPELLENT", "NO_REPELLENT", "SCORCH_PRED", "PLAYER_PREDICATE"}

def last_gaps_pass(old, new, javap, output):
    require(not output.exists(), "last gaps output must be new")
    reports = {}
    for jar, version, key in ((old, "2.1.13", "old"), (new, "2.3.0", "new")):
        data = gap_snapshot(jar, version, javap, LAST_GAP_METHODS,
                            LAST_GAP_CALLS, LAST_GAP_FIELDS)
        # Retain relevant config operands and neighboring instructions only.
        # Keep class/method identity and declared hashes. A window is not a
        # complete method body and cannot prove unrelated configuration.
        pattern = re.compile(r"(?i)(lavaOpacity|shadersCompat|superSecretSettings)")
        for path, record in data["records"].items():
            if path.rsplit("/", 1)[-1] not in {"AMConfig.class", "CommonConfig.class"}:
                continue
            for method in record["methods"].values():
                rows = method["rows"]
                indices = {i for j, row in enumerate(rows) if pattern.search(row["symbol"])
                           for i in range(max(0, j-18), min(len(rows), j+8))}
                method["rows"] = [rows[i] for i in sorted(indices)]
                method["retained_rows"] = len(method["rows"])
        reports[key] = data
    report = {"scope": "BOUNDED_FINAL_MISSING_NATIVE_HELPERS_ONLY", **reports,
              "mutation": "NO_MUTATION", "physical_qa": "NOT_TESTED",
              "mutating_hook": "NOT_VERIFIED", "universe_closed": False,
              "new_certificates": 0}
    blob = canonical(report).encode("utf8")
    require(len(blob) < 18_000_000, "last gap report exceeds bound")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as f:
        f.write(blob)
    print("LAST_GAPS_REPORT_BYTES", len(blob), "LAST_GAPS_REPORT_SHA256", digest(blob))



# Residual provider discovery. Reuse the same fingerprint and reader; no
# replay of already-certified objects and no inferred universe closure.
def residual_pass(old, javap, output):
    selectors = {
        "EntitySunbird$1": None,
        "EntitySunbird": {"registerGoals", "setScorching", "isScorching"},
        "EntityBoneSerpent": {"tick", "aiStep"},
        "EntityTarantulaHawk": {"tick", "aiStep", "addAdditionalSaveData", "readAdditionalSaveData"},
        "EntityTarantulaHawk$AIMelee": {"tick", "canContinueToUse"},
        "MessageTarantulaHawkSting$Handler": None,
        "AMBlockPos": {"fromVec3"},
    }
    data = gap_snapshot(old, "2.1.13", javap, selectors,
                        {"setScorching", "getScorchingMobs", "shouldSerpentFriend"},
                        {"SCORCH_PRED", "STRADDLEBOARD_FRIENDLY", "DEBILITATING_STING"})
    with ZipFile(old) as z:
        roster = sorted(n for n in z.namelist() if n.startswith(PREFIX) and n.endswith(".class"))
        inventory = {}
        registries = {}
        names = {"AMItemRegistry", "AMEntityRegistry", "AMBlockRegistry", "AMTileEntityRegistry"}
        for path in roster:
            short = path.rsplit("/", 1)[-1].removesuffix(".class")
            family = path[len(PREFIX):].split("/", 1)[0]
            if family not in {"item", "block", "tileentity", "entity", "message"} and short not in names:
                continue
            raw = z.read(path)
            rd = ClassReader(raw)
            inventory[path] = {"class_sha256": digest(raw), "parent": rd.parent, "interfaces": rd.interfaces,
                               "methods": [{"name": m["name"], "descriptor": m["descriptor"],
                                            "access": m["access"]} for m in rd.methods]}
            if short in names:
                methods = disassemble(old, javap, rd.name)
                regs = {}
                for key, body in methods.items():
                    if key[0] != "<clinit>" or not body:
                        continue
                    regs[key[0]+key[1]] = summarize(rd, key, body)
                registries[path] = {"fields": rd.fields, "bootstrap_methods": rd.attributes.get("bootstrap_methods", []),
                                    "initializer": regs}
        resources = {p: digest(z.read(p)) for p in sorted(z.namelist())
                     if p.startswith("data/alexsmobs/") and not p.endswith("/")}
    report = {"scope": "RESIDUAL_NATIVE_BOUNDARIES_AND_ROSTER_DISCOVERY",
              "old": data, "inventory": inventory, "registries": registries,
              "resource_hashes": resources, "mutation": "NO_MUTATION",
              "universe_closed": False, "new_certificates": 0, "physical_qa": "NOT_TESTED"}
    write_residual(report, output)


def write_residual(report, output):
    blob = canonical(report).encode("utf8")
    require(len(blob) < 20_000_000, "residual report exceeds bound")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as stream:
        stream.write(blob)
    print("RESIDUAL_REPORT_BYTES", len(blob), "SHA256", digest(blob))


# Narrow host closure for the three outstanding cards. The host distributions
# are pinned to the exact previously validated NeoForge 21.1.250 artifacts.
def host_residual_pass(server, srg, javap, output):
    pins = [(server, 5675624, "1808fab692dc44b2d474295d1cdd9f1fe8a7dceab4f594210873646fafdf1359"),
            (srg, 14246609, "26ca9c40d7e1681190b428583c38816852218e78df3f8bdb60a59a78503aec71")]
    identity = {}
    for path, size, sha in pins:
        raw = path.read_bytes()
        require(len(raw) == size and digest(raw) == sha, "host artifact drift " + path.name)
        identity[path.name] = {"size_bytes": size, "sha256": sha}
    p = "net/minecraft/world/"
    selectors = {
        p+"effect/MobEffects": {"<clinit>"},
        p+"entity/ai/attributes/Attributes": {"<clinit>"},
        p+"entity/ai/attributes/RangedAttribute": {"<init>", "sanitizeValue"},
        p+"entity/LivingEntity": {"knockback"},
        p+"entity/projectile/FireworkRocketEntity": {"<init>", "defineSynchedData", "tick", "explode",
            "dealExplosionDamage", "onHitEntity", "onHitBlock", "onHit", "addAdditionalSaveData",
            "readAdditionalSaveData", "getItem", "getFireworks", "hasExplosion", "isAttachedToEntity"},
        p+"entity/projectile/Projectile": {"setOwner", "getOwner", "addAdditionalSaveData", "readAdditionalSaveData"},
    }
    records = {}
    with ZipFile(server) as overlay, ZipFile(srg) as base:
        for owner, selected in selectors.items():
            path = owner+".class"
            source = overlay if path in overlay.namelist() else base
            require(path in source.namelist(), "host class absent " + owner)
            raw = source.read(path)
            rd = ClassReader(raw)
            methods = {}
            for key, body in disassemble(str(server)+":"+str(srg), javap, owner).items():
                if key[0] in selected and body:
                    methods[key[0]+key[1]] = summarize(rd, key, body)
            records[owner] = {"source": "overlay" if source is overlay else "srg",
                              "class_sha256": digest(raw), "fields": rd.fields, "methods": methods,
                              "selected_missing": sorted(selected - {m["name"] for m in rd.methods})}
    write_residual({"scope": "HOST_BOUNDARY_DISCOVERY_ONLY", "neoforge": "21.1.250",
                    "artifact": identity, "records": records, "mutation": "NO_MUTATION",
                    "physical_qa": "NOT_TESTED", "new_certificates": 0}, output)


# Focused successor to residual.json: only the newly inventoried mechanics,
# and the remaining exact tag/host consumers. Earlier evidence stays immutable.
def interoperability_pass(old, javap, output):
    groups = {
        "blocks": (
            {"BlockBananaPeel": {"entityInside"},
             "BlockCapsid": {"useItemOn", "amUse", "onRemove", "getTicker"},
             "TileEntityCapsid": {"commonTick", "tick", "setItem", "saveAdditional", "loadAdditional"},
             "BlockGustmaker": {"neighborChanged", "tick", "tickGustmaker", "getDispensePosition"},
             "EntityGust": None,
             "BlockSculkBoomer": {"neighborChanged", "getListener", "getTicker", "updateState"},
             "TileEntitySculkBoomer": None,
             "AMTagRegistry": {"<clinit>"}},
            {"tickGustmaker", "handleGameEvent"}, {"SUNBIRD_SCORCH_TARGETS"}),
        "equipment": (
            {"AMItemRegistry": {"lambda$static$"+str(i) for i in (7,32,35,38,62,76,77,83,87,98,108,126,131,136,139)},
             "ItemModArmor": {"<init>", "inventoryTick", "onArmorTick"},
             "FlyingFishBootsUtil": None, "RockyChestplateUtil": None,
             "ItemTarantulaHawkElytra": {"use", "canElytraFly", "elytraFlightTick", "isUsable"}},
            {"tickFlyingFishBoots", "tickRockyRolling", "rollFor"},
            {"ROADRUNNER_BOOTS", "CENTIPEDE_LEGGINGS", "MOOSE_HEADGEAR", "FROSTSTALKER_HELMET",
             "ROCKY_CHESTPLATE", "FLYING_FISH_BOOTS", "UNSETTLING_KIMONO"}),
        "actions": (
            {"ItemEcholocator": None, "EntityCachalotEcho": {"tick", "onHitBlock", "onEntityHit", "setShooter", "getShooter"},
             "ItemFalconryGlove": {"onLeftClick", "<init>"}, "ItemGhostlyPickaxe": None,
             "ItemSkelewagSword": None, "ItemStraddleboard": {"use"},
             "EntityStraddleboard": {"tick", "tickMovement", "interact", "hurt", "addAdditionalSaveData", "readAdditionalSaveData"}},
            {"onLeftClick", "shouldStoreInGhost", "putItemInGhostInventoryOrDrop"},
            {"FALCONRY_GLOVE", "MIMICREAM"}),
        "entities": (
            {"EntityGuster": {"aiStep", "spit", "setLiftedEntity", "getLiftedEntity", "hurt"},
             "EntityMimicOctopus": {"mobInteract", "tick", "mimicEnvironment", "isActiveCamo", "setUpgraded"},
             "EntityMimicube": {"mimicStack", "setItemSlot", "setCombatTask", "doHurtTarget", "performRangedAttack", "tick"},
             "EntityRockyRoller": {"isTarget", "isMoving", "rollFor", "registerGoals"},
             "EntityRockyRoller$AIMelee": None, "EntityRockyRoller$AIRollIdle": None,
             "EntitySkreecher": {"registerGoals", "tick", "hurt", "angerAllNearbyWardens", "getNearbyWardens"},
             "EntitySkreecher$FollowTargetGoal": None},
            set(), set()),
    }
    evidence = {}
    for group, (methods, calls, fields) in groups.items():
        evidence[group] = gap_snapshot(old, "2.1.13", javap, methods, calls, fields)
    with ZipFile(old) as archive:
        resources = {}
        for path in sorted(archive.namelist()):
            if (path.startswith("data/alexsmobs/") and path.endswith(".json") and
                    ("capsid_recipes/" in path or "mimicream" in path or "sunbird_scorch_targets" in path)):
                raw = archive.read(path)
                resources[path] = {"sha256": digest(raw), "data": json.loads(raw)}
        tag = "data/alexsmobs/tags/entity_type/sunbird_scorch_targets.json"
        require(tag in resources, "missing exact Sunbird target tag")
        require(resources[tag]["sha256"] == "515ad14808242f8e6b0dac37733afef81dae259fd198283e0401f0d0d473be51", "Sunbird tag drift")
    write_residual({"scope": "INTEROPERABILITY_NEW_OBJECTS_AND_SUNBIRD_TAG",
                    "groups": evidence, "resources": resources, "universe_closed": False,
                    "new_certificates": 0, "mutation": "NO_MUTATION", "physical_qa": "NOT_TESTED"}, output)


# Follow-up to the already preserved interoperability.json. Collect only
# missing native boundaries, material definitions, and exact data resources.
def catalog_registry_census(jar, javap):
    """Identity inventory only; no inferred relevance or certificate."""
    identity = fingerprint(jar, "2.1.13")
    with ZipFile(jar) as z:
        paths = sorted(z.namelist())
        require(len(paths) == len(set(paths)) == PINS["2.1.13"][4], "ZIP roster drift")
        roots = {}
        for path in paths:
            if not path.startswith(PREFIX) or not path.endswith(".class"):
                continue
            rel = path[len(PREFIX):]
            if not rel.startswith(("item/", "block/", "entity/", "effect/", "enchantment/")) or "$" in rel:
                continue
            raw = z.read(path)
            rd = ClassReader(raw)
            roots[rel] = {"class_sha256": digest(raw), "parent": rd.parent, "interfaces": rd.interfaces,
                          "methods": [{"name": m["name"], "descriptor": m["descriptor"],
                                       "code_sha256": m.get("code_sha256")} for m in rd.methods]}
        registries = {}
        for name in ("AMItemRegistry", "AMEntityRegistry", "AMBlockRegistry"):
            matches = [p for p in paths if p.startswith(PREFIX) and p.endswith("/"+name+".class")]
            require(len(matches) == 1, "registry roster " + name)
            raw = z.read(matches[0])
            rd = ClassReader(raw)
            body = disassemble(jar, javap, rd.name).get(("<clinit>", "()V"))
            require(bool(body), "registry initializer absent " + name)
            report = summarize(rd, ("<clinit>", "()V"), body)
            rows = report["instructions"]
            chosen = [row for row in rows if row["opcode"] in ("ldc", "ldc_w", "putstatic", "invokedynamic")
                      or (row["opcode"].startswith("invoke") and "reg" in row["symbol"].lower())]
            boots = rd.attributes.get("bootstrap_methods", [])
            used = {int(m.group(1)) for row in chosen
                    if (m := re.match(r"InvokeDynamic #(\d+):", row["symbol"]))}
            require(all(i < len(boots) for i in used), "registry bootstrap")
            registries[name] = {"path": matches[0], "class_sha256": digest(raw),
                                "code_sha256": report["declaration"]["code_sha256"],
                                "rows": chosen, "bootstraps": {str(i): boots[i] for i in sorted(used)}}
        return {"artifact": identity, "classes": roots, "registries": registries,
                "data_paths": {p: digest(z.read(p)) for p in paths
                               if p.startswith("data/alexsmobs/") and not p.endswith("/")},
                "scope": "DISCOVERY_ONLY_NO_UNIVERSE_CLOSURE"}


def interoperability_followup_pass(old, javap, output):
    # Retain prior immutable runs; this tranche follows only still-open causal
    # boundaries and a bounded set of newly observed gameplay candidates.
    groups = {
        # Candidate-only: exact census identified these independently useful
        # surfaces, but neither registration nor signature proves behavior.
        "six_native_root_boundaries": {
            "EntityBison": {"registerGoals", "bakeAttributes", "<clinit>", "setCharging", "hurt", "addAdditionalSaveData", "readAdditionalSaveData"},
            "BisonAIMelee": None, "BisonAICharge": None,
            "EntityEndergrade": {"travel", "bakeAttributes", "defineSynchedData", "addAdditionalSaveData", "readAdditionalSaveData", "isSaddled", "setSaddled", "canAddPassenger"},
            "EntityMurmur": {"createHead", "getHead", "getNeckBottom", "tick", "hurt", "registerGoals", "bakeAttributes", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityMurmurHead": {"getBody", "doHurtTarget", "bakeAttributes", "isPulledIn", "setPulledIn", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityPlatypus": {"setSensing", "setDigging", "bakeAttributes", "addAdditionalSaveData", "readAdditionalSaveData", "canTargetItem"},
            "PlatypusAIDigForItems": None,
            "EntityUnderminer": {"registerGoals", "tick", "mobInteract", "onGetItem", "bakeAttributes", "addAdditionalSaveData", "readAdditionalSaveData"},
            "UnderminerAIMine": None,
            "EntityWarpedToad": {"registerGoals", "bakeAttributes", "setTongueLength", "setTongueOut", "defineSynchedData", "addAdditionalSaveData", "readAdditionalSaveData"},
            "WarpedToadAIAttack": None,
        },
        "open_four_contracts": {
            "CapuchinAIMelee": None, "CapuchinAIRangedAttack": None,
            "CapuchinAITargetBalloons": {"canUse", "findNearestTarget", "isSuitableTarget", "start", "stop", "lambda$static$0"},
            "EntityCapuchinMonkey": {"rideTick", "isAlliedTo", "hasDartTarget", "setDartTarget", "defineSynchedData", "dropEquipment"},
            "EntityTossedItem": {"<init>", "defineSynchedData", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityRhinoceros$DefendTrustedTargetGoal": None,
            "EntityRhinoceros$1": None, "EntityRhinoceros$AIAttackNearPlayers": None,
            "EntityRhinoceros": {"lambda$registerGoals$0", "isAlliedTo", "getTrustedUUIDs", "addTrustedUUID", "<clinit>"},
            "StraddlerAIShoot": None, "EntityStradpole$1": {"<clinit>"},
            "EntityVoidWorm": {"getGround", "getHeighestAirAbove", "getChild", "getBaseMaxHealth", "setBaseMaxHealth", "finalizeSpawn", "wormAttack", "launch"},
            "EntityVoidWormPart": {"getChild", "onAttackedFromServer", "setInitialPartPos", "isInvulnerableTo", "bakeAttributes"},
        },
        "bounded_candidate_triage": {
            "EntityBison": {"tick", "doHurtTarget", "launch", "knockbackTarget", "isValidCharging", "applyKnockbackFromBuffalo"},
            "EntityEndergrade": {"mobInteract", "getControllingPassenger", "getRiddenInput", "tickRidden", "getRiddenSpeed", "bite"},
            "EntityMurmurHead": {"tick", "hurt", "registerGoals"},
            "EntityPlatypus": {"mobInteract", "hurt", "tick", "onGetItem", "registerGoals"},
            "EntityUnderminer": {"getNearbyObscuredOres", "isValidMiningBlock", "getObscuringBlockOf", "aiStep"},
            "EntityWarpedToad": {"tick", "aiStep", "mobInteract", "getJumpPower"},
        },
        "remaining_native_root_settlement": {
            "EntityCachalotWhale$2": None,
            "EntityCachalotWhale": {"getVec", "setGrabbing"},
            "EntityCachalotEcho": {"onImpact", "checkLeftOwner"},
            "EntityCachalotPart": {"hurt", "onAttackedFromServer"},
            "EntityDropBear$1": None, "EntityDropBear$2": None,
            "EntityDropBear": {"addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityTiger$1": None, "EntityTiger$AngerGoal": None, "EntityTiger$AttackPlayerGoal": None,
            "EntityVoidWormPart": {"teleportTo"},
            "EntityVoidWorm": {"getBlockInViewAway", "getBlockInViewAwaySlam", "isTargetBlocked", "resetWormScales"},
            "EntityRhinoceros": {"registerGoals", "tick", "doHurtTarget", "resetPotion", "getPotionEffect", "addAdditionalSaveData", "readAdditionalSaveData", "bakeAttributes", "launch", "trusts"},
            "EntityCapuchinMonkey": {"registerGoals", "getDartTarget", "setAttackDecision", "addAdditionalSaveData", "readAdditionalSaveData", "bakeAttributes", "<clinit>"},
            "EntityTossedItem": None,
            "EntityStraddler": {"registerGoals", "performRangedAttack", "bakeAttributes", "<clinit>"},
            "EntityStradpole": {"getParent", "shoot", "damageShieldFor", "canHitEntity", "onImpact", "addAdditionalSaveData", "readAdditionalSaveData", "saveToBucketTag", "loadFromBucketTag", "getBucketItemStack", "isDespawnSoon", "setDespawnSoon"},
        },
        "newly_observed_roots": {
            "EntityDropBear": {"getLowestPos", "doHurtTarget", "registerGoals", "bakeAttributes", "checkFallDamage", "onLand", "launch", "defineSynchedData", "isUpsideDown", "setUpsideDown", "getPositionAbove", "<clinit>"},
            "EntityDropBear$AIDropMelee": {"canUse", "canContinueToUse", "start", "stop"},
            "EntityTiger": {"getVisibilityPercent", "bakeAttributes", "setHolding", "addAdditionalSaveData", "readAdditionalSaveData", "<clinit>"},
            "EntityCachalotWhale": {"recieveEcho", "getReturnEchoVector", "registerGoals", "launch", "attackEntityPartFrom", "bakeAttributes", "addAdditionalSaveData", "readAdditionalSaveData", "defineSynchedData", "setTarget"},
            "EntityCachalotEcho": {"<init>", "tick", "onEntityHit", "onHitBlock", "canHitEntity", "getOwner", "shoot", "setShooter", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityRhinoceros": {"attackWithPotion", "applyPotion", "mobInteract", "getContainedPotion"},
            "EntityCapuchinMonkey": {"doHurtTarget", "tick", "mobInteract"},
            "EntityStraddler": {"tick", "shouldShoot"},
            "EntityStradpole": {"tick", "onEntityHit", "mobInteract"},
        },
        "final_observed_entity_gaps": {
            "EntityCrimsonMosquito$FlyTowardsTarget": {"isBittenByMosquito"},
            "EntityCrimsonMosquito$FlyAwayFromTarget": {"getBlockInTargetsViewMosquito"},
            "EntityCrocodile": {"canRiderInteract", "shouldRiderSit", "canAddPassenger", "removePassenger", "mobInteract"},
            "AMCompat": {"startRiding", "hurt"},
            "MessageHurtMultipart": None,
            "MessageHurtMultipart$Handler": None,
            "EntityGiantSquidPart": {"onAttackedFromServer"},
            "EntityHemolymph": {"checkLeftOwner", "lambda$checkLeftOwner$0"},
            "EntityWarpedMosco": {"defineSynchedData", "bakeAttributes", "getBlockInViewAway"},
            "EntityVoidWorm": {"defineSynchedData", "bakeAttributes"},
            "EntityVoidWormPart": {"getHealthThreshold", "tick"},
            "EntityVoidWorm$AIAttack": None,
            "EntityVoidWorm$AIEnterPortal": None,
        },
        "remaining_entity_gates": {
            "AMEntityRegistry": {"buildPredicateFromTag", "buildPredicateFromTagTameable", "lambda$buildPredicateFromTag$117", "lambda$buildPredicateFromTagTameable$118"},
            "EntityAINearestTarget3D": None,
            "EntityAnaconda": {"awardKillScore", "doHurtTarget", "onKillEntity"},
            "EntityAnacondaPart": {"setSwell", "getSwell"},
            "EntityBunfungus": {"lambda$registerGoals$0", "isCarrot", "getTransformsIn", "getCarroted"},
            "EntityCrimsonMosquito": {"isBittenByMosquito", "getBlockInTargetsViewMosquito", "isNonMungusWarpedTrigger", "mobInteract"},
            "EntityMosquitoSpit": None,
            "EntityCrocodile$1": None, "EntityCrocodile$2": None, "EntityCrocodile$3": None,
            "EntityEnderiophage$FlyTowardsTarget": None,
            "EntityEnderiophage$1": None, "EntityEnderiophage$2": None,
            "EntityEnderiophage": {"lambda$static$0", "getBlockInViewAway", "isBittenByEnderiophage"},
            "EntityGiantSquid$AIMelee": None, "EntityGiantSquid$1": None, "EntityGiantSquid$2": None,
            "EntityGiantSquidPart": {"hurt"},
            "EntityKangaroo$1": None, "EntityKangaroo$3": None,
            "EntityLaviathan": {"getSeatRaytrace", "getRiderPosition", "shouldSwim"},
            "EntityLaviathanPart": {"hurt"},
            "EntityVoidWorm$AIEnterPortal": None, "EntityVoidWorm$AIAttack": None,
            "EntityVoidWormShot": None, "EntityVoidWormPart": {"tick", "hurt", "die", "getHealthThreshold"},
            "EntityWarpedMosco$AttackGoal": None,
            "EntityHemolymph": {"tick", "onImpact", "canHitEntity", "onHitBlock", "addAdditionalSaveData", "readAdditionalSaveData"},
        },
        "partial_entity_settlement": {
            "EntityAnacondaPart": {"hurtHeadId", "feedAnaconda", "onAttackedFromServer"},
            "AMCompat": {"selector", "hasTag"},
            "AMTagRegistry": {"<clinit>"},
            "EntityBunfungus": {"registerGoals", "bakeAttributes", "setTransformsIn", "isRabbitForm", "isCarroted", "setCarroted", "<clinit>"},
            "BunfungusAIMelee": {"canUse", "tick"},
            "EntityCrimsonMosquito": {"registerGoals", "setupShooting", "getBloodLevel", "setBloodLevel", "setSick", "setShrink", "addAdditionalSaveData", "readAdditionalSaveData", "<clinit>"},
            "EntityCrimsonMosquito$FlyAwayFromTarget": {"canUse", "canContinueToUse", "start", "stop", "tick"},
            "EntityCrimsonMosquito$FlyTowardsTarget": {"canUse", "canContinueToUse", "start", "stop", "tick"},
            "MessageMosquitoMountPlayer": None,
            "MessageMosquitoMountPlayer$Handler": None,
            "MessageMosquitoDismount": None,
            "MessageMosquitoDismount$Handler": None,
            "EntityCrocodile": {"registerGoals", "addAdditionalSaveData", "readAdditionalSaveData", "mobInteract", "isAlliedTo", "getControllingPassenger", "setStunTicks", "<clinit>"},
            "CrocodileAIMelee": {"canUse", "canContinueToUse", "amCheckAndPerformAttack"},
            "EntityElephant": {"registerGoals", "getControllingPassenger", "getRiddenInput", "getRiddenSpeed", "canTargetItem", "addAdditionalSaveData", "readAdditionalSaveData", "isChargePlayer", "<clinit>"},
            "EntityEnderiophage": {"registerGoals", "addAdditionalSaveData", "readAdditionalSaveData", "setMissingEye", "<clinit>"},
            "EntityFarseer": {"registerGoals", "addAdditionalSaveData", "readAdditionalSaveData", "bakeAttributes"},
            "EntityFarseer$AttackGoal": {"canUse", "tick", "stop", "willLaserHit"},
            "EntityGiantSquid": {"registerGoals", "addAdditionalSaveData", "readAdditionalSaveData", "attackEntityPartFrom", "getGrabbedEntity", "setCaptured", "setGrabbing"},
            "EntityCachalotWhale": {"registerGoals", "tick", "doHurtTarget"},
            "EntityKangaroo": {"registerGoals", "getItemBySlot", "containerChanged"},
            "EntityLaviathan": {"registerGoals", "canAddPassenger", "getControllingPassenger", "addPassenger", "removePassenger", "getRiddenInput", "getRiddenSpeed", "positionRider", "attackEntityPartFrom", "addAdditionalSaveData", "readAdditionalSaveData", "lambda$static$0", "<clinit>"},
            "EntityMudskipper$1": None,
            "EntityMobProjectile": {"<init>", "calcOffsetVec", "shoot", "setShooter", "getShooter"},
            "EntityVoidWorm": {"registerGoals", "addAdditionalSaveData", "readAdditionalSaveData", "resetPortalLogic", "teleportTo", "isAlliedTo"},
            "EntityVoidWormPart": {"hurt", "die", "getWorm", "getParent", "getHealthThreshold", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityVoidPortal": {"tick", "teleportEntityFromDimension", "link", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityWarpedMosco": {"registerGoals", "positionRider", "shouldRangeAttack", "canRiderInteract", "shouldRiderSit", "<clinit>"},
            "EntityHemolymph": {"<init>", "shoot", "onEntityHit", "getOwner", "setShooter"},
        },
        "open_contract_boundaries": {
            "EntityRaccoon": {"bondWithBlueJays", "mobInteract", "onGetItem", "onEatItem", "postWashItem"},
            "EntityCatfish$TargetFoodGoal": None,
            "EntityCatfish": {"isFood", "getMouthVec", "canSeeBlock", "dropEquipment"},
            "EntityFlutter$FlyAwayFromTarget": None,
            "EntityMobProjectile": {"tick", "onEntityHit", "onHitBlock", "onImpact", "canHitEntity", "isSameTeam", "getShooter", "setShooter", "addAdditionalSaveData", "readAdditionalSaveData", "checkLeftOwner"},
            "EntityKangaroo": {"collectEquipmentChanges", "openGUI", "getItemInHand", "getArmorInSlot", "getItemBySlot", "dropEquipment", "isFood"},
            "EntityKangaroo$1": None,
            "EntityKangaroo$3": None,
            "AMCompat": {"attackDamageOf", "armorOf", "lambda$attackDamageOf$0", "lambda$armorOf$1", "removeItemModifiers", "addItemModifiers", "lambda$removeItemModifiers$2", "lambda$addItemModifiers$3", "doHurtTarget", "hurtAndBreak"},
            "AMPlatform": {"attackReachSqr"},
            "EntityMimicOctopus$EntitySorter": None,
            "EntityTusklin": {"tick", "tickRidden", "doHurtTarget", "knockbackTarget", "positionRider", "getControllingPassenger", "getRiddenInput", "getRiddenSpeed", "mobInteract", "addAdditionalSaveData", "readAdditionalSaveData", "getLaunchStrength", "getMaxRidingTime", "dropEquipment", "registerGoals"},
            "BlockEndPirateAnchor": {"placeAnchor", "removeAnchor", "setPlacedBy", "neighborChanged", "canSurviveAnchor", "getDrops", "entityInside", "climbChain"},
        },
        # Candidate bodies only, not proof of closed scope.
        "additional_gameplay_candidates": {
            "EntityAnaconda": {"registerGoals", "doHurtTarget", "canAttack", "feed", "mobInteract", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityAnaconda$AIMelee": None,
            "EntityAnaconda$1": None,
            "EntityAnacondaPart": {"hurt", "tick", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityCosmicCod$AISwimIdle": None,
            "CosmicCodAIFollowLeader": None,
            "EntityBunfungus": {"tick", "launch", "mobInteract", "transformsIn", "defendsMungusAgainst"},
            "EntityCosmicCod": {"addAdditionalSaveData", "readAdditionalSaveData", "saveToBucketTag", "loadFromBucketTag", "registerGoals", "createAndSetLeader", "resetBaitballCooldown"},
            "EntityCrimsonMosquito": {"rideTick", "tick", "spit", "mobInteract", "isNonMungusWarpedTrigger"},
            "EntityCrocodile": {"tick", "doHurtTarget", "positionRider", "damageShieldFor", "hurt"},
            "EntityElephant": {"tick", "aiStep", "launch", "triggerCharge", "tickRidden", "mobInteract"},
            "EntityEnderiophage": {"rideTick", "onSpawnFromEffect", "tick", "hurt"},
            "EntityFarseer": {"tick", "calculateLaserHit", "canUseLaser", "isTargetBlocked"},
            "EntityGiantSquid": {"tick", "tickCaptured", "getGrabbedEntity", "mobInteract", "hurt", "spawnInk"},
            "EntityLaviathan": {"tick", "tickRidden", "mobInteract", "breakBlock", "getClosestOpenSeat", "getRiderPosition"},
            "EntityMudskipper": {"tick", "registerGoals", "mobInteract", "addAdditionalSaveData", "readAdditionalSaveData"},
            "MudskipperAIAttack": None,
            "EntityMudBall": None,
            "EntityMosquitoSpit": None,
            "EntityVoidWorm": {"tick", "createPortal", "createStuckPortal", "createPortalRandomDestination", "wormAttack", "spit", "launch", "breakBlock"},
            "EntityWarpedMosco": {"tick", "launch", "spit", "knockbackRidiculous", "getRandomAttack"},
        },
        "census_candidate_contracts": {
            "EntityCatfish": {"registerGoals", "swallowEntity", "canSpit", "spit", "tick", "aiStep", "hurt", "mobInteract",
                              "pickUpItem", "isFull", "initCatfishInventory", "saveToBucketTag", "loadFromBucketTag",
                              "addAdditionalSaveData", "readAdditionalSaveData", "setSwallowedEntityType", "setSwallowedData",
                              "setHasSwallowedEntity", "getCatfishSize", "getDimsForCatfish", "finalizeSpawn"},
            "ItemModFishBucket": {"spawnFish"},
            "EntityFlutter": {"registerGoals", "spit", "setupShooting", "tick", "mobInteract", "getFishBucket",
                              "hasEatenFlower", "canEatFlower", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityPollenBall": {"doBehavior", "getDamage"},
            "EntityKangaroo": {"registerGoals", "mobInteract", "resetKangarooSlots", "getDamageForItem", "getProtectionForItem",
                               "getItemBySlot", "getArmorInSlot", "getItemInHand", "doHurtTarget", "hurt", "damageItem",
                               "tick", "containerChanged", "addAdditionalSaveData", "readAdditionalSaveData"},
            "KangarooAIMelee": {"canUse", "tick", "amCheckAndPerformAttack"},
            "RainbowUtil": {"setRainbowType", "getRainbowType", "getRainbowTypeFromStack"},
            "EntityEmuEgg": {"onHit"},
            "EntityCockroachEgg": {"onHit"},
            "BlockEndPirateAnchor": {"entityInside", "climbChain", "isLadder", "isScaffolding"},
        },
        "remaining_material_gaps": {
            "EntityMungus": {"explode", "shouldFollowMushroom", "isMushroomTarget", "hasLineOfSightMushroom"},
            "EntityMimicOctopus": {"getPositionDown", "registerGoals"},
            "EntityMimicOctopus$AIMimicNearbyMobs$1": None,
            "MantisShrimpAIBreakBlocks$BlockSorter": None,
            "EntitySorter": None,
            "AMCompat": {"knockback"},
            "AMBlockPos": {"fromCoords"},
        },
        "final_native_gaps": {
            "AlexsMobs": {"<init>", "<clinit>", "isAprilFools"},
            "EntityBlueJay": {"<clinit>", "lambda$static$0", "getLastFeeder", "getRaccoon", "setRaccoon", "setRaccoonUUID", "isAlliedTo"},
            "EntityBlueJay$AIFollowFeederOrRaccoon": None,
            "EntityCosmaw": {"getCosmawGround", "tick", "positionRider", "mobInteract", "canTargetItem", "onGetItem"},
            "TileEntityLeafcutterAnthill": None,
            "TileEntityLeafcutterAnthill$Ant": None,
            "MessageStartDancing": None,
            "MessageStartDancing$Handler": None,
            "AMCompat$Rule": None,
            "AMCompat$1": None,
            "EntityMungus": {"getBiomeKeyFromShroom", "getMushroomBlockstate", "lambda$explode$0", "initBiomeData", "isReverting", "mobInteract", "aiStep", "onSheared"},
            "EntityMungus$AITargetMushrooms": None,
            "MessageMungusBiomeChange$Handler": None,
        },
        "residual_contracts": {
            "AMBlockRegistry": {"lambda$static$9"},
            "AMTileEntityRegistry": None,
            "AMCompat": {"hasTag", "getTag", "equipmentSlotFor", "getBoolean", "gameRule", "selector"},
            "AlexsMobs": {"<clinit>", "isAprilFools"},
            "EntitySeaBear": None,
            "EntitySkunk": None,
            "EntityMimicOctopus": {"tick", "mobInteract", "mimicEnvironment", "setMimicState", "getMimicState", "setMimickedBlock", "getMimickedBlock"},
            "EntityMimicOctopus$AIMimicNearbyMobs": None,
            "EntityMimicOctopus$AIAttack": None,
            "EntityFly": {"isInNether", "tick", "<init>"},
            "EntityCrimsonMosquito": {"onSpawnFromFly"},
            "EntityRainFrog": None,
        },
        "falconry_dispatch": {
            "MessageUpdateEagleControls": None, "MessageUpdateEagleControls$Handler": None,
            "MessageMosquitoMountPlayer": None, "MessageMosquitoMountPlayer$Handler": None,
            "AMCompat": {"startRiding", "isAquatic", "isUndead", "getOrCreateTag", "setTag", "contains", "getBoolean"},
            "AMConfig": {"bake", "refresh", "<clinit>"}, "CommonConfig": {"<init>", "<clinit>"},
        },
        "environment_lifecycle": {
            "BlockCrystalizedMucus": None, "AMPlatform": {"pickupBlock"},
            "EntitySkunk": {"tick", "registerGoals", "mobInteract", "bakeAttributes", "spawnLingeringCloud", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntitySkunk$SprayGoal": None,
            "EntityBananaSlug": {"tick", "mobInteract", "bakeAttributes", "registerGoals"},
        },
        "equipment_and_conditional_roots": {
            "RecipeBisonUpgrade": None, "AMRecipeRegistry": {"<clinit>"},
            "ItemModArmor": {"<init>", "isValidRepairItem", "onArmorTick", "inventoryTick"},
            "LivingEntityMixin": None, "ICitadelDataEntity": None,
            "AlexsMobs": {"isAprilFools"},
            "EntitySeaBear": {"bakeAttributes", "registerGoals", "isMobSafe", "tick", "doHurtTarget", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntitySeaBear$AttackAI": None, "EntitySeaBear$AvoidCircleAI": None,
        },
        "candidate_gameplay_followup": {
            "EntityBlueJay": {"highlightMonsters", "onGetItem", "registerGoals", "getRaccoon", "setRaccoonUUID", "setSingTime", "getSingTime"},
            "EntityCosmaw$AIPickupOwner": None,
            "EntityCosmaw": {"onBelowWorld", "canTargetItem", "onGetItem", "mobInteract", "causeFallDamage", "checkFallDamage"},
            "EntityMantisShrimp": {"punch", "aiStep", "mobInteract", "hurt", "bakeAttributes"},
            "MantisShrimpAIFryRice": None, "MantisShrimpAIBreakBlocks": None,
            "EntityMungus": {"explode", "initBiomeData", "getChunkBiomes", "setChunkBiomes", "onGetItem", "mobInteract", "aiStep", "hurt", "disableExplosion"},
            "MessageMungusBiomeChange": None,
            "EntitySpectre": {"handleLeashAtDistance", "registerGoals", "checkFallDamage", "causeFallDamage"},
            "EntitySugarGlider": {"clearGrantedSlowFalling", "stopRiding", "mobInteract", "rideTick", "onGetItem"},
            "EntityTerrapin": {"spinFor", "handleSpin", "copySpinDelta", "collideDirectionAndSound", "mobInteract", "push", "saveToBucketTag", "loadFromBucketTag"},
        },
        "candidate_gameplay_roots": {
            "EntityBlueJay": {"mobInteract", "tick", "setFeedTime", "getFeedTime", "getLastFeeder", "setLastFeeder", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityCosmaw": {"tick", "mobInteract", "positionRider", "registerGoals", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityRainFrog": {"changeWeather", "tick", "mobInteract", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityFly": {"tick", "mobInteract", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityMungus": {"mobInteract", "transformBiome", "tickDeath", "tick", "baseTick", "isWarpedMoscoReady", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntitySugarGlider": {"rideTick", "mobInteract", "tick", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntitySpectre": {"amTickLeash", "tick", "registerGoals"},
            "EntityTerrapin": {"tick", "mobInteract", "addAdditionalSaveData", "readAdditionalSaveData"},
            "EntityMantisShrimp": {"mobInteract", "tick", "doHurtTarget", "registerGoals", "addAdditionalSaveData", "readAdditionalSaveData"},
            "BlockVoidWormBeak": None, "TileEntityVoidWormBeak": None,
        },
    }
    evidence = {group: gap_snapshot(old, "2.1.13", javap, methods, set(), set())
                for group, methods in groups.items()
                if group in {"six_native_root_boundaries"}}
    # Remaining Bison cooldown/partner lifecycle. Reuse previous immutable exact runs for other roots.
    evidence["bison_final_residual"] = gap_snapshot(old, "2.1.13", javap, {
        "EntityBison": None,
        "EntityBison$AIChargeFurthest": None,
    }, set(), {"chargeCooldown", "chargePartner"})
    # The registry census identifies candidates only. Collect bounded native roots
    # rather than re-inspecting certified roots or treating every mob as a spell.
    evidence["remaining_fauna_triage"] = gap_snapshot(old, "2.1.13", javap, {
        "EntityAlligatorSnappingTurtle": {"doHurtTarget", "tick", "onClimbable", "setBesideClimbableBlock"},
        "EntityAnteater": {"mobInteract", "tick", "shouldTargetAnts", "registerGoals"},
        "AnteaterAIRaidNest": {"canUse", "tick", "eatHive", "dropDigItems", "getItemStacks", "isValidTarget", "isValidAnthill"},
        "EntityBlobfish": {"mobInteract", "tick", "travel"},
        "EntityBoneSerpent": {"tick", "travel", "registerGoals"},
        "BoneSerpentAIMeleeJump": {"canUse", "tick", "start", "stop"},
        "EntityCaiman": {"tick", "mobInteract", "registerGoals"},
        "CaimanAIMelee": {"canUse", "tick", "getGrabDuration", "stop"},
        "EntityCentipedeHead": {"doHurtTarget", "tick", "createBody", "registerGoals"},
        "EntityCockroach": {"mobInteract", "hurt", "tick", "registerGoals"},
        "EntityCombJelly": {"mobInteract", "tick", "travel"},
        "EntityCrow": {"mobInteract", "tick", "rideTick", "registerGoals"},
        "CrowAICircleCrops": {"canUse", "tick", "destroyCrop", "isValidTarget"},
        "EntityDevilsHolePupfish": {"tick", "mobInteract", "spawnBabiesWith"},
        "EntityEmu": {"hurt", "tick", "doHurtTarget", "canAttack"},
        "EntityFlyingFish": {"tick", "hurt", "travel", "mobInteract"},
        "EntityFrilledShark": {"tick", "doHurtTarget", "hurt", "registerGoals"},
        "EntityFroststalker": {"frostJump", "jumpFromGround", "tick", "doHurtTarget", "hurt"},
        "EntityIceShard": {"tick", "shoot", "shootFromRotation"},
        "EntityGazelle": {"hurt", "tick"},
        "EntityGeladaMonkey": {"resetAttackAI", "attackAnimation", "doHurtTarget", "hurt", "tick", "mobInteract"},
        "EntityGorilla": {"mobInteract", "tick", "doHurtTarget", "positionRider", "registerGoals"},
        "GorillaAIForageLeaves": {"canUse", "breakLeaves", "tick", "isValidTarget"},
        "EntityGrizzlyBear": {"mobInteract", "tick", "tickRidden", "hurt", "positionRider", "registerGoals"},
        "GrizzlyBearAIBeehive": {"canUse", "eatHive", "tick", "isValidTarget"},
        "EntityHammerheadShark": {"registerGoals", "isTargetBlocked"},
        "EntityHummingbird": {"registerGoals", "getNearbyFeeders", "tick"},
        "HummingbirdAIPollinate": {"canUse", "pollinate", "isGrowable", "isValidTarget", "tick"},
        "EntityJerboa": {"mobInteract", "tick", "hurt", "jumpFromGround"},
        "EntityKomodoDragon": {"mobInteract", "doHurtTarget", "tickRidden", "tick", "hurt", "registerGoals"},
        "KomodoDragonAIBreed": {"breed", "spawnParthogenicBaby", "canUse", "tick"},
        "EntityLeafcutterAnt": {"mobInteract", "doHurtTarget", "tick", "registerGoals"},
        "LeafcutterAntAIForageLeaves": {"canUse", "breakLeaves", "tick", "isValidTarget"},
        "EntityLobster": {"doHurtTarget", "tick", "mobInteract"},
        "EntityManedWolf": {"mobInteract", "tick", "eatItemEffect"},
        "EntityMoose": {"doHurtTarget", "tick", "hurt", "applyKnockbackFromMoose", "mobInteract"},
        "MooseAIJostle": {"canUse", "start", "tick", "stop"},
        "EntityOrca": {"onJumpHit", "shouldUseJumpAttack", "tick", "doHurtTarget"},
        "OrcaAIMeleeJump": {"canUse", "tick", "start", "stop"},
        "EntityRaccoon": {"mobInteract", "postWashItem", "onEatItem", "tick", "registerGoals"},
        "RaccoonAIWash": {"canUse", "start", "tick", "stop"},
        "EntityRattlesnake": {"doHurtTarget", "tick"},
        "EntityRoadrunner": {"doHurtTarget", "tick"},
        "EntitySeagull": {"mobInteract", "tick", "eatItemEffect", "registerGoals"},
        "SeagullAIRevealTreasure": {"canUse", "start", "tick", "stop"},
        "SeagullAIStealFromPlayers": {"canUse", "getFoodItemFrom", "isBlacklisted", "tick"},
        "EntitySeal": {"tick", "registerGoals"},
        "SealAIDiveForItems": {"canUse", "canContinueToUse", "tick", "getItemStacks", "stop"},
        "EntityShoebill": {"mobInteract", "doHurtTarget", "tick", "registerGoals"},
        "ShoebillAIFish": {"canUse", "tick", "spawnFishingLoot", "stop"},
        "EntitySkelewag": {"tick", "registerGoals", "positionRider"},
        "EntitySnowLeopard": {"tick", "hurt", "registerGoals"},
        "SnowLeopardAIMelee": {"canUse", "tick", "start", "stop"},
        "EntitySoulVulture": {"tick", "registerGoals"},
        "EntityTarantulaHawk": {"mobInteract", "tick", "hurt", "registerGoals"},
        "EntityTasmanianDevil": {"mobInteract", "doHurtTarget", "tick", "dropBonemeal"},
        "EntityToucan": {"mobInteract", "eatItemEffect", "peckBlockEffect", "tick"},
        "EntityTriops": {"mobInteract", "tick"},
    }, set(), set())
    evidence["remaining_cross_domain_triage"] = gap_snapshot(old, "2.1.13", javap, {
        "EntityBaldEagle": {"mobInteract", "tick", "registerGoals"},
        "EntityPotoo": {"mobInteract", "tick", "registerGoals"},
        "EntityBananaSlug": {"mobInteract", "tick", "registerGoals"},
        "EntitySunbird": {"tick", "registerGoals"},
        "EntitySkunk": {"tick", "mobInteract", "registerGoals"},
        "EntityFart": {"tick", "shoot"},
        "EntityTendonSegment": {"createChain", "tick"},
        "ItemBearDust": {"use"},
        "ItemMaraca": {"use"},
        "ItemCosmicCodBucket": {"use"},
        "ItemFishOil": {"finishUsingItem"},
        "ItemRainbowJelly": {"interactLivingEntity", "finishUsingItem"},
        "ItemPigshoes": {"isEnchantable", "getEnchantmentValue"},
        "ItemShatteredDimensionalCarver": {"onPortalOpen"},
        "ItemStinkBottle": {"place"},
        "BlockCrystalizedMucus": {"randomTick", "tick", "decaying", "updateDistance"},
        "BlockEnderResidue": {"randomTick", "tick", "incrementAge"},
        "BlockHummingbirdFeeder": {"useItem", "amUse"},
        "BlockLeafcutterAnthill": {"amUse", "amStompAnthill", "angerNearbyAnts"},
        "BlockLeafcutterAntChamber": {"amUse", "randomTick", "angerNearbyAnts"},
        "BlockTriopsEggs": {"tick"},
        "BlockReptileEgg": {"randomTick", "canGrow", "tryTrample"},
        "BlockTerrapinEgg": {"randomTick", "canGrow", "tryTrample"},
        "ItemModArmor": {"getDefaultAttributeModifiers", "buildAMModifiers"},
    }, set(), set())
    # Complete only the material residual roots, reusing immutable evidence for certified cards.
    # Prior full root bodies remain in immutable artifact 16364700707 (run 48467767046).
    # Collect only unresolved owned goals/state writers and the four newly discovered roots.
    # Prior owned goals are retained in immutable artifact 16428028166.
    # This tranche requests only unresolved causal boundaries; do not promote
    # certificates from signature discovery alone.
    evidence["remaining_unresolved_fauna_contracts"] = gap_snapshot(old, "2.1.13", javap, {
        "AnimalAIHerdPanic": None, "AnimalAIHerdPanic$1": None,
        "EntityAINearestTarget3D": None, "AnimalAIHurtByTargetNotBaby": {"canUse"},
        "AMPlatform": {"attackReachSqr"},
        "EntityAnteater": {"tick", "doHurtTarget"},
        "TileEntityLeafcutterAnthill": None,
        "BlockLeafcutterAnthill": {"isUnfilledChamber", "amUse", "amStompAnthill", "angerNearbyAnts"},
        "BlockLeafcutterAntChamber": {"isUnfilledChamber", "amUse", "randomTick", "angerNearbyAnts"},
        "EntityCrow$AIDepositChests$1": None, "EntityCrow$AIDepositChests$Sorter": None,
        "CreatureAITargetItems": None, "AMItemHandlers": {"find"},
        "MessageCrowMountPlayer": None, "MessageCrowDismount": None,
        "EntityLeafcutterAnt": None, "LeafcutterAntAIForageLeaves": None,
        "LeafcutterAntAIFollowCaravan": None,
        "EntityLobster": None, "EntityManedWolf": None,
        "EntityMoose": None, "MooseAIJostle": None,
        "BlockHummingbirdFeeder": None,
        "AMFrostWalker": None,
    }, set(), set())
    # Only still-partial native roots: settle item filters, colony return,
    # owned target goals and packet recipients, reusing prior immutable evidence.
    evidence["final_partial_fauna_boundaries"] = gap_snapshot(old, "2.1.13", javap, {
        "CreatureAITargetItems$1": None, "CreatureAITargetItems$Sorter": None,
        "ITargetsDroppedItems": None,
        "EntityAnteater": {"canTargetItem", "onGetItem", "getMaxDistToItem", "registerGoals"},
        "EntityCrow$AITargetItems": None,
        "MessageCrowMountPlayer$Handler": None, "MessageCrowDismount$Handler": None,
        "EntityGorilla": {"registerGoals", "positionRider", "getMaxDistToItem", "canTargetItem", "onGetItem"},
        "GorillaAIFollowCaravan": None, "AnimalAIRideParent": None,
        "EntityGrizzlyBear": {"registerGoals", "readAdditionalSaveData", "getMaxDistToItem", "positionRider", "tickRidden", "canTargetItem", "onGetItem"},
        "GrizzlyBearAIFleeBees": None, "GrizzlyBearAIAprilFools": None,
        "EntityGrizzlyBear$HurtByTargetGoal": None, "EntityGrizzlyBear$AttackPlayerGoal": None,
        "EntityGrizzlyBear$MeleeAttackGoal": None, "EntityGrizzlyBear$PanicGoal": None,
        "EntityKomodoDragon": {"getMaxDistToItem", "canTargetItem", "onGetItem", "registerGoals"},
        "EntityLeafcutterAnt$ReturnToHiveGoal": None,
        "EntityLeafcutterAnt$AngerGoal": None,
        "TileEntityLeafcutterAnthill$Ant": None,
        "EntityManedWolf": {"getMaxDistToItem", "registerGoals", "canTargetItem", "onGetItem"},
    }, set(), set())
    # Narrow remaining entity consumers: prior roots are retained in immutable artifacts.
    evidence["recent_fauna_consumers"] = gap_snapshot(old, "2.1.13", javap, {
        "EntityOrca": {"registerGoals", "bakeAttributes", "onJumpHit", "breakBlock", "customServerAiStep"},
        "OrcaAIJump": None, "OrcaAIMeleeJump": None,
        "EntityRaccoon": {"registerGoals", "onGetItem", "shouldLootItem", "isLootable", "canTargetItem", "onEatItem", "postWashItem", "bondWithBlueJays", "bakeAttributes"},
        "RaccoonAIWash": None,
        "EntityRattlesnake": {"registerGoals", "canBeAffected", "bakeAttributes", "doHurtTarget"},
        "EntityRoadrunner": {"registerGoals", "aiStep", "doHurtTarget", "isInvulnerableTo", "bakeAttributes"},
        "EntitySeagull": {"registerGoals", "canTargetItem", "onGetItem", "eatItem", "setDataFromTreasureMap", "mobInteract", "bakeAttributes"},
        "SeagullAIRevealTreasure": None, "SeagullAIStealFromPlayers": None,
        "EntityTasmanianDevil": {"registerGoals", "onGetItem", "dropBonemeal", "killed", "canTargetItem", "bakeAttributes"},
        "EntitySeal": {"registerGoals", "onGetItem", "canTargetItem", "isSeekingTreasure", "bakeAttributes"},
        "SealAIDiveForItems": None,
        "EntityShoebill": {"registerGoals", "resetFishingCooldown", "onGetItem", "canTargetItem", "bakeAttributes"},
        "ShoebillAIFish": None,
        "EntitySkelewag": {"registerGoals", "positionRider", "finalizeSpawn", "bakeAttributes"},
        "EntitySkelewag$AttackGoal": None,
        "EntitySnowLeopard": {"registerGoals", "onGetItem", "canTargetItem", "bakeAttributes", "hurt"},
        "SnowLeopardAIMelee": None,
        "EntityToucan": {"registerGoals", "getSaplingFor", "initFeedingData", "onGetItem", "canTargetItem", "setSaplingTime", "hasLineOfSightSapling"},
        "EntitySoulVulture$AITackleMelee": None,
        "EntityHammerheadShark$CirclePreyGoal": None,
        "EntityTarantulaHawk$AIBury": None,
        "EntityTriops": {"registerGoals", "onGetItem", "canTargetItem", "isSearchingForMate", "bakeAttributes"},
        "GrizzlyBearAIFleeBees$1": None,
    }, set(), set())
    # The landing/split consumer census is retained in run 48449898688.
    # Capture Stradpole switch targets in the same read-only pass; the
    # standard instruction rows do not retain the key table.
    # The shared instruction parser retains switch opcodes but not their case rows.
    # Preserve the exact lookup table for the observed Mosco attack dispatch only.
    owner = PREFIX + "entity/EntityWarpedMosco$AttackGoal"
    with ZipFile(old) as archive:
        raw = archive.read(owner + ".class")
    reader = ClassReader(raw)
    result = subprocess.run([str(javap), "-classpath", str(old), "-p", "-c", "-s", owner.replace("/", ".")],
                            capture_output=True, text=True, timeout=90)
    require(result.returncode == 0, "Mosco switch javap failed")
    switches = re.findall(r"(?m)^\s*(\d+):\s+(?:lookup|table)switch\s*\{[^\n]*\n([\s\S]*?)^\s*\}", result.stdout)
    require(len(switches) == 1, "Mosco switch roster drift")
    offset, table = switches[0]
    entries = re.findall(r"(?m)^\s*(-?\d+|default):\s*(\d+)\s*$", table)
    require(len(entries) == 5 and len(dict(entries)) == 5 and "default" in dict(entries), "Mosco switch case drift")
    attack = disassemble(old, javap, reader.name)[("tick", "()V")]
    require(int(offset) in attack and attack[int(offset)][0] in ("lookupswitch", "tableswitch"), "Mosco switch not in tick")
    evidence["warped_mosco_attack_switch"] = {"owner": owner, "class_sha256": digest(raw),
        "method": summarize(reader, ("tick", "()V"), attack)["declaration"],
        "offset": int(offset), "cases": {k: int(v) for k,v in entries}}
    pole_owner = PREFIX + "entity/EntityStradpole"
    with ZipFile(old) as archive:
        pole_raw = archive.read(pole_owner + ".class")
    pole_reader = ClassReader(pole_raw)
    pole_result = subprocess.run([str(javap), "-classpath", str(old), "-p", "-c", "-s", pole_owner.replace("/", ".")],
                                 capture_output=True, text=True, timeout=90)
    require(pole_result.returncode == 0, "Stradpole javap failed")
    pole_switches = re.findall(r"(?m)^\s*(\d+):\s+(?:lookup|table)switch\s*\{[^\n]*\n([\s\S]*?)^\s*\}", pole_result.stdout)
    pole_impact_key = ("onImpact", "(Lnet/minecraft/world/phys/HitResult;)V")
    pole_impact = disassemble(old, javap, pole_reader.name)[pole_impact_key]
    pole_tables = [(offset, table) for offset, table in pole_switches if int(offset) == 109]
    require(len(pole_tables) == 1 and pole_impact[109][0] == "tableswitch", "Stradpole impact switch drift")
    pole_entries = re.findall(r"(?m)^\s*(-?\d+|default):\s*(\d+)\s*$", pole_tables[0][1])
    require(len(pole_entries) == 5 and len(dict(pole_entries)) == 5 and "default" in dict(pole_entries), "Stradpole case drift")
    evidence["stradpole_impact_switch"] = {"owner": pole_owner, "class_sha256": digest(pole_raw),
        "method": summarize(pole_reader, pole_impact_key, pole_impact)["declaration"],
        "offset": 109, "cases": {k: int(v) for k,v in pole_entries}}
    # The Froststalker attack dispatch table is not retained in ordinary rows.
    frost_owner = PREFIX + "entity/EntityFroststalker"
    with ZipFile(old) as archive:
        frost_raw = archive.read(frost_owner + ".class")
    frost_reader = ClassReader(frost_raw)
    frost_result = subprocess.run([str(javap), "-classpath", str(old), "-p", "-c", "-s", frost_owner.replace("/", ".")],
                                  capture_output=True, text=True, timeout=90)
    require(frost_result.returncode == 0, "Froststalker switch javap failed")
    frost_switches = re.findall(r"(?m)^\s*(\d+):\s+(?:lookup|table)switch\s*\{[^\n]*\n([\s\S]*?)^\s*\}", frost_result.stdout)
    frost_key = ("doHurtTarget", "(Lnet/minecraft/world/entity/Entity;)Z")
    frost_attack = disassemble(old, javap, frost_reader.name)[frost_key]
    frost_tables = [(offset, table) for offset, table in frost_switches if int(offset) == 22]
    require(len(frost_tables) == 1 and frost_attack[22][0] == "tableswitch", "Froststalker attack switch drift")
    frost_entries = re.findall(r"(?m)^\s*(-?\d+|default):\s*(\d+)\s*$", frost_tables[0][1])
    require(len(frost_entries) == 5 and set(dict(frost_entries)) == {"0", "1", "2", "3", "default"}, "Froststalker attack cases drift")
    evidence["froststalker_attack_switch"] = {"owner": frost_owner, "class_sha256": digest(frost_raw),
        "method": summarize(frost_reader, frost_key, frost_attack)["declaration"],
        "offset": 22, "cases": {k: int(v) for k,v in frost_entries}}
    evidence["entity_contract_producers"] = gap_snapshot(old, "2.1.13", javap, {}, {"setSwell", "setTransformsIn", "setGrabbing", "isBittenByMosquito"}, {"ANACONDA_TARGETS"})
    evidence["open_contract_consumers"] = gap_snapshot(old, "2.1.13", javap, {}, {"bondWithBlueJays", "getLaunchStrength", "getMaxRidingTime"}, {"PIGSHOES"})
    evidence["census_candidate_consumers"] = gap_snapshot(old, "2.1.13", javap, {}, {"swallowEntity", "setRainbowType", "getRainbowType", "setupShooting"}, {"PIGSHOES"})
    evidence["candidate_gameplay_producers"] = gap_snapshot(old, "2.1.13", javap, {}, {"amTickLeash", "spinFor", "setRaccoonUUID", "setRaccoon", "highlightMonsters"}, {"lastLauncher"})
    evidence["residual_producers"] = gap_snapshot(old, "2.1.13", javap, {}, {"setDanceTime", "onSpawnFromFly"}, {"harassedTime", "BISON_UPGRADE", "VOID_WORM_BEAK"})
    evidence["eagle_control_consumers"] = gap_snapshot(old, "2.1.13", javap, {}, {"directFromPlayer", "shouldHoodedReturn"}, set())
    evidence["spiked_shell_consumers"] = gap_snapshot(old, "2.1.13", javap, {}, set(), {"SPIKED_TURTLE_SHELL"})
    evidence["environment_consumers"] = gap_snapshot(old, "2.1.13", javap, {}, set(), {"SKUNK_SPRAY", "CRYSTALIZED_BANANA_SLUG_MUCUS"})
    evidence["mungal_spores_consumers"] = gap_snapshot(old, "2.1.13", javap, {}, set(), {"MUNGAL_SPORES"})
    resource_names = ("banana_peel", "capsid", "gustmaker", "sculk_boomer", "echolocator",
                      "endolocator", "falconry_glove", "ghostly_pickaxe", "skelewag_sword", "skelewag",
                      "straddleboard", "centipede_leggings", "flying_fish_boots",
                      "froststalker_helmet", "roadrunner_boots", "rocky_chestplate",
                      "moose_headgear", "unsettling_kimono", "kimono", "tarantula_hawk_elytra",
                      "mimicream", "ignores_kimono", "enderiophage_rocket", "pupfish_locator",
                      "skreechers_can_spawn_wardens", "mimic_octopus", "shark_tooth_arrow", "banana_slug_slime", "skunk_spray", "stink_bottle", "bison_upgrade", "spiked_turtle_shell", "sombrero", "sea_bear", "crystalized_banana_slug_mucus", "falconry_hood", "mungus", "mungal_spores", "void_worm_beak", "blue_jay", "cosmaw", "leafcutter_pupa", "am_spawns", "shrimp_rice", "mantis_shrimp", "sand_circle", "soul_heart", "catfish", "flutter", "kangaroo", "tusklin", "bison", "endergrade", "murmur", "platypus", "underminer", "warped_toad", "cachalot_whale", "tiger", "dropbear", "rhinoceros", "capuchin_monkey", "straddler", "stradpole", "anaconda", "bunfungus", "cosmic_cod", "crimson_mosquito", "crocodile", "elephant", "enderiophage", "farseer", "giant_squid", "laviathan", "mudskipper", "void_worm", "warped_mosco", "rainbow_jelly", "pigshoes", "emu_egg", "cockroach_ootheca", "end_pirate_anchor", "alligator_snapping_turtle", "anteater", "bone_serpent", "caiman", "centipede", "crow", "emu", "flying_fish", "frilled_shark", "froststalker", "gazelle", "gelada_monkey")
    resource_names += ("hummingbird", "leafcutter_ant", "leafcutter_anthill", "lobster", "maned_wolf", "moose")
    resource_names += ("gorilla", "grizzly", "komodo_dragon", "orca", "raccoon", "rattlesnake", "roadrunner", "seagull", "tasmanian_devil", "seal", "shoebill", "snow_leopard", "toucan", "triops", "hammerhead", "soul_vulture", "tarantula_hawk")
    with ZipFile(old) as archive:
        resources = {}
        for path in sorted(archive.namelist()):
            if (path.startswith("data/alexsmobs/") and path.endswith(".json")
                    and any(name in path for name in resource_names)):
                raw = archive.read(path)
                resources[path] = {"sha256": digest(raw), "data": json.loads(raw)}
    write_residual({"scope": "INTEROPERABILITY_REMAINING_NATIVE_BOUNDARIES",
                    "groups": evidence, "resources": resources, "universe_closed": False,
                    "registry_census": catalog_registry_census(old, javap),
                    "new_certificates": 0, "mutation": "NO_MUTATION", "physical_qa": "NOT_TESTED"}, output)


def host_final_pass(server, srg, universal, javap, output, followup=False):
    pins = [(server, 5675624, "1808fab692dc44b2d474295d1cdd9f1fe8a7dceab4f594210873646fafdf1359"),
            (srg, 14246609, "26ca9c40d7e1681190b428583c38816852218e78df3f8bdb60a59a78503aec71"),
            (universal, 3551255, "1f9cc68fe9ec0416475d34ce76e95a696b9721d5d338168563dab0632c3d2956")]
    identity = {}
    for path, size, sha in pins:
        raw = path.read_bytes()
        require(len(raw) == size and digest(raw) == sha, "host artifact drift " + path.name)
        identity[path.name] = {"size_bytes": size, "sha256": sha}
    p = "net/minecraft/world/"
    selectors = {
        "net/neoforged/neoforge/common/PercentageAttribute": None,
        p+"entity/projectile/FireworkRocketEntity": {"getExplosions", "isShotAtAngle", "getItem"},
        p+"entity/projectile/Projectile": {"hitTargetOrDeflectSelf", "onHit", "canHitEntity", "deflect"},
        p+"item/component/Fireworks": {"<init>", "explosions", "flightDuration"},
    }
    if followup:
        selectors = {
            p+"entity/projectile/AbstractArrow": {"onHitEntity", "getBaseDamage", "setBaseDamageFromMob"},
            p+"entity/projectile/ThrownTrident": {"onHitEntity", "<init>"},
            p+"entity/projectile/ProjectileUtil": {"getMobArrow"},
            p+"entity/monster/Monster": {"getProjectile", "performRangedAttack"},
            p+"entity/animal/Animal": {"usePlayerItem"},
            p+"entity/Mob": {"doHurtTarget", "getProjectile", "canBeLeashed", "checkAndHandleImportantInteractions", "interact", "dropLeash", "tick", "serverAiStep", "readAdditionalSaveData", "addAdditionalSaveData"},
            p+"item/LeadItem": {"interactLivingEntity"},
            p+"SimpleContainer": {"addItem", "canAddItem", "addItemToExistingStacks", "moveItemToEmptySlots", "moveItemsBetweenStacks"},
            p+"entity/Leashable": None,
            p+"entity/LivingEntity": {"checkFallDamage", "playBlockFallSound", "getProjectile", "knockback", "collectEquipmentChanges", "detectEquipmentUpdates", "teleportTo", "tick", "getWeaponItem", "getMainHandItem", "lambda$collectEquipmentChanges$7", "lambda$collectEquipmentChanges$8", "handleEquipmentChanges"},
            p+"effect/MobEffectInstance": {"<init>"},
            p+"entity/AreaEffectCloud": {"<init>", "tick", "setDuration", "getDuration"},
            p+"level/Explosion": {"<init>", "explode", "makeDamageCalculator", "getSeenPercent"},
            p+"level/ExplosionDamageCalculator": {"shouldDamageEntity", "getEntityDamageAmount", "getKnockbackMultiplier"},
            p+"level/EntityBasedExplosionDamageCalculator": None,
            p+"level/block/state/BlockBehaviour$BlockStateBase": {"canHarvestBlock"},
            "net/neoforged/neoforge/common/extensions/IBlockStateExtension": {"canHarvestBlock"},
            "net/neoforged/neoforge/common/extensions/IBlockExtension": {"canHarvestBlock"},
            "net/neoforged/neoforge/common/CommonHooks": {"getProjectile", "doPlayerHarvestCheck", "firePlayerHarvestCheck"},
            "net/neoforged/neoforge/event/EventHooks": {"doPlayerHarvestCheck", "firePlayerHarvestCheck", "getEntitySizeForge", "onEnderTeleport"},
            p+"item/ItemStack": {"mineBlock"},
            p+"entity/player/Player": {"<clinit>", "updatePlayerPose", "getDefaultDimensions", "setForcedPose", "getForcedPose", "getProjectile"},
            p+"entity/Entity": {"refreshDimensions", "setPose", "tick", "baseTick", "teleportTo", "startRiding", "canRide", "removeVehicle", "stopRiding", "ejectPassengers", "rideTick", "removePassenger", "canAddPassenger", "addPassenger"},
            p+"entity/EntityDimensions": {"<init>", "scalable", "fixed", "withEyeHeight"},
        }
    records = {}
    with ZipFile(server) as overlay, ZipFile(srg) as base, ZipFile(universal) as neo:
        for owner, selected in selectors.items():
            path = owner+".class"
            sources = [(label, z) for label,z in (("overlay",overlay),("universal",neo),("srg",base)) if path in z.namelist()]
            require(bool(sources), "host class absent " + owner)
            label, source = sources[0]
            raw = source.read(path)
            rd = ClassReader(raw)
            methods = {}
            for key, body in disassemble(str(server)+":"+str(universal)+":"+str(srg), javap, owner).items():
                if body and (selected is None or key[0] in selected or key[0].startswith("lambda$tick$")):
                    methods[key[0]+key[1]] = summarize(rd, key, body)
            records[owner] = {"source": label, "class_sha256": digest(raw),
                              "parent": rd.parent, "interfaces": rd.interfaces,
                              "declared_methods": rd.methods, "fields": rd.fields,
                              "bootstrap_methods": rd.attributes.get("bootstrap_methods", []),
                              "methods": methods,
                              "selected_missing": sorted(set(selected or ()) - {m["name"] for m in rd.methods})}
    write_residual({"scope": "HOST_FINAL_BOUNDARY_DISCOVERY_ONLY", "neoforge": "21.1.250",
                    "artifact": identity, "records": records, "mutation": "NO_MUTATION",
                    "physical_qa": "NOT_TESTED", "new_certificates": 0}, output)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("old", "new", "javap", "output"):
        p.add_argument("--" + name, required=True, type=Path)
    p.add_argument("--consumer-output", type=Path)
    p.add_argument("--closure-output", type=Path)
    p.add_argument("--independent-output", type=Path)
    p.add_argument("--old-independent-output", type=Path)
    p.add_argument("--remaining-output", type=Path)
    p.add_argument("--old-consumer-output", type=Path)
    p.add_argument("--last-gaps-output", type=Path)
    p.add_argument("--residual-output", type=Path)
    p.add_argument("--host-residual-output", type=Path)
    p.add_argument("--host-server", type=Path)
    p.add_argument("--host-srg", type=Path)
    p.add_argument("--interoperability-output", type=Path)
    p.add_argument("--interoperability-followup-output", type=Path)
    p.add_argument("--host-followup-output", type=Path)
    p.add_argument("--host-final-output", type=Path)
    p.add_argument("--host-universal", type=Path)
    args = p.parse_args()
    if args.interoperability_followup_output:
        interoperability_followup_pass(args.old, args.javap, args.interoperability_followup_output)
        return
    if args.host_followup_output:
        require(all(x is not None for x in (args.host_server,args.host_srg,args.host_universal)), "host paths required")
        host_final_pass(args.host_server,args.host_srg,args.host_universal,args.javap,args.host_followup_output,followup=True)
        return
    if args.interoperability_output:
        interoperability_pass(args.old, args.javap, args.interoperability_output)
        return
    if args.host_final_output:
        require(all(x is not None for x in (args.host_server,args.host_srg,args.host_universal)), "host paths required")
        host_final_pass(args.host_server,args.host_srg,args.host_universal,args.javap,args.host_final_output)
        return
    if args.residual_output:
        residual_pass(args.old, args.javap, args.residual_output)
        return
    if args.host_residual_output:
        require(args.host_server is not None and args.host_srg is not None, "host paths required")
        host_residual_pass(args.host_server, args.host_srg, args.javap, args.host_residual_output)
        return
    if args.last_gaps_output or args.old_consumer_output:
        if args.last_gaps_output:
            last_gaps_pass(args.old, args.new, args.javap, args.last_gaps_output)
        if args.old_consumer_output:
            consumer_pass(args.old, args.javap, args.old_consumer_output, version="2.1.13")
        return
    if args.remaining_output:
        remaining_pass(args.old,args.new,args.javap,args.remaining_output)
        if args.old_independent_output:
            independent_objects_pass(args.old,args.javap,args.old_independent_output,version="2.1.13")
        return
    if args.independent_output:
        independent_objects_pass(args.new, args.javap, args.independent_output)
        return
    if args.closure_output:
        closure_pass(args.old, args.new, args.javap, args.closure_output)
        return
    require(not args.output.exists(), "output must be new")
    old, new = snapshot(args.old, "2.1.13", args.javap), snapshot(args.new, "2.3.0", args.javap)
    diff = compare(old, new)
    oldpaths, newpaths = set(old["class_paths"]), set(new["class_paths"])
    ad, bd = old["data_hashes"], new["data_hashes"]
    report = {"scope": "EXACT_ARTIFACT_DIFFERENTIAL_DISCOVERY_ONLY",
              "old": old, "new": new, "class_comparison": diff,
              "added_class_paths": sorted(newpaths-oldpaths), "removed_class_paths": sorted(oldpaths-newpaths),
              "added_data_paths": sorted(set(bd)-set(ad)), "removed_data_paths": sorted(set(ad)-set(bd)),
              "changed_data_paths": sorted(k for k in set(ad)&set(bd) if ad[k]!=bd[k]),
              "mutation": "NO_MUTATION", "physical_qa": "NOT_TESTED", "mutating_hook": "NOT_VERIFIED",
              "new_certificates": 0, "universe_closed": False}
    blob = canonical(report).encode("utf8")
    require(len(blob) < 8_000_000, "bounded report exceeded")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("xb") as f:
        f.write(blob)
    print("ARTIFACTS", json.dumps([old["artifact"], new["artifact"]], sort_keys=True))
    for name, row in diff.items():
        print("CLASS", name, json.dumps(row, sort_keys=True))
    for k in ("added_class_paths", "removed_class_paths", "added_data_paths", "removed_data_paths", "changed_data_paths"):
        print(k.upper(), json.dumps(report[k]))
    print("REPORT_BYTES", len(blob), "REPORT_SHA256", digest(blob))
    if args.consumer_output:
        consumer_pass(args.new, args.javap, args.consumer_output)

if __name__ == "__main__":
    main()
