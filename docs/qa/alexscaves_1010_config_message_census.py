#!/usr/bin/env python3
"""Bounded, read-only exact configuration/message discovery; no contract promotion."""
import argparse
import json
import re
from pathlib import Path
from zipfile import ZipFile

from alexscaves_1010_armor_material_audit import (
    ClassReader, PREFIX, PROVIDER, SHA1, SHA256, SIZE, canonical, digest,
    require, verify_artifact, disassemble, rows,
)

SERVER = PREFIX + "server/config/ACServerConfig"
CLIENT = PREFIX + "client/config/ACClientConfig"
MESSAGE = PREFIX + "server/message/"
ROSTER = "2296d31ecc7fabb375922b8ad23c7a25c3e969bdfd80d5e1aa602034ae5d62ed"
ALREADY = {
    SERVER: set("darknessCloakChargeTime darknessCloakFlightTime devastatingTremorzillaBeam drownedDivingGearSpawnChance nucleeperFuseTime nukeExplosionSizeModifier nukeMaxBlockExplosionResistance nukesSpawnItemDrops nuclearFurnaceBlastingOnly nuclearFurnaceCustomType onlyOneResearchNeeded sugarRushSlowsTime totemOfPossessionPlayers walkingOnMagnets".split()),
    CLIENT: {"radiationGlowEffect", "sugarRushSaturationEffect"},
}
KNOWN_MESSAGES = set("ACNetwork ACNetworkContext ArmorKeyMessage BeholderRotateMessage BeholderSyncMessage PossessionKeyMessage UpdateEffectVisualityEntityMessage UpdateItemTagMessage".split())
FIELD_OPS = {"getfield", "putfield", "getstatic", "putstatic"}

def selected_refs(reader, fields, messages):
    """Exact typed owners and names, not string or substring hits."""
    refs = {}
    for index, entry in enumerate(reader.pool):
        if entry is None:
            continue
        tag, _ = entry
        if tag in (9, 10, 11):
            _, owner, signature = reader.resolve(index)
            _, name, desc = signature
            if tag == 9 and name in fields.get(owner, set()):
                refs[index] = {"kind": "config_field", "owner": owner, "name": name, "descriptor": desc}
            elif owner in messages:
                refs[index] = {"kind": "message_member", "owner": owner, "name": name, "descriptor": desc}
        elif tag == 7 and reader.resolve(index) in messages:
            refs[index] = {"kind": "message_class", "owner": reader.resolve(index)}
    return refs

def sites_for(body, refs):
    result = []
    ins = rows(body)
    for i, item in enumerate(ins):
        match = re.match(r"#(\d+)(?:\s|,|$)", item["operand"])
        if not match or int(match[1]) not in refs:
            continue
        ref = refs[int(match[1])]
        if ref["kind"] == "config_field":
            require(item["opcode"] in FIELD_OPS, "unexpected field opcode")
        before, after = (18, 2) if item["opcode"] == "putfield" and ref["kind"] == "config_field" else (7, 14)
        result.append({"site": item, "reference": ref, "window": ins[max(0, i-before):i+after+1]})
    return result

