# Ars Elemental 0.7.12.1 — Catálogo concluído e universo fechado

**Status:** `UNIVERSE_CLOSED=true` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `fail-closed`

Este documento é a evidência de fechamento do provider `✅-ars-elemental` no ledger `PERK-READY-CERTIFICATIONS.json` (`providers["✅-ars-elemental"]`). Ele atesta que o recorte comprovado do universo semântico estático do provider, no artefato exato abaixo, é **40 glifos + 8 rituais = 48 objetos independentes**, todos com fichas certificadas `COMPLETE_PERK_READY` e contratos técnicos estáticos SHA-exatos.

## 1. Proveniência e identidade do artefato

| Campo | Valor verificado |
|---|---|
| **Mod ID** | `ars_elemental` |
| **Versão exata** | `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21) |
| **Artefato** | `ars_elemental-1.21.1-0.7.12.1.jar`, **2.508.450 bytes** |
| **SHA-1** | `adfe386f02b4e09fa495e60f5f96374d9fdef2e0` |
| **SHA-256** | `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` |
| **Modlist física** | `C:\Users\gusta\curseforge\minecraft\Instances\Mods\minecraftinstance.json` → `installedAddons` `addonID=561470`, `installedFile.id=9716535`, `fileName=ars_elemental-1.21.1-0.7.12.1.jar`, `fileLength=2508450`, `fileDate=2026-11-20T14:21:38.467Z` |
| **Host auditado** | `ars_nouveau-1.21.1-5.14.0.jar`, SHA-256 `24cb2ec429f830428fb7d133c6240605431d3ea6dfa0a0e5dc513a0f52b22092`, 19.964.709 B |
| **Claim scope** | `STATIC_TECHNICAL_CATALOG_ONLY` |
| **Mutation** | `NO_MUTATION` |
| **Physical QA** | `NOT_TESTED` |
| **Provider universe closed** | `true` |

Não há divergência entre modlist e instalação.

## 2. Inventário certificado do universo (48 objetos)

### 2.1 Glifos (40)

Todos registrados incondicionalmente em `ArsNouveauRegistry.registerGlyphs()` (PCs 0–266, 267–270 para Carian Phalanx). O recorte inclui:

**Filtros de categoria (6)**
- `ars_elemental:aquatic_filter` (`AquaticFilter`)
- `ars_elemental:fiery_filter` (`FieryFilter`)
- `ars_elemental:aerial_filter` (`AerialFilter`)
- `ars_elemental:insect_filter` (`InsectFilter`)
- `ars_elemental:undead_filter` (`UndeadFilter`)
- `ars_elemental:summon_filter` (`SummonFilter`)

**Não-filtro (34, incluindo `EffectNullify` e `Carian Phalanx`)**
- `ars_elemental:arc_projectile` (`MethodArcProjectile`)
- `ars_elemental:homing_projectile` (`MethodHomingProjectile`)
- `ars_elemental:carian_phalanx` (`MethodCarianPhalanx`) — **registrado incondicionalmente em 0.7.11.3+**
- `ars_elemental:bubble_shield` (`EffectBubbleShield`)
- `ars_elemental:cauterize` (`EffectCauterize`)
- `ars_elemental:cavitate` (`EffectCavitate`)
- `ars_elemental:charm` (`EffectCharm`)
- `ars_elemental:conflagrate` (`EffectConflagrate`)
- `ars_elemental:conjure_terrain` (`EffectConjureTerrain`)
- `ars_elemental:geyser` (`EffectGeyser`)
- `ars_elemental:discharge` (`EffectDischarge`)
- `ars_elemental:envenom` (`EffectEnvenom`)
- `ars_elemental:life_link` (`EffectLifeLink`)
- `ars_elemental:mist` (`EffectMist`)
- `ars_elemental:nullify_defense` (`EffectNullify`)
- `ars_elemental:oxidize` (`EffectOxidize`)
- `ars_elemental:phantom_grasp` (`EffectPhantom`)
- `ars_elemental:poison_spores` (`EffectSpores`)
- `ars_elemental:propagator_arc` (`PropagatorArc`)
- `ars_elemental:propagator_homing` (`PropagatorHoming`)
- `ars_elemental:rage` (`EffectRage`)
- `ars_elemental:slip_feet` (`EffectSlipper`)
- `ars_elemental:spark` (`EffectSpark`)
- `ars_elemental:spike` (`EffectSpike`)
- `ars_elemental:summon_bee` (`EffectSummonBee`)
- `ars_elemental:summon_slime` (`EffectSummonSlime`)
- `ars_elemental:water_jet` (`EffectWaterJet`)
- `ars_elemental:watery_grave` (`EffectWaterGrave`)

### 2.2 Rituais (8)

Todos registrados incondicionalmente em `ArsNouveauRegistry.registerRituals()` (PCs 0–80). Ordem: Squirrel, Tesla, Detection, Repulsion, Attraction, Pollination, ArchwoodForest, ArchwoodForestation.

| # | ID de registry | Classe | SourceCost |
|---|---|---|---|
| 1 | `ars_elemental:ritual_squirrels` | `SquirrelRitual` | 150 |
| 2 | `ars_elemental:ritual_tesla_coil` | `TeslaRitual` | 500 |
| 3 | `ars_elemental:ritual_detection` | `DetectionRitual` | 250 |
| 4 | `ars_elemental:ritual_repulsion` | `RepulsionRitual` | 10 |
| 5 | `ars_elemental:ritual_attraction` | `AttractionRitual` | 10 |
| 6 | `ars_elemental:ritual_pollination` | `PollinationRitual` | 10 |
| 7 | `ars_elemental:ritual_archwood_forest` | `ArchwoodForestRitual` (extends `ConjureBiomeRitual`) | **50** (herdado) |
| 8 | `ars_elemental:ritual_archwood_forestation` | `ArchwoodForestationRitual` (extends `FeaturePlacementRitual`) | **0** (default `AbstractRitual`) |

### 2.3 Familiares (documentados no nível do provider, não fichas independentes)

- **Firenando** (`FirenandoHolder` → `ars_elemental:firenando_familiar`) — `onCostCalc`: redução **50%** (`currentCost -= spell.getCost() * 0.5`); `SpellCostCalcEvent` listener documentado como ponto mutador potencial apenas.
- **Wisp** (`WispHolder` → `ars_elemental:wisp_familiar`) — sem alteração.
- **Squirrel** (`SquirrelHolder` → `ars_elemental:squirrel_familiar`) — sem alteração.
- **Wraith** (`WraithHolder` → `ars_elemental:wraith_familiar`) — **novo em 0.7.12.1**; `WraithFamiliar extends FlyingFamiliarEntity implements ISpellCastListener`; predicado `instanceof WraithEntity`.

Total de holders em `registerFamiliars()`: **4**. Wraith é documentado em `FAMILIARS.md` e **não** recebe ficha própria (não é raiz semântica independente com comportamento autônomo certificado).

## 3. Âncoras de evidência SHA-exatas

| Documento | Caminho (no checkout) | Função |
|---|---|---|
| Dossiê de glifos | `wiki/modpack-catalog/providers/✅-ars-elemental/EXACT-STATIC-CONTRACTS-0.7.12.1.md` | 40 glifos, fingerprints, registro condicional, comandos |
| Dossiê de rituais | `wiki/modpack-catalog/providers/✅-ars-elemental/EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md` | 8 rituais, bytecode, host AR 5.14.0, comandos |
| Familiares | `wiki/modpack-catalog/providers/✅-ars-elemental/FAMILIARS.md` | 4 holders, Firenando 50%, Wraith novo, re-anchor note |
| Fichas individuais (40 glifos + 8 rituais) | `wiki/modpack-catalog/providers/✅-ars-elemental/glyphs/cards/*.md` + `rituals/cards/*.md` | 8 categorias canônicas, status `✅`, evidência por ficha |
| Evidência bruta (não versionada) | `scratch/ae-07121-reanchor/` | `fingerprints4.txt`, `rituals_const.txt`, 98 dumps `javap`, host AR 5.14.0 dumps |

## 4. Re-validação 0.7.11.3 → 0.7.12.1

| Componente | Status | Evidência |
|---|---|---|
| **40 glifos** | **Zero divergência** | `fingerprints4.txt`: 28 não-filtro conferem mana, tier, SHA-256 método; 6 filtros conferem string pool + campos estáticos; Carian Phalanx incondicional confirmado |
| **8 rituais** | **Zero divergência** | `rituals_const.txt`: constantes exatas de `getSourceCost()`, `getRadius()`, `tick()` parâmetros, string pools, IDs de registry conferem |
| **Firenando** | Re-ancorado | Bytecode 0.7.12.1: `onCostCalc` = `currentCost -= spell.getCost() * 0.5` → **50%** (in-book 20% é stale); `projectileGlyphs` = `new ArrayList()` em `<clinit>` |
| **Wraith** | **Novo em 0.7.12.1** | `WraithHolder` registra `ars_elemental:wraith_familiar` com predicado `instanceof WraithEntity`; `registerFamiliars()` registra 4 holders |
| **Host AR 5.14.0** | Re-ancorado | `ConjureBiomeRitual.getSourceCost()` = `bipush 50` confirmado; `AbstractRitual.getSourceCost()` = 0 confirmado |

## 5. Entrada no ledger `providers`

```json
"✅-ars-elemental": {
  "universe_closed": true,
  "evidence": "wiki/modpack-catalog/providers/✅-ars-elemental/ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md",
  "version": "0.7.12.1",
  "artifact_sha1": "adfe386f02b4e09fa495e60f5f96374d9fdef2e0",
  "artifact_sha256": "ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2",
  "artifact_size_bytes": 2508450,
  "claim_scope": "STATIC_TECHNICAL_CATALOG_ONLY",
  "object_count": 48,
  "scope_note": "Universo semântico estático comprovado: 40 glifos (6 filtros + 34 não-filtro, incluindo Carian Phalanx incondicional e EffectNullify) + 8 rituais (incl. ArchwoodForest 50, ArchwoodForestation 0 herdados do host AR 5.14.0). 4 holders de familiar (Firenando 50%, Wraith novo). Identidade instalada canônica, NO_MUTATION, QA NOT_TESTED."
}
```

## 6. Fronteiras do fechamento

- **Escopo certificado:** Contrato técnico estático de nível 2 dos 48 objetos acima, com identidade, ativação, condições, efeitos, parâmetros/fórmulas, produtores/consumidores, autoria/estado e interoperabilidade observável — tudo ancorado em bytecode SHA-exato do JAR `ars_elemental-1.21.1-0.7.12.1.jar` e do host `ars_nouveau-1.21.1-5.14.0.jar`.
- **Não certificado / fora do escopo:** Hooks mutadores (`SpellCostCalcEvent`, `SpellModifierEvent`, `SpellSchool` registration, etc.), config efetiva instalada, conteúdo de tags em datapack, receitas de aprendizado implantadas, sincronização C2S, boot em servidor, concorrência/multiplayer, QA física/Survival, implementação de entidades/efeitos downstream, herança completa do host AR, qualquer comportamento de runtime executado. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `NO_MUTATION`, `fail-closed`.
- **Denominador do recorte:** 48 objetos independentes com comportamento autônomo certificado. Familiares (4 holders) documentados no nível do provider, não contados como objetos independentes.
- **`known_rosters`:** **NÃO** recebe entrada para Ars Elemental (o ledger usa `known_rosters` para publishers de skills/perks, não para providers de mods mágicos).
- **`applicable_scope`:** **NÃO** usado para este provider (não é um publisher de perks escopado).

## 7. Próximos passos (pós-merge)

- Fichas individuais permanecem `status: COMPLETE_PERK_READY`, `provider_universe_closed: false` (por objeto); apenas a entrada `providers["✅-ars-elemental"]` tem `universe_closed: true`.
- Não homologar pontos mutadores potenciais sem contrato mutador seguro demonstrado.
- Qualquer alteração pertinente no artefato/configuração, erro demonstrado ou evidência inválida exigirá reabertura justificada (registrar justificativa e impacto).