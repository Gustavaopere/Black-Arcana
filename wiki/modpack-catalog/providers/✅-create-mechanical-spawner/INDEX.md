# Índice do catálogo — Create Mechanical Spawner

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: zero identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria exata do artefato físico e fonte oficial (JAR 1.3.2-6.0.10 / CurseForge 821828/8418593) — **zero identidades mágicas provider-owned, zero spells/glyphs/rituals/mana/arcane/summon/soul/ability, zero mixins, zero player-action roots mágicos**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, zero identidades mágicas, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Create Mechanical Spawner | `modid=create_mechanical_spawner` |
| Versão física | 1.3.2-6.0.10 | JAR `create_mechanical_spawner-1.21.1-1.3.2-6.0.10.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `d9a5a2ee44238e4a90f70057ba9ec8414594fe24` | `Get-FileHash` / PR #534 |
| SHA-256 físico | `f963b0a4e450484b36ec0b5d529fa7f32527dcc60ec93261ceef5c056f0a9134` | PR #534 |
| Bytes | `1,215,649` | PR #534 |
| Source pin | CurseForge project/file `821828 / 8418593` | Publisher artifact |
| Inventário do artefato | **507 entries / 52 classes / 455 resources / 116 data paths / 97 recipe JSONs** | EXACT-1.3.2-ARTIFACT-AUDIT.md |
| Standalone spells | **0** | Archive keyword: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0 |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Provider mana/cast resource | **0** | Exact artifact audit |
| Mixins | **0** | Exact artifact audit |
| Network payloads | **0** | Exact artifact audit |
| Persistent player/world state | **0** | Exact artifact audit |
| Player-action roots mágicos | **0** | Exhaustive signature scan: 52 classes, zero provider overrides |
| Identidades mágicas provider-owned | **0** | Semantic disposition: ZERO_SEMANTIC_KINETIC_MOB_SPAWN_INFRA |
| Disposição final | `ZERO_SEMANTIC_KINETIC_MOB_SPAWN_INFRA` | +0 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `EXACT-1.3.2-ARTIFACT-AUDIT.md` — Auditoria exata do artefato físico: hashes, contagens de arquivo/classe/recurso, semantic keyword counts, activation index, recipe surface, machine settlement, KubeJS
2. `INDEX.md` — Este arquivo
3. `README.md` — Visão geral do provider: identidade física 1.3.2-6.0.10, pin exato publisher, inventário semântico exato (0 spells), 28 spawner recipes (todas EXCLUDED), frontier de autoridade
4. `SEMANTIC-SURFACE-DISPOSITION.md` — Disposição detalhada de cada superfície semântica candidate com estado semântico (todas EXCLUDED)

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/058-create-mechanical-spawner.md` → a mover para `JÁ FOI` após merge
- **Evidência exata:** PR #534 (NON-MERGE) / run `37016899558` — exact physical=publisher artifact closure
- **Branch de trabalho:** `catalog/opencode-create-mechanical-spawner-closure`
- **Base main:** `8337ad0b34f2ac5a218f03a764e509b7a43ffa4f`
- **Provider anterior (057):** Create Mechanical Companion — PR #1393 ✅ merged
- **Provider seguinte (059):** Create More Layers

---

## Checklist de fechamento

- [x] 4 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: zero spells/glyphs/rituals/mana/arcane/summon/soul/ability provider-owned
- [x] Exact artifact audit confirmado: 507 entries, 52 classes, 455 resources, 116 data paths, 97 recipe JSONs
- [x] Semantic keyword counts zerados: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0
- [x] Player-action surfaces: 52 classes escaneadas, zero provider overrides em use/useOn/useWithoutItem/releaseUsing/onUseTick/finishUsingItem/interactLivingEntity/hurtEnemy/inventoryTick/onArmorTick/onItemUseFirst
- [x] 28 spawner machine recipes (27 concreto + 1 random biome) — todas EXCLUDED (kinetic/data-driven processing)
- [x] Wither spawner recipe + custom loot — EXCLUDED (machine settlement, not ritual identity)
- [x] 28 spawn-fluid mixing recipes — EXCLUDED (input/economy preparation)
- [x] Mechanical Spawner block entity — EXCLUDED (automation infrastructure)
- [x] Loot Collector — EXCLUDED (inventory/loot infrastructure)
- [x] KubeJS spawner recipe schema — EXCLUDED (recipe scripting infrastructure)
- [x] Publisher artifact equality confirmada (PR #534 SUCCESS, SHA-1 match)
- [x] Provider INDEX.md atualizado (ordem alfabética, contagens, 100% barras, homologação 100%)
- [x] Branch `catalog/opencode-create-mechanical-spawner-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**