def inspect(jar, javap):
    verify_artifact(jar)
    inv = json.loads((PROVIDER / "INTEGRATION-SCOPE-INVENTORY-1.0.10.json").read_text(encoding="utf8"))
    require(inv["artifact"]["sha256"] == SHA256 and inv["artifact"]["sha1"] == SHA1, "inventory artifact identity")
    family = inv["remaining_family_inventory"]
    expected = {SERVER: set(family["server_config_fields"]), CLIENT: set(family["client_config_fields"])}
    require(len(expected[SERVER]) == 40 and len(expected[CLIENT]) == 15, "inventory counts")
    require(all(ALREADY[k] <= expected[k] for k in expected), "known fields")
    fields = {k: v - ALREADY[k] for k,v in expected.items()}
    msg_roster = {PREFIX + n for n in family["message_outer_classes"]}
    require(len(msg_roster) == 18 and {MESSAGE+n for n in KNOWN_MESSAGES} <= msg_roster, "message inventory")
    messages = msg_roster - {MESSAGE+n for n in KNOWN_MESSAGES}
    require(sum(map(len, fields.values())) == 39 and len(messages) == 10, "pending roster")
    report = {
        "artifact": {"sha1": SHA1, "sha256": SHA256, "size_bytes": SIZE, "version": "1.0.10"},
        "scope": "PENDING_CONFIG_FIELDREF_AND_MESSAGE_DISCOVERY_ONLY",
        "mutation": "NO_MUTATION", "mutating_hook": "NOT_VERIFIED", "physical_qa": "NOT_TESTED",
        "static_contract": "NOT_CERTIFIED", "provider_universe_closed": False,
        "pending_fields": {k: sorted(v) for k,v in fields.items()},
        "pending_messages": sorted(messages), "classes": {}, "config_declarations": {},
        "limits": "Exact Fieldref/Methodref/Class constant owners and javap instruction sites; no inference of reflection, transformed code, effective config, permission, or complete semantic universe.",
    }
    with ZipFile(jar) as z:
        names = z.namelist()
        roster = sorted(n for n in names if n.endswith(".class"))
        require(len(names) == len(set(names)) and len(roster) == 1555, "publisher roster")
        require(digest(("\n".join(roster)+"\n").encode()) == ROSTER, "class roster digest")
        report["class_count"] = len(roster)
        report["class_roster_sha256"] = ROSTER
        for path in roster:
            raw = z.read(path)
            rd = ClassReader(raw)
            require(rd.name + ".class" == path, "class identity")
            if rd.name in expected:
                require(expected[rd.name] <= {m["name"] for m in rd.fields}, "declared config fields")
                report["config_declarations"][rd.name] = {"class_sha256": digest(raw), "fields": rd.fields}
            refs = selected_refs(rd, fields, messages)
            if not refs and rd.name not in messages:
                continue
            methods = []
            decls = {(m["name"], m["descriptor"]): m for m in rd.methods}
            bodies = disassemble(jar, javap, rd.name)
            require(len(decls) == len(rd.methods), "unique declarations")
            for key, body in sorted(bodies.items()):
                sites = sites_for(body, refs)
                handler = rd.name in messages and (key[0] == "handle" or key[0].startswith("lambda$handle$"))
                if not sites and not handler:
                    continue
                require(key in decls and "code_sha256" in decls[key], "executable declaration missing")
                row = {"declaration": decls[key], "sites": sites, "instruction_count": len(body)}
                if handler:
                    ins = rows(body)
                    # Keep material branch/call/field anchors, not wholesale disassembly.
                    row["handler_anchors"] = [x for x in ins if x["opcode"].startswith(("if", "invoke", "get", "put", "return", "goto", "checkcast", "instanceof"))]
                methods.append(row)
            report["classes"][rd.name] = {"class_sha256": digest(raw), "constant_refs": refs, "methods": methods,
                **({"message_declarations": rd.methods, "message_fields": rd.fields} if rd.name in messages else {})}
        require(set(report["config_declarations"]) == set(expected), "config classes")
        require(messages <= set(report["classes"]), "message declarations")
    require(len(report["classes"]) <= 300, "bounded owner budget")
    for owner, pending in fields.items():
        writes = {s["reference"]["name"] for m in report["classes"][owner]["methods"] if m["declaration"]["name"] == "<init>"
                  for s in m["sites"] if s["reference"]["kind"] == "config_field" and s["reference"]["owner"] == owner
                  and s["site"]["opcode"] == "putfield"}
        require(writes == pending, "pending constructor bindings: " + owner)
    return report

def print_summary(report):
    found = {}
    for owner, item in report["classes"].items():
        for method in item["methods"]:
            d = method["declaration"]
            for site in method["sites"]:
                ref = site["reference"]
                if ref["kind"] != "config_field":
                    continue
                key = (ref["owner"], ref["name"])
                found.setdefault(key, []).append({"owner": owner, "class_sha256": item["class_sha256"],
                    "method": d["name"], "descriptor": d["descriptor"], "code_sha256": d["code_sha256"], **site})
    for owner, names in report["pending_fields"].items():
        for name in names:
            items = found.get((owner,name), [])
            print("FIELD", json.dumps({"owner": owner, "field": name, "sites": [
                {"owner": x["owner"], "method": x["method"], "descriptor": x["descriptor"],
                 "offset": x["site"]["offset"], "opcode": x["site"]["opcode"]} for x in items]}, sort_keys=True))
            if name in {"amberMonolithMeanTime", "atlatitanMaxExplosionResistance"}:
                for x in items:
                    print("FIRST_FIELD", json.dumps({"field": name, **x}, sort_keys=True))
    for owner in report["pending_messages"]:
        item = report["classes"][owner]
        print("MESSAGE", json.dumps({"owner": owner, "class_sha256": item["class_sha256"],
            "methods": [{"name": m["declaration"]["name"], "descriptor": m["declaration"]["descriptor"],
                         "code_sha256": m["declaration"]["code_sha256"]} for m in item["methods"]]}, sort_keys=True))
        if owner.endswith("/PlayerJumpFromMagnetMessage"):
            for m in item["methods"]:
                if "handler_anchors" in m:
                    print("MAGNET_JUMP_HANDLER", json.dumps({"owner": owner, "declaration": m["declaration"],
                        "anchors": m["handler_anchors"]}, sort_keys=True))

def self_test():
    ref = {12: {"kind": "config_field", "owner": SERVER, "name": "x", "descriptor": "I"}}
    body = {0: ("getfield","#12","Field x:I"), 3: ("getfield","#123","Field other:I"), 6: ("return","","")}
    result = sites_for(body, ref)
    require(len(result) == 1 and result[0]["site"]["offset"] == 0, "exact constant-pool index")
    print("PASS exact field-site selection")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--jar", type=Path)
    p.add_argument("--javap", default="javap")
    p.add_argument("--output", type=Path)
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
    else:
        require(args.jar and args.output and not args.output.exists(), "write once")
        report = inspect(args.jar, args.javap)
        raw = canonical(report).encode()
        require(len(raw) <= 12_000_000, "report budget")
        with args.output.open("xb") as handle:
            handle.write(raw)
        print("REPORT_SHA256", digest(raw), "BYTES", len(raw))
        print_summary(report)
        print("DISCOVERY_ONLY NO_MUTATION")
