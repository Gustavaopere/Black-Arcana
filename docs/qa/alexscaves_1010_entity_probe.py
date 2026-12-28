#!/usr/bin/env python3
"""Read-only entity evidence from the exact Alex's Caves 1.0.10 publisher JAR.

Prints a compact trace (calls, constants, field accesses, branches) for the
requested entities and compares every traced member with the committed 1.1.3
artifact manifest. Fails closed on a wrong JAR or a missing class.
"""
import argparse, hashlib, json, re, subprocess, sys, tempfile, zipfile
from pathlib import Path

SHA256 = "36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c"
PKG = "com/github/alexmodguy/alexscaves/"
LIVING = PKG + "server/entity/living/"
REGISTRY = PKG + "server/entity/ACEntityRegistry.class"
INS = re.compile(r"^\s+(\d+): (\w+)(?:\s+([^/]*?))?(?:\s*//\s*(.*))?$")
ARITH = {t + op for t in "ilfd" for op in ("add", "sub", "mul", "div", "rem", "neg")}


def short(name):
    return re.sub(r"(?:[a-z0-9_]+/)+([A-Za-z0-9_$]+)", r"\1", name)


def javap(tool, root, member):
    return subprocess.run([tool, "-v", "-p", "-constants", "-classpath", str(root),
                           member[:-6].replace("/", ".")],
                          capture_output=True, text=True, check=True).stdout


def bootstraps(text):
    """invokedynamic index -> implementation handle."""
    out, index = {}, None
    tail = text.split("\nBootstrapMethods:\n")[1:]
    for line in (tail[0].splitlines() if tail else []):
        head = re.match(r"^\s+(\d+): #\d+ REF_", line)
        if head:
            index = int(head.group(1))
            continue
        ref = re.search(r"REF_\w+ ([^:]+):", line)
        if ref and index is not None:
            out[index] = short(ref.group(1).replace('"', ""))
    return out


def methods(text):
    handles, name, body = bootstraps(text), None, []
    lines = text.split("\nBootstrapMethods:\n")[0].splitlines()
    for pos, line in enumerate(lines):
        if re.match(r"^  \S.*;$", line) and pos + 1 < len(lines) and "descriptor:" in lines[pos + 1]:
            if name:
                yield name, body
            sig = line.strip().rstrip(";")
            head = sig.split("(")[0].split()
            label = "static" if sig == "static {}" else head[-1] if "(" in sig else None
            desc = lines[pos + 1].split("descriptor:")[1].strip()
            name, body = (short(label) + " " + short(desc), []) if label else (None, [])
            continue
        match = INS.match(line)
        if not name or not match:
            continue
        off, op, arg, note = match.groups()
        arg, note = (arg or "").strip(), (note or "").strip()
        item = None
        if op.startswith("invokedynamic"):
            found = re.search(r"#(\d+):(\w+)", note)
            item = "lambda " + handles.get(int(found.group(1)), found.group(2)) if found else note
        elif op.startswith("invoke"):
            item = short(re.sub(r"^\w*Method ", "", note).split(":")[0].replace('"', ""))
        elif op in ("getstatic", "getfield", "putstatic", "putfield"):
            field = short(note.removeprefix("Field ").split(":")[0])
            item = ("=" if op.startswith("put") else "") + field
        elif op.startswith("ldc"):
            item = re.sub(r"^(?:String|float|int|double|long|class) ", "", short(note) if note.startswith("class") else note)
            if note.startswith("String"):
                item = repr(note[7:])
        elif op in ("bipush", "sipush"):
            item = arg
        elif re.match(r"^[ilfd]const_", op):
            item = op.split("_")[1].replace("m1", "-1") + ("" if op[0] == "i" else op[0])
        elif op in ("new", "instanceof"):
            item = op + " " + short(note.removeprefix("class "))
        elif op.startswith("if") or op == "goto":
            item = f"{op}>{arg}"
        elif re.match(r"^[ilfda](load|store)(_\d)?$", op):
            slot = op.rsplit("_", 1)[1] if "_" in op else arg
            if not (op.startswith("a") and slot == "0"):
                item = ("=$" if "store" in op else "$") + slot
        elif op == "iinc":
            item = "iinc $" + arg.replace(" ", "")
        elif op.endswith("switch"):
            item = op
        elif op in ARITH or op.endswith("return") or op == "athrow":
            item = op
        if item is not None:
            body.append(f"{off}:{item}")
    if name:
        yield name, body


def dump(member, text):
    print(f"\n#### {member.removeprefix(PKG)}")
    header = text.split("\n{\n")[0]
    for line in header.splitlines():
        if re.search(r"^(public|final|abstract|class|interface)|super_class|interfaces:", line.strip()):
            print(short(line.strip()))
            break
    for name, body in methods(text):
        if not body:
            continue
        print(f"## {name}")
        for start in range(0, len(body), 10):
            print(" ".join(body[start:start + 10]))


