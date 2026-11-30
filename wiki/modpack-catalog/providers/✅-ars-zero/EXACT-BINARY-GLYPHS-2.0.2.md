# Ars Zero 2.0.2 — 22 registros binários / 18 glyphs próprios

**Prova `COUNTED_EXACT` de registry estático:** 22 inscrições `GlyphRegistry.registerSpell` diretas, 18 identidades próprias únicas e 4 variantes copied/optional. O inventário de release anterior documentava 12 das 18 raízes; foram encontrados **6 IDs adicionais**. Delta semântico estrito **+6**, mínimos atualizados **1857 global / 1855 escopo** (anteriores 1851 / 1849). Campanha física: **14/39 comprovados, 25/39 pendentes**.

## Evidência binária independente

- Artefato oficial [CurseForge file 8703997](https://www.curseforge.com/minecraft/mc-mods/ars-zero/files/8703997): `ars_zero-1.21.1-2.0.2.jar` NeoForge/Minecraft 1.21.1, **6774561 bytes**, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, igual ao fingerprint físico do sibling.
- [Auditoria Java 21 #38343776242](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343776242) **SUCCESS**, [discovery #38343636260](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343636260) e [discovery inicial #38343528559](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38343528559). O runner conferiu o SHA, ZIP, 22 classes concretas, mod ID, 22 sufixos, identidade completa por `ArsZero.prefix`, sequência exata de 22 campos e ausência de branch no registrador.
- Cadeia comprovada: `ArsZero` chama `ModGlyphs.registerGlyphs()`, que chama `com.hollingsworth.arsnouveau.api.registry.GlyphRegistry.registerSpell` **22 vezes**.
- Os quatro augments de compatibilidade copied do Adams Ars Plus são descritos como **disabled by default** pelos próprios textos do bytecode; a **configuração efetivamente carregada** no pack não foi testada.

## Inventário 22/22

| # | ResourceLocation | Classe no JAR | Contagem |
|---:|---|---|---|
| 1 | `ars_zero:temporal_context_form` | `com.github.ars_zero.common.glyph.TemporalContextForm` | base |
| 2 | `ars_zero:near_form` | `com.github.ars_zero.common.glyph.NearForm` | base |
| 3 | `ars_zero:conjure_voxel_effect` | `com.github.ars_zero.common.glyph.ConjureVoxelEffect` | base |
| 4 | `ars_zero:conjure_arcane_shield_effect` | `com.github.ars_zero.common.glyph.ConjureArcaneShieldEffect` | base |
| 5 | `ars_zero:select_effect` | `com.github.ars_zero.common.glyph.SelectEffect` | base |
| 6 | `ars_zero:anchor_effect` | `com.github.ars_zero.common.glyph.AnchorEffect` | base |
| 7 | `ars_zero:sustain_effect` | `com.github.ars_zero.common.glyph.SustainEffect` | NEW |
| 8 | `ars_zero:push_effect` | `com.github.ars_zero.common.glyph.PushEffect` | base |
| 9 | `ars_zero:effect_beam` | `com.github.ars_zero.common.glyph.EffectBeam` | base |
| 10 | `ars_zero:zero_gravity_effect` | `com.github.ars_zero.common.glyph.ZeroGravityEffect` | base |
| 11 | `ars_zero:effect_convergence` | `com.github.ars_zero.common.glyph.convergence.EffectConvergence` | base |
| 12 | `ars_zero:effect_geometrize` | `com.github.ars_zero.common.glyph.geometrize.EffectGeometrize` | base |
| 13 | `ars_zero:discard_effect` | `com.github.ars_zero.common.glyph.DiscardEffect` | NEW |
| 14 | `ars_zero:augment_hollow` | `com.github.ars_zero.common.glyph.augment.AugmentHollow` | NEW |
| 15 | `ars_zero:augment_sphere` | `com.github.ars_zero.common.glyph.augment.AugmentSphere` | NEW |
| 16 | `ars_zero:augment_cube` | `com.github.ars_zero.common.glyph.augment.AugmentCube` | NEW |
| 17 | `ars_zero:augment_flatten` | `com.github.ars_zero.common.glyph.augment.AugmentFlatten` | NEW |
| 18 | `ars_zero:effect_conjure_blight` | `com.github.ars_zero.common.glyph.EffectConjureBlight` | base |
| 19 | `ars_zero:augment_aoe_two` | `com.github.ars_zero.common.glyph.augment.AugmentAOETwo` | COPIED |
| 20 | `ars_zero:augment_aoe_three` | `com.github.ars_zero.common.glyph.augment.AugmentAOEThree` | COPIED |
| 21 | `ars_zero:augment_amplify_two` | `com.github.ars_zero.common.glyph.augment.AugmentAmplifyTwo` | COPIED |
| 22 | `ars_zero:augment_amplify_three` | `com.github.ars_zero.common.glyph.augment.AugmentAmplifyThree` | COPIED |

**As seis novas raízes** são [Sustain](glyphs/sustain.md) (`sustain_effect`), [Discard](glyphs/discard.md) (`discard_effect`), [Hollow](glyphs/hollow.md) (`augment_hollow`), [Sphere](glyphs/sphere.md) (`augment_sphere`), [Cube](glyphs/cube.md) (`augment_cube`) e [Flatten](glyphs/flatten.md) (`augment_flatten`). É uma correção do catálogo semântico **12 → 18**, não uma adição de 22 objetos novos.

As quatro compat copied são `augment_aoe_two`, `augment_aoe_three`, `augment_amplify_two` e `augment_amplify_three`: são registradas estaticamente, mas seu papel de compatibilidade e a habilitação condicional impedem contá-las como novas capacidades próprias. Entidades, staffs, equipamentos, efeitos auxiliares e classes presentes porém não inscritas no método também não entram nessa contagem.

## Limites e arquitetura

**⚠️ PENDING:** gameplay real, config efetiva, Source/mana settlement, fusão de cast, Beam por hit, Convergence, conversão de geometria, segurança de Blight/claims, aquisição de glyphs em Survival, cliente, multiplayer e alterações de dimensão. Stage 06.05 não é promovida. A prova diz respeito a registry/ID/bytecode, não a funcionamento runtime.

Ars Nouveau/Ars Zero retêm mana, Source e spell execution do provider. Black Arcana mantém casting, hazards, Arcane Danger e `WorldEffectPolicy` próprios, sem duplicar casts, cobranças ou efeitos. RPG Skill Tree permanece sibling de progressão/Mastery/perks/gates somente por contrato real.

**Clean-room:** extração factual de identificadores e pontos de registro para interoperabilidade, sem importar código, assets ou bytecode do provider.

## Contratos estáticos locais 2.0.2 — bytecode SHA-exato

Dezoito fichas do inventário `COUNTED_EXACT` receberam contrato técnico estático certificado contra o artefato físico instalado, sem reabrir o dossiê histórico source-pinned e sem alterar denominadores de identidade. **Novas identidades: +0.** As 18 raízes já constavam das 22 inscrições; as quatro variantes copied/optional continuam fora do recorte de capacidade própria. O host usado no bytecode é `ars_nouveau-1.21.1-5.13.5.jar`; a modlist vigente declara 5.13.1, divergência registrada, sem escolha silenciosa de versão.

**Artefato:** `ars_zero-1.21.1-2.0.2.jar`, 6.774.561 bytes, SHA-1 `ac9b6e6f7a2bd403ee7cdc16023509fde7c4e1d0`, SHA-256 `4682b08eb150672666d82370baa8c64a9e543989b5af6f5c164834e02fcf741c`. Comandos reproduzíveis, executados somente-leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_zero-1.21.1-2.0.2.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
jar tf $jar
javap -classpath $jar -p -s -c com.github.ars_zero.common.glyph.TemporalContextForm
javap -classpath $jar -p -s -c com.github.ars_zero.common.glyph.augment.AugmentHollow
```

As fichas `glyphs/*.md` agora contêm a seção ``## Contrato vigente 2.0.2 (`SHA_EXACT_BINARY_BEHAVIOR`)`` com oito campos: identidade/proveniência, ativação/causalidade, efeitos, parâmetros/fórmulas, grafo técnico, autoria/estado, interoperabilidade e validação/pendências. Cada afirmação material cita classe, método/descritor e offsets do `javap -c` do JAR instalado; valores de config efetiva não são tratados como constantes de bytecode.

| ID | Ficha | Contrato estático observado |
|---|---|---|
| `ars_zero:temporal_context_form` | [ficha](glyphs/temporal-context-form.md) | redirecionamento dependente de `SpellPhase.TICK`/`END` via `WrappedSpellResolver.extractPhase`; mana 0, augments vazios |
| `ars_zero:near_form` | [ficha](glyphs/near-form.md) | `1.0 + 0.5*ampMultiplier`; `BlockHitResult` sintético com `miss=false` (`iconst_0` 80); Amplify/Dampen |
| `ars_zero:conjure_voxel_effect` | [ficha](glyphs/conjure-voxel.md) | mana 5, tier ONE, MANIPULATION; duração `(mult>0?mult:1)*1200`; Split≤3, Amplify≤2, sete efeitos seguintes |
| `ars_zero:conjure_arcane_shield_effect` | [ficha](glyphs/conjure-arcane-shield.md) | mana 50, tier TWO; duração base `1200.0d`; cap por `AABB.inflate(256.0d)`; Split≤3, AOE≤1 |
| `ars_zero:select_effect` | [ficha](glyphs/select.md) | mana 0; AOE/Pierce/Sensitive; filtros de claim, imutabilidade e pistão; centro com `+0.5d` por eixo |
| `ars_zero:anchor_effect` | [ficha](glyphs/anchor.md) | mana 0, tier TWO; gates de config/permissão/immutability/`blocksMotion`; override de custo Extract=0 |
| `ars_zero:sustain_effect` | [ficha](glyphs/sustain.md) | mana 0, tier TWO; exige `ILifespanExtendable`; ExtendTime; descrição de +1 tick é texto do provider |
| `ars_zero:push_effect` | [ficha](glyphs/push.md) | mana 25, tier ONE, ELEMENTAL_AIR; força `1.5 + 0.5*amp`; Randomize `10.0d` por nível; Extract≤1 |
| `ars_zero:effect_beam` | [ficha](glyphs/beam.md) | mana 50, tier THREE; defaults de dano `0.5f` quando config ausente; seis augments, Amplify≤10 |
| `ars_zero:zero_gravity_effect` | [ficha](glyphs/remove-gravity.md) | mana 35, tier TWO; `round((mult>0?mult:1)*1200)`; ExtendTime/DurationDown; hit de bloco apenas loga |
| `ars_zero:effect_convergence` | [ficha](glyphs/convergence.md) | mana 200, tier THREE; Explosion/Conjure Water; tag `ars_zero:turret_pos`; augments vazios no bytecode |
| `ars_zero:effect_geometrize` | [ficha](glyphs/geometrize.md) | mana 100, tier THREE, ELEMENTAL_EARTH; Conjure Terrain/Break; Hollow/Sphere/Cube/Flatten limitados a 1 |
| `ars_zero:discard_effect` | [ficha](glyphs/discard.md) | mana 5, tier TWO; só não-vivos; blacklist padrão `minecraft:tnt`; augments vazios |
| `ars_zero:augment_hollow` | [ficha](glyphs/hollow.md) | mana 10, tier THREE; `FillMode.HOLLOW`; consumido por Geometrize, limite 1 |
| `ars_zero:augment_sphere` | [ficha](glyphs/sphere.md) | mana 15, tier THREE; `BaseShape.SPHERE`; limite 1 |
| `ars_zero:augment_cube` | [ficha](glyphs/cube.md) | mana 0, tier THREE; `BaseShape.CUBE` (padrão declarado); limite 1 |
| `ars_zero:augment_flatten` | [ficha](glyphs/flatten.md) | mana 5, tier THREE; `ProjectionMode.FLATTENED`; limite 1 |
| `ars_zero:effect_conjure_blight` | [ficha](glyphs/conjure-blight.md) | mana 100, tier THREE, NECROMANCY; AOE/Pierce/Sensitive, Sensitive≤1; gates de claim e `canPlaceLiquid` |

A segunda leitura crítica corrigiu o rascunho antes da publicação: `miss=false` em NearForm (o `iconst_0` do construtor), offsets dos métodos herdados do host e conversão `DoubleValue.get()`→`float` nos dois defaults de dano de Beam. Os quatro augments de geometria foram confirmados diretamente nos construtores/`getFillMode`/`getShape`/`getProjectionMode`, não apenas por descrição.

**Limites dos certificados:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Config efetiva, manifests instalados, recipes, entidades executoras, networking, custo debitado, multiplayer e QA físico permanecem `NÃO VERIFICADO`. Nenhum machote mutador, hook de runtime, adapter, bridge ou implementação de perk foi homologado.

## Determinação de divergência Ars Nouveau 5.13.1 / 5.13.5 (29/11/2026)

A modlist vigente declara `ars_nouveau-1.21.1-5.13.1.jar` (SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`); o JAR fisicamente instalado no caminho autorizado é `ars_nouveau-1.21.1-5.13.5.jar`, 19.874.860 bytes, SHA-1 `cdc946c63e1eb676f0e29e4640335c0ce68d7de3`. A defasagem é documental da modlist, não escolha silenciosa de versão. A investigação causal em `scratch/ars-nouveau-divergence/ANALYSIS.md` comparou os três membros herdados usados por estas fichas — `AbstractSpellPart.defaultTier()`, `getSchools()` e `addAugmentCostOverrides(Map)` — entre o source pinado 5.13.1 e o bytecode 5.13.5: todos são idênticos nos pontos relevantes. Nenhum dos 18 contratos sofreu alteração material; **0 reaberturas**, denominadores inalterados. A certificação continua ancorada no JAR físico instalado; a source 5.13.1 serviu somente para demonstrar não-materialidade, nunca para certificar valor do JAR ausente. Config efetiva e custo debitado seguem `NÃO VERIFICADO`.
