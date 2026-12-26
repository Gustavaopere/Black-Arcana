"""O universo do Alex's Caves só pode constar como fechado com todas as criaturas fichadas."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROVIDER = ROOT / "wiki/modpack-catalog/providers/✅-alexs-caves-continued"


def uncarded_creatures():
    registry = json.loads((PROVIDER / "EXACT-ENTITY-REGISTRY-1.0.10.json").read_text(encoding="utf8"))
    ledger = json.loads((ROOT / "wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json").read_text(encoding="utf8"))
    return [name for name in registry["entities"]
            if f"{PROVIDER.name}/entities/{name.replace('_', '-')}.md" not in ledger["objects"]]


def assert_universe_state(case, provider):
    closed = provider.get("universe_closed")
    case.assertIs(type(closed), bool)
    case.assertFalse(closed and uncarded_creatures(), "universo fechado com criatura registrada sem ficha")
