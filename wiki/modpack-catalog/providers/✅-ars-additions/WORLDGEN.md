# Ars Additions 21.3.0 — Worldgen and magical structures

Status: `SOURCE-PINNED / STRUCTURE SETS+LOOT+PROCESSORS AUDITED / RUNTIME PACK-WORLDGEN QA PENDING`

Exact source pin: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`.

The exact pin contains three enabled-by-default structure families: Arcane Library, Nexus Tower and Ruined Warp Portals. All are independently guarded by Ars Additions common-config conditions.

## Arcane Library

- structure id: `ars_additions:arcane_library`;
- config default: enabled;
- random-spread spacing: **50 chunks**;
- separation: **25 chunks**;
- surface jigsaw, size 1, max distance from center 80;
- structure-level monster spawn overrides: Wilden Guardian, Wilden Stalker and Wilden Hunter, each weight 5 and count range 5–10;
- template: one large `arcane_library.nbt`.

Processor behavior source-pinned in `ProcessorDatagen`:

- Ars runes in the structure are transformed to charged, non-temporary state with the Ars fake-player UUID;
- Warp Nexus blocks are generated with `requires_source=false` and an embedded Nexus Warp Scroll;
- Source Jars receive generated source fill/state values.

Chest loot table:

- Codex Entry ×1–4;
- one pool selecting one Ars pod type (Bombegranate, Frostaya, Bastion or Mendosteen), count ×1–8.

## Nexus Tower

- structure id: `ars_additions:nexus_tower`;
- config default: enabled;
- random-spread spacing: **80 chunks**;
- separation: **20 chunks**;
- surface jigsaw, size 1, max distance from center 80;
- eight shipped tower templates: four color variants (blue, green, purple, red), each with filled and `_empty` variants.

Processor behavior includes randomized block ageing/material substitution, optional Starbuncle/Scribes-block helper state, and the same provider Warp Nexus transformation to `requires_source=false` with an embedded Nexus Warp Scroll.

Chest loot table matches the Arcane Library's Codex Entry + Ars pod pools.

## Ruined Warp Portals

Structure ids:

- `ars_additions:ruined_portal`;
- `ars_additions:ruined_portal_large`.

Config default: enabled.

Shared random-spread set:

- spacing: **40 chunks**;
- separation: **15 chunks**;
- exclusion zone: **10 chunks** from the vanilla `minecraft:ruined_portals` structure set;
- equal weight between normal and large Ars Additions variants.

Shipped NBT templates:

- small: 4 colors × normal/horizontal = 8;
- large: 4 colors × normal/horizontal = 8;
- total ruined-portal templates: 16.

Chest loot:

- one Explorer's Warp Scroll configured through the addon exploration-scroll loot function with search radius 100 and skip-existing-chunks enabled;
- Sourcestone ×4–64;
- Codex Entry ×1–4.

## Worldgen authority boundary

These structures may ship preconfigured Ars/Ars Additions block state that would not be obtainable by normal player configuration, notably free-source Warp Nexus instances and charged runes. Black Arcana must not interpret structure-placed state as permission to bypass its own world safety/resource policies.

Worldgen placement and structure location are provider/datapack authority. Black Arcana does not rewrite provider structure state or use provider structure lookup as an implicit force-load/displacement primitive.

## Inspeção direta dos 25 templates NBT — 2026-12-13

Tag `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`; raiz `src/main/resources/data/ars_additions/structure/`. Foram recuperados os 25 blobs oficiais com encoding base64, descomprimidos via DEFLATE e conferidos CRC32 e ISIZE do gzip; parse NBT big-endian consumiu integralmente cada payload. Contagem de `blocks`, palette, entidades, `nbt.LootTable` e estados relevantes pelas referências de índice na palette, sem copiar os assets. Todos têm DataVersion=3465. Não é leitura do ZIP publisher nem placement real em 1.21.1.

| Template .nbt | Git blob SHA-1 | Bytes comprimidos | Dimensões | Palette | Entradas blocks | Entradas com LootTable da família |
|---|---|---:|---|---:|---:|---:|
| arcane_library | `a2d2be7d120456e657439403e7f649a8163661c1` | 814199 | 69×40×101 | 484 | 271743 | 53 |
| nexus_tower/blue | `406d0562155585ece4bac29ce63c73225908d94e` | 53453 | 20×48×19 | 98 | 17947 | 1 |
| nexus_tower/blue_empty | `ed58aa52d8c84e14afcab982453d5ea3ec930c32` | 50942 | 20×48×19 | 63 | 17947 | 0 |
| nexus_tower/green | `97fa7df293f84bd29b9525b29a61a22fc93633ba` | 53441 | 20×48×19 | 98 | 17947 | 1 |
| nexus_tower/green_empty | `aa9cd76566ecbf037b228ee2bb4299dc0a0be20c` | 50936 | 20×48×19 | 63 | 17947 | 0 |
| nexus_tower/purple | `9c18a8e535d1e94ac9c109570c7d7cdeb9c6a0a3` | 53704 | 20×48×19 | 98 | 17947 | 1 |
| nexus_tower/purple_empty | `aa08f6c1f7fd0130b385bb9ef8b1b316c32832af` | 51229 | 20×48×19 | 63 | 17947 | 0 |
| nexus_tower/red | `84a468813ddafdc572c366b37c49da071939b8d6` | 53445 | 20×48×19 | 98 | 17947 | 1 |
| nexus_tower/red_empty | `393e37dd1c8ac869e3386d0e5be34078878a2b57` | 50937 | 20×48×19 | 63 | 17947 | 0 |
| ruined_portal/small/blue | `c5045d282cb1dc2b87940253736dc0ca100fb71f` | 2555 | 9×8×8 | 39 | 542 | 1 |
| ruined_portal/small/blue_horizontal | `997311ff94db7d0077fdad66b481829e5874ee46` | 5762 | 11×14×11 | 27 | 1628 | 1 |
| ruined_portal/small/green | `8ebf946236c19c602272317278bc2fea71dd877e` | 2551 | 9×8×8 | 39 | 542 | 1 |
| ruined_portal/small/green_horizontal | `8fe50109aa0cfc631b0270b09dff0dda6863e781` | 5762 | 11×14×11 | 27 | 1628 | 1 |
| ruined_portal/small/purple | `634b162b9a6298eec0bff0412f444161d670717f` | 2559 | 9×8×8 | 39 | 542 | 1 |
| ruined_portal/small/purple_horizontal | `8908b7c6a5f60a77dce41e96128ba6d7c8bd0a7c` | 5758 | 11×14×11 | 27 | 1628 | 1 |
| ruined_portal/small/red | `275352c277004c1fca5d3fe149547b04b344b184` | 2549 | 9×8×8 | 39 | 542 | 1 |
| ruined_portal/small/red_horizontal | `fe419dafc1112b8356e1878ecf38a5a70d616087` | 5751 | 11×14×11 | 27 | 1628 | 1 |
| ruined_portal/large/blue | `e911f74f2acfaee2fdfd509d56f5cac637fcbc22` | 13224 | 15×16×18 | 46 | 4152 | 1 |
| ruined_portal/large/blue_horizontal | `3a91c44030a682674041091da411c5774e3d1e36` | 18454 | 21×14×21 | 53 | 5733 | 1 |
| ruined_portal/large/green | `0f17e724fc745f2d74c480ef20c4eed1e6d3c0ec` | 13225 | 15×16×18 | 46 | 4152 | 1 |
| ruined_portal/large/green_horizontal | `123c892e9629603d2cf7a00b2ea117ed73658e70` | 18453 | 21×14×21 | 53 | 5733 | 1 |
| ruined_portal/large/purple | `303027a49a5dbe9a28aaadbb19fb5c1e72591e18` | 13228 | 15×16×18 | 46 | 4152 | 1 |
| ruined_portal/large/purple_horizontal | `0e24e79666b6ce27b5cd19180d89d3c9657a0245` | 18457 | 21×14×21 | 53 | 5733 | 1 |
| ruined_portal/large/red | `f5d944437c250cd50d432f921f600085ff830702` | 13213 | 15×16×18 | 46 | 4152 | 1 |
| ruined_portal/large/red_horizontal | `9d6f9f6723c09bb7bb3eb30a538c98d39b24d542` | 18449 | 21×14×21 | 53 | 5733 | 1 |

**Conclusões materiais:** Arcane Library tem 53 entradas de loot, 79 runas, 7 Source Jars comuns, 2 Ender Source Jars, 1 par de metades Nexus e 69 Magelight Lanterns. Torres preenchidas têm um loot table por template; vazias não têm, mas ambas têm um par de metades Nexus; dados das metades são anteriores à adição de waterlogged. 16/16 portais têm uma entrada de loot cada, zero entidades em entities. Dimensões/contagens são de template cru; DFU, processadores, loot efetivo, worldgen/seed e configurações do pack não foram testados. Ver fichas [Arcane Library](systems/arcane-library.md), [Nexus Tower](systems/nexus-tower.md), [Ruined Warp Portals](systems/ruined-warp-portals.md).

**Reprodução:** em checkout read-only da fonte fixada, com Python 3 e biblioteca nbtlib instalada, executar (sem arquivos do modpack local):

```python
from pathlib import Path
from collections import Counter
import subprocess, gzip, io, nbtlib
pin = "91f102a90dc058cf40e4eac5a67a881e48b856b4"
root = "src/main/resources/data/ars_additions/structure/"
paths = subprocess.check_output(["git","ls-tree","-r","--name-only",pin,root],text=True).splitlines()
paths = [p for p in paths if p.endswith(".nbt")]
assert len(paths) == 25
for p in paths:
    blob = subprocess.check_output(["git","show",f"{pin}:{p}"])
    n = nbtlib.File.parse(io.BytesIO(gzip.decompress(blob)), byteorder="big")
    pal = n["palette"]
    loot = Counter(str(b["nbt"]["LootTable"]) for b in n["blocks"] if "nbt" in b and "LootTable" in b["nbt"])
    block_ids = Counter(str(pal[int(b["state"])]["Name"]) for b in n["blocks"])
    print(p, len(blob), list(map(int,n["size"])), int(n["DataVersion"]), len(pal), len(n["blocks"]), loot, block_ids)
```

Snippet de reprodução independente; nesta sessão o parse foi executado em memória sobre os bytes recuperados pela API, não por checkout/nbtlib.

## Global loot modifiers — semântica complementar

A [lista global NeoForge](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/resources/data/neoforge/loot_modifiers/global_loot_modifiers.json) com replace=false ativa as três entradas próprias, cada qual com condição do ID de loot correspondente. Não são três casts adicionais; são componentes causais das três estruturas. O consumidor host [DungeonLootEnhancerModifier](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/api/loot/DungeonLootEnhancerModifier.java) e [DungeonLootTables](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/api/loot/DungeonLootTables.java) usam os loops de pools e tomes condicionais. Valores por família nas fichas individuais. O número de baús crus não equivale a recompensa garantida.
