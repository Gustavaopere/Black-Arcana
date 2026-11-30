# Ars Additions 21.3.0 — Stateful systems

Status: `SOURCE-PINNED / MATERIAL SYSTEM SURFACES AUDITED / 11/11 SHA-EXACT STATIC CONTRACTS / RUNTIME+PACK QA PENDING`

Exact source pin: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`.

This directory tracks provider-owned systems whose behavior cannot be represented accurately as a single spell page.

## Audited surfaces

- [Warp Index and Warp Nexus](warp-and-nexus.md)
- [Ender Source](ender-source.md)
- [Source Spawner](source-spawner.md)
- [Handy Haversack](handy-haversack.md)
- [Memory Crystal](memory-crystal.md)
- [Advanced Dominion Wand](advanced-dominion-wand.md)
- [XP Jar](xp-jar.md)
- [Spellweave](spellweave.md)
- [Enchanting Wixie](enchanting-wixie.md)
- [Bulk Scribing](bulk-scribing.md)
- [Locate Structure recipe system](structure-locator.md)
- [Local weather infrastructure](local-weather-infrastructure.md) — registered plumbing but dormant in the audited production path, therefore not counted as active magic.

## Cross-provider boundary

Ars Additions is not a second Black Arcana runtime. These systems retain provider-native state, Source accounting, inventories, network validation, world references and persistence. Black Arcana may only observe/integrate through a verified exact-version seam and must not duplicate provider settlement or infer authority from item names, particles or client presentation.

Runtime/config/client/full-pack acceptance remains separate from source catalog completion.

Certificação estática adicional (2026-11-29): os **11/11** objetos `systems/` possuem contrato técnico estático SHA-exato sobre o mesmo JAR físico `21.3.0`. Três objetos de persistência — [Ender Source](ender-source.md), [Handy Haversack](handy-haversack.md) e [XP Jar](xp-jar.md) — usam o dossiê [EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md); os oito restantes — Advanced Dominion Wand, Bulk Scribing, Enchanting Wixie, Local Weather Infrastructure, Memory Crystal, Spellweave, Structure Locator e Warp Index/Stabilized/Nexus — usam o dossiê [EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md). A elevação preserva o conteúdo source-pinned como fonte histórica; não reabre certificações válidas nem altera o denominador do índice. O ✅ cobre somente contrato estático: nenhum hook mutador, QA físico, config efetiva, runtime ou universo integral do provider foi verificado.
