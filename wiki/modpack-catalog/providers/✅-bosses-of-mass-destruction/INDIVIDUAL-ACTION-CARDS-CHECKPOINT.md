# Bosses of Mass Destruction 1.3.3 — individual action-card materialization checkpoint

Status: `5/5 ROOTS INDIVIDUALLY MATERIALIZED / 5 STATIC CONTRACTS L2 CERTIFIED / 3 COUNTED_EXACT + 2 CONDITIONAL / NO NUMERATOR DELTA`

## Authority

- Black Arcana base before this tranche: `c5d978d896ab5ccf4c92880f43bad0d9fd1526cc`;
- physical JAR: `BOMD-NeoForge-1.21-1.3.3.jar`;
- mod id: `bosses_of_mass_destruction`;
- exact physical/publisher SHA-1: `446ff63afb858ad49149d24b72541739de83d38d`;
- exact artifact evidence: NON-MERGE PR #515 / run `36955037836`.

The provider's five-root denominator was already closed before this tranche. This work only materializes one durable file per action.

## Individual cards

Strict:

1. [Obsidilith Summoning](actions/obsidilith-summoning.md) — `COUNTED_EXACT`;
2. [Earthdive Wall Teleport](actions/earthdive-wall-teleport.md) — `COUNTED_EXACT`;
3. [Brimstone Structure Restoration](actions/brimstone-structure-restoration.md) — `COUNTED_EXACT`.

Conditional:

4. [Night Lich Summoning](actions/night-lich-summoning.md) — deployed Lich summon-mechanic gate unresolved;
5. [Charged Ender Pearl Teleport](actions/charged-ender-pearl-teleport.md) — normal Ancient Anima acquisition inherits the unresolved Lich gate.

The aggregate [SUPERNATURAL-ACTION-CARDS.md](actions/SUPERNATURAL-ACTION-CARDS.md) remains the compact overview. Each card now carries a `## Auditoria SHA-exata (2026-11-29)` section backed by the [level-2 contract dossier](EXACT-1.3.3-BYTECODE-ACTION-CONTRACTS.md), read with `javap -p -c -s` on the exact SHA-1 artifact; the four `StructureRepair` implementations are documented as consumers of one Brimstone Nectar root. This tranche certifies static contracts only — `NO_MUTATION`, `STATIC_TECHNICAL_CATALOG_ONLY`; no mutating hook, server-accepted effect, physical QA or full-perk homologation is asserted.

## Accounting

Before and after this tranche:

- supernatural roots: **5**;
- `COUNTED_EXACT`: **3**;
- `CONDITIONAL`: **2**;
- BOMD strict contribution: **+3**;
- global strict minimum: **1849 unchanged**.

No new action identity or reachability claim is introduced.
