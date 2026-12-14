# Ars Creo — Ars Nouveau ↔ Create bridge provider

## Nível 2 — 14/12/2026

**`████████████████████ 100%` · 7/7 contratos estáticos** · [Índice do provider](INDEX.md) · [Barras globais](../INDEX.md)

A [prova de escopo](EXACT-5.4.0-N2-SCOPE.md) concilia o inventário completo de 5.4.0 e os consumidores do Ars Nouveau 5.14.0, Create 6.0.10 e NeoForge 21.1.250. As sete famílias cobrem o comportamento próprio do Creo. Nenhuma cria magia nova ou concede Mastery automaticamente. Hooks mutadores e testes físicos do modpack permanecem pendentes.

## Histórico da engenharia causal — 17/10/2026

**✅ 7/7 sistemas de compatibilidade com dossiês causais source-pinned**: Starbuncle Wheel, Moving Turrets, Source on Contraptions, Moving Portals, Moving Rituals, Potion Jar Fluid Bridge e Create Display Sources. As [sete fichas em `systems/`](systems/) receberam parâmetros que afetam casting, atributos/recursos, temporização, targeting, área, owners, efeitos e limites, quando aplicáveis. [Matriz de engenharia e QA](PERK-CAUSAL-ENGINEERING-MATRIX-5.4.0.md).

**Novas observações de código relevantes para perks:** `ITurretBehavior` cobra Source antes de selecionar MethodProjectile/MethodTouch; `ContraptionCaster` reporta `CasterType.OTHER` e `expendMana` vazio. `PortalBehavior` pode zerar a distância de queda sem deslocamento ao atingir o epílogo. `RitualBehavior` tem tile mockada e não guarda todo o `tryTick` por `!isClientSide`; interação custom com mão/tablet está comentada. `PotionTank` converte unidades Ars em 2.5 mB, realiza `ceil(mB×0.4)` ao registrar fill/drain e mostra possíveis divergências entre volume reportado e adição à jar; **nenhum bug runtime foi reproduzido**, host pode limitar efeitos.

O código-fonte da versão está fixado em `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2`. A verificação de identidade do JAR e dos métodos está nas evidências do Nível 2.

Status: `PHASE 2S / SOURCE-PINNED 5.4.0 CATALOG COMPLETE / RUNTIME+PACK QA PENDING`

## Exact installed identity

- JAR: `ars_creo-1.21.1-5.4.0.jar`
- Mod id: `ars_creo`
- Runtime version: `5.4.0`
- Physical SHA-1: `22a6afd4fbe76354acc9c1ba076c89a94d120d94`
- Current modlist dependencies: Ars Nouveau `5.14.0`, Create `6.0.10` and NeoForge `21.1.250`

## Exact source checkpoint

Read-only factual audit is pinned to `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2`, commit message `5.4.0`.

The exact source declares Minecraft 1.21.1 and requires Ars Nouveau `>=5.0.0`, Create `>=6.0.9` and NeoForge `>=21`. The physical pack satisfies those declared ranges, but compatibility with the newer installed Ars/Create builds remains runtime QA.

## Classification

Ars Creo 5.4.0 is a `BRIDGE / COMPAT / INFRASTRUCTURE` provider, not a glyph provider.

Exact own registry:

- 1 block;
- 1 BlockEntityType;
- 1 block item;
- 1 creative tab;
- 2 Create Display Sources;
- 0 Ars Creo glyph/spell-part registries found.

The own block/item/BE is `ars_creo:starbuncle_wheel`.

## Material bridge surface

Seven source-pinned behavior families are cataloged:

1. Starbuncle Wheel kinetic generation;
2. moving Ars Spell Turrets;
3. Ars Source Jars as contraption Source providers;
4. moving Ars Portal Blocks;
5. moving Ars Ritual Blocks;
6. Ars Potion Jar ↔ Create potion-fluid capability;
7. Create Display Sources for Ars turrets and Source Jars.

## Authority

- Create owns contraption state, movement, kinetic/stress, Display Link and fluid transport primitives.
- Ars Nouveau owns spell grammar/resolver, Source, turrets, Portal behavior, Ritual identity/effects and Potion Jar contents.
- Ars Creo owns only the adapter behavior joining those surfaces.
- Black Arcana does not create a second Create↔Ars bridge, second Source ledger, second cast settlement or second ritual/portal execution.

Moving turret casts use Ars `SpellContext`, an Ars fake player and an Ars Creo `ContraptionCaster` whose caster type is `OTHER`; mana expenditure is manually replaced by provider Source settlement. Ownership/Mastery must therefore not be assigned to an arbitrary player by proximity or contraption ownership inference.

## Exact corrections against editorial material

The Notion dossier's eight-block/eight-BE inventory is stale for exact 5.4.0. Names such as `source_motor`, `source_gearbox`, converter/correspondent blocks and related machinery do not appear in the exact registry/tree.

The Starbuncle Wheel runtime does not search for a living Starbuncle. Its exact recipe uses a Starbuncle Charm + Create Water Wheel; runtime speed is config-driven and receives the gold-block positional bonus.

## Provenance warning

Source metadata declares `LGPLv3`, while the exact root `LICENSE` file is the Unlicense/public-domain dedication text. Phase 2S records this as `LICENSE METADATA DIVERGENCE` and does not resolve it by assumption. Source use in this phase remains read-only factual inspection; no upstream code/assets are copied or adapted.

Runtime/config/client/full-pack QA remains pending. Phase 2S does not promote any Black Arcana runtime Stage or adapter.
