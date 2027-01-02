#!/usr/bin/env python3
"""Audit catalog completion, static contracts and runtime states in every INDEX.md.

The old ✅ folder prefix means inventory, not technically complete. The checked
scope is the filesystem snapshot of individually identifiable Markdown cards.
It is NOT a claim that all JAR/JSON/aggregated objects have been discovered.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PROVIDERS = REPO / "wiki/modpack-catalog/providers"
LEDGER = REPO / "wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json"
IGNORED_PARTS = frozenset({
    "audits", "audit", "technical", "references", "reference", "meta",
    "docs", "evidence", "qa", "source", "tests", "test", "examples",
    "example", "registry", "registries", "checkpoints", "snapshots",
    "resources", "assets", "research",
})
IGNORED_NAME = re.compile(
    r"^(?:index|overview|technical|catalog|progress|verification|source|audit|"
    r"summary|evidence|readme|changelog|inventory|policy|checkpoint|"
    r"integration|compatibility|perk-ready|baseline|migration|coverage|notes|"
    r"safety|status|registry|qa)[-_]", re.I
)
# Ace 1.2.7.2 registers 27 example items unconditionally in production,
# plus one distinct ArmorMaterial. Other providers' example folders remain ignored.
# This exact allowlist prevents tutorial/example documentation from silently
# becoming a perk-ready candidate when it is not a real provider object.
ACES_1272_PRODUCTION_EXAMPLE_CARDS = frozenset({
    "example_ap_magic_sword.md",
    "example_ap_sword.md",
    "example_armor_boots.md",
    "example_armor_chestplate.md",
    "example_armor_helmet.md",
    "example_armor_leggings.md",
    "example_armor_material.md",
    "example_chromatic_aberration.md",
    "example_curio.md",
    "example_dome.md",
    "example_gun.md",
    "example_imbue_curio.md",
    "example_imbue_staff.md",
    "example_impact_frame_blue.md",
    "example_impact_frame_green.md",
    "example_impact_frame_purple.md",
    "example_impact_frame_red.md",
    "example_impact_frame_white.md",
    "example_impact_frame_white_aberration.md",
    "example_loot_bag.md",
    "example_passive_ability_spellbook.md",
    "example_ribbon.md",
    "example_roar.md",
    "example_roar_ring.md",
    "example_sheath.md",
    "example_staff.md",
    "example_trail.md",
    "example_unqiue_ability_spellbook.md",
})

REQUIRED_EVIDENCE = frozenset({
    "identity", "behavior", "parameters", "targeting", "costs",
    "integration", "validation",
})
PER_FOLDER = re.compile(r"\*\*Homologadas para perks \(somente fichas detectadas\): (\d+)/(\d+)\.\*\*")
CATALOG_FOLDER = re.compile(r"\*\*Fichas catalogadas \(somente fichas detectadas\): (\d+)/(\d+)\.\*\*")
CATALOG_STATE = re.compile(r"\*\*Catálogo desta árvore:\*\* (✅|⚠️)")
GLOBAL = re.compile(r"\*\*Mods com escopo integral certificado: (\d+)/(\d+)\.\*\*")
GLOBAL_OBJECTS = re.compile(r"\*\*Fichas com contrato técnico estático certificado: (\d+)/(\d+)\.\*\*")
GLOBAL_CATALOG = re.compile(r"\*\*Providers com catálogo concluído: (\d+)/(\d+)\.\*\*")
GLOBAL_CATALOG_OBJECTS = re.compile(r"\*\*Fichas catalogadas \(somente fichas detectadas\): (\d+)/(\d+)\.\*\*")
CARD_ROW = re.compile(r"^\| (✅|⚠️) \| .*? \| \[.*?\]\(([^)]+\.md)\) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", re.M)
PROVIDER_ROW = re.compile(r"^\| (✅|⚠️) \| .*? \| ([^|]+) \| (\d+) \| (✅|⚠️) \| ([^|]+) \| ([^|]+) \| \[Ver fichas\]\(([^)]+)/INDEX\.md\) \|$", re.M)
CHILD_ROW = re.compile(r"^\| (✅|⚠️) \| [^|]+ \| ([^|]+) \| (\d+) \| \[Abrir índice\]\(([^)]+)/INDEX\.md\) \|$", re.M)

class CatalogIndexError(ValueError):
    pass

def _unique_pairs(pairs):
    found = {}
    for k, v in pairs:
        if k in found:
            raise CatalogIndexError("duplicate JSON key: " + k)
        found[k] = v
    return found

def read_ledger(path=None):
    if path is None:
        path = LEDGER
    doc = json.loads(path.read_text(encoding="utf8"), object_pairs_hook=_unique_pairs)
    if not isinstance(doc, dict) or doc.get("schema_version") != 1:
        raise CatalogIndexError("missing completion ledger schema v1")
    objects = doc.get("objects")
    if not isinstance(objects, dict) or not isinstance(doc.get("providers"), dict):
        raise CatalogIndexError("missing certification dictionaries")
    for rel, item in objects.items():
        p = PROVIDERS / rel
        if not p.is_file() or not is_card(p):
            raise CatalogIndexError("certificate path is not an individual card: " + rel)
        if not isinstance(item, dict) or item.get("status") != "COMPLETE_PERK_READY":
            raise CatalogIndexError("unrecognized certification state: " + rel)
        # A ✅ covers the static catalog contract, not approval to mutate
        # provider-native runtime. Version and exact physical artifact provenance
        # are mandatory; source-only semantics are clearly scoped.
        if item.get("claim_scope") != "STATIC_TECHNICAL_CATALOG_ONLY":
            raise CatalogIndexError("certification scope must be explicit and limited: " + rel)
        # Familiar source audits must not claim the glyph+ritual 109-ID
        # binary identity proof. Physical JAR SHA is release provenance only.
        source_grades = {
            "PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY",
            "PINNED_SOURCE_WITH_RELEASE_SHA_ONLY",
        }
        if item.get("evidence_grade") not in source_grades | {
                "SHA_EXACT_BINARY_BEHAVIOR"}:
            raise CatalogIndexError("unknown or missing evidence grade: " + rel)
        if (item["evidence_grade"] in source_grades
                and (not isinstance(item.get("source_revision"), str)
                     or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+@[0-9a-f]{40}",
                                         item["source_revision"]))):
            raise CatalogIndexError("missing exact pinned source revision: " + rel)
        if not isinstance(item.get("version"), str) or not item["version"].strip():
            raise CatalogIndexError("missing exact provider release: " + rel)
        if not isinstance(item.get("artifact_sha1"), str) or not re.fullmatch(
                r"[0-9a-f]{40}", item["artifact_sha1"]):
            raise CatalogIndexError("missing SHA-1 physical release evidence: " + rel)
        if item.get("mutating_hook") not in {"NOT_VERIFIED", "VERIFIED_CONTRACT"}:
            raise CatalogIndexError("unsafe/ambiguous mutating-hook state: " + rel)
        if item.get("physical_qa") not in {"NOT_TESTED", "PHYSICALLY_VERIFIED"}:
            raise CatalogIndexError("unsafe/ambiguous physical QA state: " + rel)
        evidence = item.get("evidence")
        if not isinstance(evidence, dict) or set(evidence) != REQUIRED_EVIDENCE:
            raise CatalogIndexError("missing required technical evidence: " + rel)
        for field in sorted(REQUIRED_EVIDENCE):
            proof = evidence[field]
            if not isinstance(proof, dict) or set(proof) != {"path", "reason"}:
                raise CatalogIndexError("evidence must have path + reason: " + rel + " " + field)
            cited = proof["path"]
            why = proof["reason"]
            if not isinstance(cited, str) or not isinstance(why, str) or len(why.strip()) < 18:
                raise CatalogIndexError("empty/weak evidence locator or rationale: " + rel + " " + field)
            # Reject URL, absolute and parent escape; CI must be able to inspect
            # the referenced artifact inside this very checkout.
            parts = Path(cited).parts
            if not cited.endswith(".md") or not parts or any(
                    p in {"..", ".", ""} for p in parts
                ) or Path(cited).is_absolute() or "://" in cited:
                raise CatalogIndexError("nonlocal or unsafe evidence path: " + rel + " " + field)
            resolved = REPO.joinpath(*parts).resolve()
            if not resolved.is_relative_to(REPO.resolve()) or not resolved.is_file():
                raise CatalogIndexError("missing referenced evidence file: " + rel + " " + field)
    for mod, item in doc["providers"].items():
        if not (PROVIDERS / mod).is_dir() or not isinstance(item, dict):
            raise CatalogIndexError("invalid provider certification: " + mod)
        if item.get("universe_closed"):
            if not isinstance(item.get("evidence"), str) or not item["evidence"].strip():
                raise CatalogIndexError("provider universe cannot close without evidence: " + mod)
        if "applicable_scope" in item:
            folder = PROVIDERS / mod
            cards = [p for p in folder.rglob("*.md") if is_card(p)]
            if not mod_certified(folder, cards, doc):
                raise CatalogIndexError("invalid scoped provider closure: " + mod)
    return doc

def is_card(path: Path) -> bool:
    rel = path.relative_to(PROVIDERS)
    if path.suffix != ".md" or len(rel.parts) < 2:
        return False
    name = path.name
    # A real registered Ars Additions system, not a source-evidence document.
    # Preserve the historical individual card path without broadening source-*.
    if rel.parts == ("✅-ars-additions", "systems", "source-spawner.md"):
        return True
    if name in {"README.md", "INDEX.md"} or not re.match(r"^[a-z]", name) or IGNORED_NAME.match(name):
        return False
    if (len(rel.parts) == 3
            and rel.parts[:2] == ("✅-aces-spell-utils", "examples")
            and name in ACES_1272_PRODUCTION_EXAMPLE_CARDS):
        return True
    return not any(
        segment in IGNORED_PARTS or re.match(r"^(?:source-|registry-|audit-|technical-|evidence-)", segment, re.I)
        for segment in rel.parts[1:-1]
    )

def inventory():
    dirs = sorted((p for p in PROVIDERS.rglob("*") if p.is_dir()))
    mods = sorted((p for p in PROVIDERS.iterdir() if p.is_dir()))
    cards = sorted((p for p in PROVIDERS.rglob("*.md") if is_card(p)))
    return dirs, mods, cards

def certified(card, ledger):
    return card.relative_to(PROVIDERS).as_posix() in ledger["objects"]

def in_tree(path: Path, folder: Path) -> bool:
    """Lexical inventory ancestry; security containment must still use resolve()."""
    folder_parts = folder.parts
    return (path.anchor == folder.anchor
            and path.parts[:len(folder_parts)] == folder_parts)

def scoped_mod_certified(mod, cards, ledger, info):
    """Close only an explicitly partitioned, pinned composition; never certify exclusions."""
    scope = info.get("applicable_scope")
    if not isinstance(scope, dict) or set(scope) != {
            "modlist_revision", "modlist_blob", "applicable_cards", "excluded_cards"}:
        return False
    version, artifact, source = (info.get(k) for k in ("version", "artifact_sha1", "source_revision"))
    modlist, blob = scope["modlist_revision"], scope["modlist_blob"]
    revision_pattern = r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+@[0-9a-f]{40}"
    if (info.get("claim_scope") != "STATIC_TECHNICAL_CATALOG_ONLY"
            or not isinstance(version, str) or not version.strip()
            or any(not isinstance(v, str) or not re.fullmatch(r"[0-9a-f]{40}", v)
                   for v in (artifact, blob))
            or any(not isinstance(v, str) or not re.fullmatch(revision_pattern, v)
                   for v in (source, modlist))):
        return False
    active, excluded = scope["applicable_cards"], scope["excluded_cards"]
    if (not isinstance(active, list) or not active
            or not all(isinstance(p, str) for p in active)
            or not isinstance(excluded, dict) or not excluded
            or len(active) != len(set(active)) or set(active) & set(excluded)
            or type(info.get("object_count")) is not int or info["object_count"] != len(active)
            or set(active) | set(excluded) != {p.relative_to(mod).as_posix() for p in cards}):
        return False
    locator = info.get("evidence")
    if (not isinstance(locator, str) or not locator.endswith(".md")
            or any(p in {"", ".", ".."} for p in locator.split("/"))
            or ":" in locator or "\\" in locator):
        return False
    proof_path = (REPO / locator).resolve()
    if not proof_path.is_relative_to(mod.resolve()) or not proof_path.is_file():
        return False
    proof = proof_path.read_text(encoding="utf8")
    if not all(token in proof for token in (version, artifact, source, modlist, blob, info["claim_scope"])):
        return False
    for rel in active:
        cert = ledger["objects"].get((mod / rel).relative_to(PROVIDERS).as_posix(), {})
        if (cert.get("status") != "COMPLETE_PERK_READY" or cert.get("version") != version
                or cert.get("artifact_sha1") != artifact or cert.get("source_revision") != source):
            return False
    for rel, exclusion in excluded.items():
        if not isinstance(exclusion, dict) or set(exclusion) != {"state", "reason"}:
            return False
        state, reason = exclusion["state"], exclusion["reason"]
        if (not isinstance(reason, str) or len(reason.strip()) < 18
                or any(c in reason for c in "|\n\r")
                or f"| `{rel}` | {state} | {reason} |" not in proof):
            return False
        cert = ledger["objects"].get((mod / rel).relative_to(PROVIDERS).as_posix())
        if state == "OPTIONAL_DEPENDENCY_ABSENT":
            if cert is not None:
                return False
        elif state == "HISTORICAL_ONLY":
            if (not cert or cert.get("status") != "COMPLETE_PERK_READY"
                    or cert.get("version") == version or cert.get("artifact_sha1") == artifact):
                return False
        else:
            return False
    return True

def mod_certified(mod, cards, ledger):
    these = [p for p in cards if in_tree(p, mod)]
    info = ledger["providers"].get(mod.name, {})
    if "applicable_scope" in info:
        return (info.get("universe_closed") is True
                and scoped_mod_certified(mod, these, ledger, info))
    if info.get("universe_closed") is True and info.get("evidence"):
        expected = info.get("object_count")
        # A provider with a proven empty catalogable universe has no per-object
        # cards to certify; the closure evidence is the provider-level proof.
        # object_count must be explicitly declared as 0 (not missing/null/undefined),
        # and the provider must explicitly declare a zero-universe closure status.
        # The evidence file must exist, be a Markdown file, located in the corresponding provider directory,
        # and its content must be consistent with the provider identity and closure claim.
        if (not these and type(expected) is int and expected == 0
                and info.get("status") == "CATALOGED_STATIC_ZERO_UNIVERSE"):
            evidence = info.get("evidence")
            if not isinstance(evidence, str) or not evidence.strip():
                return False
            # Safety: must be a repo-relative .md path with no traversal/absolute/URL forms.
            parts = Path(evidence).parts
            if (not evidence.endswith(".md")
                    or not parts
                    or any(p in {"..", ".", ""} for p in parts)
                    or Path(evidence).is_absolute()
                    or ":" in evidence
                    or "\\" in evidence
                    or "://" in evidence):
                return False
            # Resolve real repo-relative paths first; fall back to provider-relative for test roots.
            evidence_path = (REPO / evidence).resolve()
            if not evidence_path.is_file():
                evidence_path = (mod / evidence).resolve()
            try:
                if not evidence_path.is_file():
                    return False
                # Must be inside the corresponding provider directory.
                if not evidence_path.is_relative_to(mod.resolve()):
                    return False
                evidence_text = evidence_path.read_text(encoding="utf-8", errors="ignore")
                text_lower = evidence_text.lower()
                mod_name = mod.name.lstrip("✅-").lstrip("⚠️-").lower()
                # Identity: must correspond to this provider (not generic "provider" words).
                has_identity_marker = (mod.name.lower() in text_lower
                                       or mod_name in text_lower
                                       or mod_name.replace('-', '_') in text_lower
                                       or mod_name.replace('-', ' ') in text_lower)
                # Applicable version/hash must be present in evidence.
                version = info.get("version")
                has_version = isinstance(version, str) and version.strip() != "" and version.lower() in text_lower
                has_hash = any(
                    isinstance(info.get(k), str) and info.get(k).strip() != "" and info.get(k).lower() in text_lower
                    for k in ("artifact_sha1", "artifact_sha256")
                )
                # Explicit zero-universe closed declaration (no generic 'closed'/'zero' alone).
                has_explicit_zero_universe = (
                    "zero_semantic" in text_lower
                    or "zero semantic-magic" in text_lower
                    or "universo semântico-mágico próprio fechado em 0" in text_lower
                    or "universo semantico-magico proprio fechado em 0" in text_lower
                    or "semantic-magic/perk-relevant universe: 0" in text_lower
                    or "zero semantic-magic/perk-relevant universe" in text_lower
                )
                has_explicit_closed = (
                    "universo fechado" in text_lower
                    or "universe closed" in text_lower
                    or "closed in 0" in text_lower
                    or "fechado em 0" in text_lower
                )
                has_explicit_object_count_zero = (
                    "object_count=0" in text_lower
                    or "object_count: 0" in text_lower
                    or "object count: 0" in text_lower
                    or "| 0 |" in text_lower
                    or "objeto(s) proprio(s)" in text_lower and "0" in text_lower
                )
                if not (has_identity_marker and has_version and has_hash
                        and has_explicit_zero_universe and has_explicit_closed and has_explicit_object_count_zero):
                    return False
            except Exception:
                return False
            return True
        return bool(these and all(certified(p, ledger) for p in these))
    return False

def cataloged(card, ledger, closed):
    """Documentation proof and static certification are independent evidence paths."""
    return card.relative_to(PROVIDERS).parts[0] in closed or certified(card, ledger)

def mod_cataloged(mod, cards, ledger, closed):
    # Matching the observed card count alone never closes a provider universe.
    return mod.name in closed or mod_certified(mod, cards, ledger)

def folder_cataloged(folder, cards, ledger, closed):
    provider = PROVIDERS / folder.relative_to(PROVIDERS).parts[0]
    if folder == provider:
        return mod_cataloged(provider, cards, ledger, closed)
    these = [p for p in cards if in_tree(p, folder)]
    return provider.name in closed or bool(these and all(cataloged(p, ledger, closed) for p in these))

def observed_catalog_count(cards, ledger, closed):
    done = sum(cataloged(p, ledger, closed) for p in cards)
    return f"{done}/{len(cards)}" + (f" ({100 * done / len(cards):.1f}%)" if cards else "")

def card_states(card, ledger, closed):
    certificate = ledger["objects"].get(card.relative_to(PROVIDERS).as_posix(), {})
    rel = card.relative_to(PROVIDERS)
    scope = ledger["providers"].get(rel.parts[0], {}).get("applicable_scope", {})
    exclusion = scope.get("excluded_cards", {}).get(Path(*rel.parts[1:]).as_posix(), {})
    static = "✅ certificado" if certified(card, ledger) else "⚠️ pendente"
    if exclusion.get("state") == "HISTORICAL_ONLY":
        static = f"✅ certificado (histórico {certificate['version']})"
    elif exclusion.get("state") == "OPTIONAL_DEPENDENCY_ABSENT":
        static = "⚠️ condicional fora do escopo declarado"
    return ("✅" if cataloged(card, ledger, closed) else "⚠️",
            static,
            "✅ verificado" if certificate.get("mutating_hook") == "VERIFIED_CONTRACT" else "⚠️ não verificado",
            "✅ testado" if certificate.get("physical_qa") == "PHYSICALLY_VERIFIED" else "⚠️ não testado")

def runtime_summary(cards, ledger, field, *, universe_closed=False):
    expected = "VERIFIED_CONTRACT" if field == "mutating_hook" else "PHYSICALLY_VERIFIED"
    done = sum(ledger["objects"].get(p.relative_to(PROVIDERS).as_posix(), {}).get(field) == expected
               for p in cards)
    mark = "✅" if universe_closed and cards and done == len(cards) else "⚠️"
    return f"{mark} {done}/{len(cards)} " + ("verificados" if field == "mutating_hook" else "testados")

def validated_catalog_snapshot(dirs, mods, cards, ledger):
    # Import after this module has bootstrapped: the renderer imports the checker.
    if __package__:
        from . import generate_perk_ready_indexes as generator
    else:
        import generate_perk_ready_indexes as generator
    # Direct-script invocation can load this checker as __main__ and again under
    # its import name. Render with the active checker and selected repository.
    previous_root, previous_checker = generator.ROOT, generator.qa
    try:
        generator.ROOT = PROVIDERS
        generator.qa = sys.modules[__name__]
        alpha = generator.alphabetical_scope(mods, cards)
        # Share this fresh proof snapshot across every render. Exact comparisons
        # also protect prose, bars and scope limits without rehashing manifests.
        rendered = {folder / "INDEX.md": generator.directory_index(
            folder, dirs, cards, ledger, alphabetical=alpha) for folder in dirs}
        rendered[PROVIDERS / "INDEX.md"] = generator.global_index(
            mods, cards, ledger, alphabetical=alpha)
        return alpha, rendered
    finally:
        generator.ROOT, generator.qa = previous_root, previous_checker

def check(repo=REPO):
    global REPO, PROVIDERS, LEDGER
    previous_repo, previous_providers, previous_ledger = REPO, PROVIDERS, LEDGER
    REPO = repo
    PROVIDERS = repo / "wiki/modpack-catalog/providers"
    LEDGER = repo / "wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json"
    try:
        ledger = read_ledger(LEDGER)
        dirs, mods, cards = inventory()
        alpha, rendered = validated_catalog_snapshot(dirs, mods, cards, ledger)
        closed = {item["provider"]: item for item in alpha["completed_prefix"]}
        problems = []
        for folder in dirs:
            path = folder / "INDEX.md"
            if not path.is_file():
                problems.append("missing subfolder index: " + str(path.relative_to(repo)))
                continue
            data = path.read_text(encoding="utf8")
            if data != rendered[path]:
                problems.append("rendered index drift: " + str(path.relative_to(repo)))
            known = [p for p in cards if in_tree(p, folder)]
            done = sum(certified(p, ledger) for p in known)
            matches = PER_FOLDER.findall(data)
            if len(matches) != 1 or tuple(map(int, matches[0])) != (done, len(known)):
                problems.append("stale completion numerator/denominator: " + str(path.relative_to(repo)))
            catalog_matches = CATALOG_FOLDER.findall(data)
            catalog_done = sum(cataloged(p, ledger, closed) for p in known)
            if len(catalog_matches) != 1 or tuple(map(int, catalog_matches[0])) != (catalog_done, len(known)):
                problems.append("stale catalog numerator/denominator: " + str(path.relative_to(repo)))
            expected_catalog = "✅" if folder_cataloged(folder, cards, ledger, closed) else "⚠️"
            if CATALOG_STATE.findall(data) != [expected_catalog]:
                problems.append("wrong folder catalog status: " + str(path.relative_to(repo)))
            entries = CARD_ROW.findall(data)
            table = {link: (catalog, static, hook, physical)
                     for catalog, link, static, hook, physical in entries}
            if len(entries) != len(known) or len(table) != len(known):
                problems.append("card table population drift: " + str(path.relative_to(repo)))
            for card in known:
                rel = card.relative_to(folder).as_posix()
                expected = card_states(card, ledger, closed)
                if table.get(rel) != expected:
                    problems.append("missing/wrong card status: " + str(path.relative_to(repo)) + " => " + rel)
            for link in table:
                if not (folder / link).is_file():
                    problems.append("broken card link: " + str(path.relative_to(repo)) + " => " + link)
            children = [p for p in dirs if p.parent == folder]
            child_entries = CHILD_ROW.findall(data)
            child_rows = {name: (mark, counts, int(static))
                          for mark, counts, static, name in child_entries}
            if len(child_entries) != len(children) or len(child_rows) != len(children):
                problems.append("child-index catalog table population drift: " + str(path.relative_to(repo)))
            for child in children:
                if ("(" + child.name + "/INDEX.md)") not in data:
                    problems.append("missing child-index navigation: " + str(child.relative_to(repo)))
                selected = [p for p in cards if in_tree(p, child)]
                expected = ("✅" if folder_cataloged(child, cards, ledger, closed) else "⚠️",
                            observed_catalog_count(selected, ledger, closed),
                            sum(certified(p, ledger) for p in selected))
                if child_rows.get(child.name) != expected:
                    problems.append("wrong child-index catalog status: " + str(child.relative_to(repo)))
        root = PROVIDERS / "INDEX.md"
        if not root.is_file():
            problems.append("missing global index")
        else:
            data = root.read_text(encoding="utf8")
            if data != rendered[root]:
                problems.append("rendered index drift: " + str(root.relative_to(repo)))
            done = sum(mod_certified(mod, cards, ledger) for mod in mods)
            match = GLOBAL.findall(data)
            if len(match) != 1 or tuple(map(int, match[0])) != (done, len(mods)):
                problems.append("stale global provider numerator/denominator")
            object_pairs = GLOBAL_OBJECTS.findall(data)
            completed_objects = sum(certified(card, ledger) for card in cards)
            if len(object_pairs) != 1 or tuple(map(int, object_pairs[0])) != (
                    completed_objects, len(cards)):
                problems.append("stale global certified-object numerator/denominator")
            for pattern, expected, label in (
                    (GLOBAL_CATALOG, (sum(mod_cataloged(m, cards, ledger, closed) for m in mods), len(mods)), "provider"),
                    (GLOBAL_CATALOG_OBJECTS, (sum(cataloged(p, ledger, closed) for p in cards), len(cards)), "object")):
                matches = pattern.findall(data)
                if len(matches) != 1 or tuple(map(int, matches[0])) != expected:
                    problems.append("stale global catalog-" + label + " numerator/denominator")
            entries = PROVIDER_ROW.findall(data)
            rows = {name: (mark, counts, int(static), strict, hook, physical)
                    for mark, counts, static, strict, hook, physical, name in entries}
            if len(entries) != len(mods) or len(rows) != len(mods):
                problems.append("provider table population drift")
            for mod in mods:
                selected = [p for p in cards if in_tree(p, mod)]
                strict = mod_certified(mod, cards, ledger)
                expected = ("✅" if mod_cataloged(mod, cards, ledger, closed) else "⚠️",
                            observed_catalog_count(selected, ledger, closed),
                            sum(certified(p, ledger) for p in selected),
                            "✅" if strict else "⚠️",
                            runtime_summary(selected, ledger, "mutating_hook", universe_closed=strict),
                            runtime_summary(selected, ledger, "physical_qa", universe_closed=strict))
                if rows.get(mod.name) != expected:
                    problems.append("missing/wrong provider status: " + mod.name)
                if not (mod / "INDEX.md").is_file():
                    problems.append("missing provider file: " + mod.name)
        return {"directories": len(dirs), "providers": len(mods),
                "candidate_cards": len(cards), "certified_cards": sum(certified(p, ledger) for p in cards),
                "certified_providers": sum(mod_certified(m, cards, ledger) for m in mods),
                "cataloged_cards": sum(cataloged(p, ledger, closed) for p in cards),
                "cataloged_providers": sum(mod_cataloged(m, cards, ledger, closed) for m in mods),
                "expected_indexes": 1 + len(dirs), "problems": problems}
    finally:
        REPO, PROVIDERS, LEDGER = previous_repo, previous_providers, previous_ledger

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=REPO)
    args = p.parse_args()
    result = check(args.root)
    print(json.dumps({k: (v[:12] if k == "problems" else v) for k, v in result.items()},
                     indent=2, ensure_ascii=False))
    if result["problems"]:
        print("ERROR: index drift detected; update the affected provider/subfolder indexes before merging")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
