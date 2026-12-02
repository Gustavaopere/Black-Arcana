#!/usr/bin/env python3
"""Read-only differential triage of exact Alex's Mobs 2.1.13/2.3.0 artifacts.

Reuses the existing ClassReader and javap parser. A class/hash match is not a
transitive behavior certificate. No third-party code is executed or committed.
"""
import argparse
import hashlib
import json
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

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("old", "new", "javap", "output"):
        p.add_argument("--" + name, required=True, type=Path)
    args = p.parse_args()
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

if __name__ == "__main__":
    main()
