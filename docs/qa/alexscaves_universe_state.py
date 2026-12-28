import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def _provider_dir():
    base = ROOT / "wiki" / "modpack-catalog" / "providers"
    # prefer known names (real checkmark or mojibake)
    for name in ["\u2705-alexs-caves-continued", "\u00e2\u0153\u2026-alexs-caves-continued"]:
        p = base / name
        if p.exists():
            return p
    for p in base.iterdir():
        if p.is_dir() and p.name.endswith("alexs-caves-continued"):
            return p
    return base / "?-alexs-caves-continued"

PROVIDER = _provider_dir()


def uncarded_creatures():
    registry = json.loads((PROVIDER / "EXACT-ENTITY-REGISTRY-1.0.10.json").read_text(encoding="utf8"))
    ledger = json.loads((ROOT / "wiki" / "modpack-catalog" / "meta" / "PERK-READY-CERTIFICATIONS.json").read_text(encoding="utf8"))
    missing = []
    for name in registry["entities"]:
        # accept actual filename form (underscore, matching registry key) or legacy hyphen form
        k1 = f"{PROVIDER.name}/entities/{name}.md"
        k2 = f"{PROVIDER.name}/entities/{name.replace('_', '-')}.md"
        if k1 not in ledger["objects"] and k2 not in ledger["objects"]:
            missing.append(name)
    return missing


def assert_universe_state(case, provider):
    closed = provider.get("universe_closed")
    case.assertIs(type(closed), bool)
    case.assertFalse(closed and uncarded_creatures(), "universo fechado com criatura registrada sem ficha")