def superclass(text):
    found = re.search(r"super_class: #\d+\s+// (\S+)", text)
    return found.group(1) + ".class" if found else None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--jar", required=True)
    parser.add_argument("--javap", required=True)
    parser.add_argument("--manifest113", required=True)
    parser.add_argument("--entities", required=True, help="comma separated registry ids")
    parser.add_argument("--xref", default="", help="comma separated member names to locate")
    parser.add_argument("--members", default="", help="comma separated JAR file names to dump as well")
    parser.add_argument("--data", default="", help="comma separated data JSON stems to print in full")
    args = parser.parse_args()
    data = Path(args.jar).read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256:
        sys.exit("wrong publisher JAR")
    later = {e["path"]: e["sha256"] for e in json.loads(
        Path(args.manifest113).read_text(encoding="utf8"))["artifact_files"]}
    wanted = [x for x in args.entities.split(",") if x]
    traced = []
    with zipfile.ZipFile(args.jar) as jar, tempfile.TemporaryDirectory() as tmp:
        names = set(jar.namelist())
        jar.extractall(tmp)
        cache = {}

        def read(member):
            if member not in cache:
                cache[member] = javap(args.javap, tmp, member)
            return cache[member]

        registry = read(REGISTRY)
        print("#### ALL REGISTERED ENTITY TYPES")
        for name, body in methods(registry):
            text = " ".join(body)
            if name.startswith("static") or "lambda$" in name or "initializeAttributes" in name \
                    or "spawnPlacements" in name or "Placement" in name:
                print(f"## {name}\n{text}")
        queue, seen = [], set()
        for entity in wanted:
            stem = "".join(p.capitalize() for p in entity.split("_")) + "Entity"
            found = [n for n in sorted(names) if n.startswith(PKG + "server/entity/")
                     and n.endswith("/" + stem + ".class")]
            if len(found) != 1:
                sys.exit("missing or ambiguous entity class " + stem)
            queue.append(found[0])
        while queue:
            member = queue.pop(0)
            if member in seen or member not in names:
                continue
            seen.add(member)
            text = read(member)
            dump(member, text)
            traced.append(member)
            parent = superclass(text)
            if parent and parent.startswith(PKG):
                queue.append(parent)
            stem = member[:-6]
            queue += sorted(n for n in names if n.startswith(stem + "$") and n.endswith(".class"))
            queue += sorted({m + ".class" for m in re.findall(
                r"new\s+#\d+\s+// class (" + PKG + r"server/entity/ai/[\w$]+)", text)})
        for suffix in [x for x in args.members.split(",") if x]:
            found = [n for n in sorted(names) if n.endswith("/" + suffix)]
            if not found:
                sys.exit("missing member " + suffix)
            for member in found:
                if member in seen:
                    continue
                seen.add(member)
                traced.append(member)
                if member.endswith(".class"):
                    dump(member, read(member))
                else:
                    print(f"\n#### {member}\n{jar.read(member).decode('utf8', 'replace')[:4000]}")
        for stem in [x for x in args.data.split(",") if x]:
            found = [n for n in sorted(names) if n.startswith("data/") and n.endswith(f"/{stem}.json")]
            if not found:
                print(f"\n#### DATA MISSING {stem}")
            for member in found:
                traced.append(member)
                raw = jar.read(member).decode("utf8", "replace")
                print(f"\n#### {member}\n{json.dumps(json.loads(raw), separators=(',', ':'))[:20000]}")
        for token in [x for x in args.xref.split(",") if x]:
            print(f"\n#### XREF {token}")
            for member in sorted(n for n in names if n.endswith(".class")):
                if token.encode() not in jar.read(member):
                    continue
                hits = [name for name, body in methods(read(member))
                        if any(token in item for item in body)]
                print(f"{member.removeprefix(PKG)}: {hits}")
        print("\n#### DATA REFERENCES")
        for entity in wanted:
            token = f'"alexscaves:{entity}"'
            for n in sorted(names):
                if not (n.startswith("data/") and n.endswith(".json")):
                    continue
                raw = jar.read(n).decode("utf8", "replace")
                if n.endswith(f"loot_table/entities/{entity}.json") or token in raw:
                    traced.append(n)
                    compact = json.dumps(json.loads(raw), separators=(",", ":"))
                    if len(compact) > 1500:
                        hits = [compact[max(0, m.start() - 60):m.end() + 90]
                                for m in re.finditer(re.escape(token), compact)]
                        compact = " ... ".join(hits[:4])
                    print(f"{entity} | {n} | {compact}")
        print("\n#### PARITY WITH 1.1.3 MANIFEST")
        for member in dict.fromkeys([REGISTRY] + traced):
            digest = hashlib.sha256(jar.read(member)).hexdigest()
            other = later.get(member)
            state = "IDENTICAL" if other == digest else ("ABSENT_113" if other is None else "DIFFERS")
            print(f"{state} {digest} {member}")


if __name__ == "__main__":
    main()
