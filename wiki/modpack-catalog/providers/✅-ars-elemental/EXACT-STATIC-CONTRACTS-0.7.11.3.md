# Ars Elemental 0.7.11.3 — dossiê de contratos estáticos SHA-exatos

Recorte documental: **12 filtros de categoria + Carian Phalanx** (13 objetos independentes) e, na Seção 5A, **12 glifos não-filtro de `arc_projectile` a `life_link`** (mais 12 objetos; 25 no total). Não é uma certificação do universo integral do provider: rituais, familiares, perks, equipamentos, worldgen e os 15 glifos não-filtro restantes permanecem fora deste lote.

## 1. Proveniência do artefato

escopo=STATIC_TECHNICAL_CATALOG_ONLY
version=0.7.11.3
artifact_sha1=7757f06e39eb976172e813ff4899411636b4943b
artifact_sha256=f2cae385ccf7f84b321537dad00c41d8c4a461b66ec240fa9c1b72c18f1adc7d
artifact_size_bytes=2383221
artifact_name=ars_elemental-1.21.1-0.7.11.3.jar
mod_id=ars_elemental
minecraft=1.21.1
loader=NeoForge
java=21
claim_scope=STATIC_TECHNICAL_CATALOG_ONLY
mutating_hook=NOT_VERIFIED
physical_qa=NOT_TESTED
mutation=NO_MUTATION
provider_universe_closed=false

A modlist física vigente declara `ars_elemental` `0.7.11.3` (CurseForge file `9716535`). O JAR instalado confere versão, mod id e hashes acima. O manifesto `META-INF/neoforge.mods.toml` declara `loaderVersion="[4,)"`, dependência `minecraft [1.21,)`, `ars_nouveau [1.21.1-5.13.1,)` e `ars_creo` opcional `[1.21.1-5.2,)`; `version="${file.jarVersion}"`, portanto a versão literária do manifesto não é por si só prova de `0.7.11.3`. O JAR físico de `ars_nouveau` presente na instância é `5.13.5`; a herança de `AbstractFilter` não foi reauditada neste lote e não é transportada como valor certificado do artefato atual.

## 2. Mudança de universo e denominador do recorte

`ArsNouveauRegistry.registerGlyphs()` contém **40** chamadas `register(AbstractSpellPart)`: 22 Effects, 3 Methods (`HomingProjectile`, `ArcProjectile`, `CarianPhalanx`), 2 Propagators, 12 filtros e `EffectNullify`. O inventário histórico `0.7.10.1` contava 39 glifos porque `MethodCarianPhalanx` estava sob `!isProduction()`.

No JAR vigente, `MethodCarianPhalanx.INSTANCE` é carregado em **offsets 144–147** sem qualquer condicional. O resíduo `FMLLoader.isProduction()` nos **offsets 240–246** é inócuo: `ifne 246` leva ao mesmo `return` da queda direta. Portanto:

- denominador anterior observado do recorte de glifos: **39**;
- denominador vigente observado: **40**;
- ID adicionado com justificativa verificável: `ars_elemental:glyph_carian_phalanx` (**+1**);
- nenhuma outra identidade é adicionada ou removida neste lote;
- os 47 arquivos de ficha herdados mais a nova ficha totalizam **48 fichas detectadas**; 25 possuem contrato estático certificado (13 no lote 1 e 12 no lote 2, Seção 5A).

As doze identidades de filtro já estavam no inventário histórico; a nova revalidação SHA-exata altera sua base probatória, não o denominador. Os 27 demais glifos e os 8 rituais continuam com evidência histórica de `0.7.10.1` e **não** são reclassificados por equivalência presumida.

## 3. Registro e formas de ID

`ArsElemental.prefix(String)` (offsets 71–77 de `ArsElemental.javap.txt`) compõe `ResourceLocation.fromNamespaceAndPath("ars_elemental", nome)`. `ElementalAbstractFilter` (`javap -v`, BootstrapMethods #0) usa a recipe `glyph_\u0001_filter`; `ElementalAbstractForm` (`javap -v`, BootstrapMethods #0) usa `glyph_\u0001`. Os nomes literais das instâncias vêm dos blocos estáticos de cada subclasse:

| Família | `INSTANCE` | `NOT_INSTANCE` | offsets do bloco estático |
|---|---|---|---|
| Aquatic | `aquatic` / `Aquatic` | `not_aquatic` / `Not Aquatic` | 0–31 |
| Fiery | `fiery` / `Fiery` | `not_fiery` / `Not Fiery` | 0–31 |
| Aerial | `aerial` / `Aerial` | `not_aerial` / `Not Aerial` | 0–31 |
| Insect | `insect` / `Insect` | `not_insect` / `Not Insect` | 0–32 |
| Undead | `undead` / `Undead` | `not_undead` / `Not Undead` | 0–31 |
| Summon | `summon` / `Summon` | `not_summon` / `Not Summon` | 0–31 |

`NOT_INSTANCE` é construído com o nome `not_*` e em seguida recebe `inverted()`, que alterna o campo booleano. `ArsNouveauRegistry.registerGlyphs()` offsets 162–231 registra as doze instâncias em pares, sempre com `invokestatic register:(AbstractSpellPart)V`, sem gate de config.

## 4. Contrato comum dos filtros

`ElementalAbstractFilter`:

- construtor offsets 0–24: ID prefixado, nome `Filter:<rotulo>`, `inverted=false`;
- `getTypeIndex()` offsets 0–5: `15`;
- `inverted()` offsets 0–16: alterna o booleano e devolve `this`;
- `shouldResolveOnBlock(...)` offsets 0–1: `false`;
- `onResolve(...)` offsets 0–21: se `!shouldAffect(...)`, executa `SpellContext.setCanceled(true)`;
- `shouldAffect(...)` offsets 0–23: `inverted != super.shouldAffect(...)`.

Predicados de `shouldResolveOnEntity` conferidos em cada subclasse:

| Família | offsets | Condição aceita |
|---|---|---|
| Aquatic | 0–34 | `LivingEntity` com `EntityTypeTags.AQUATIC` |
| Fiery | 0–48 | `LivingEntity` com `ModRegistry.FIERY` ou `fireImmune()` |
| Aerial | 0–34 | `LivingEntity` com `ModRegistry.AERIAL` |
| Insect | 0–54 | `LivingEntity` com `EntityTypeTags.ARTHROPOD` ou `ModRegistry.INSECT` |
| Undead | 0–40 | `LivingEntity` com `EntityTypeTags.UNDEAD` |
| Summon | 0–7 | entidade que implementa `ISummon` |

Tags instaladas podem divergir destes nomes; o conteúdo efetivo de datapack não foi auditado neste lote. Nenhum filtro cria custo, dano ou root cast próprio. `shouldAffect` é avaliação de targeting, não um novo cast.

## 5. Contrato de Carian Phalanx

`MethodCarianPhalanx` estende `ElementalAbstractForm`; init estático offsets 0–26 cria `INSTANCE` com `carian_phalanx`/`Carian Phalanx` e `PLAYER_PHALANX_MAP = new HashMap<>()`. `MAX_PHALANX_PER_PLAYER = 5`.

- `getDefaultManaCost()` offsets 0–3: `175`. `defaultTier()` offsets 0–3: `SpellTier.THREE`.
- `onCast`, `onCastOnBlock(BlockHitResult)`, `onCastOnBlock(UseOnContext)` e `onCastOnEntity`: `FAILURE` se `getRemainingSpell().isEmpty()`; a variante `UseOnContext` também retorna `FAILURE` quando `UseOnContext.getPlayer()` é `null` (offsets 0–20). Nos demais ramos, `summonPhalanx` ocorre apenas quando `!level.isClientSide`, seguido de `SUCCESS`.
- `summonPhalanx` offsets 0–392: `cleanupRemovedPhalanx(UUID)`; quantidade `1 + getBuffCount(AugmentSplit)`; se `existente + quantidade > 5`, remove os primeiros da lista e chama `attemptRemoval()` nos não removidos; marca os índices ocupados; cria entidades nos índices livres com `resolver.getNewResolver(childContext)`, owner, índice, `getAccMultiplier()` truncado, `getAoeMultiplier()` convertido para float, `getDurationMultiplier()` truncado, lista de ignorados de `MethodHomingProjectile.basicIgnores`, `pierceLeft` e `numSensitive`; adiciona ao mundo e ao mapa.
- `getCompatibleAugments()` offsets 0–52: Split, Accelerate, Decelerate, AOE, ExtendTime, DurationDown, Sensitive (7). As descrições de book registram Split, Accelerate, Decelerate, ExtendTime, DurationDown, Sensitive e AOE.
- `EntityCarianPhalanx`: constantes `FORMATION_DISTANCE=0.2`, `FORMATION_HEIGHT=0.8`, `FORMATION_SPREAD=1.2`, `FORMATION_ARC_DROP=0.8`, `detectionRange=12`; `checkForTargets()` offsets 0–85 consulta `LivingEntity` em AABB inflada em 12 e escolhe o mais próximo; `launchAtTarget()` offsets 0–38 marca `launched`, normaliza a direção e aplica velocidade `0.5`, chamando `MethodCarianPhalanx.onPhalanxLaunched`; `getExpirationTime()` offsets 0–12 retorna `1200 + 200*extendTimes`; `canHitEntity` exclui owner e predicados de `ignore`; `canTraversePortals()` retorna `false`; NBT grava `launched` e `extendTimes`.
- A entidade é componente técnico desta raiz semântica. Não é contada como objeto independente; dano, status e custos finais pertencem ao feitiço restante resolvido por Ars Nouveau.

## 5A. Recorte batch2 — 12 glifos não-filtro

Os doze objetos abaixo foram reauditados diretamente no mesmo artefato SHA-exato. Os IDs literais vêm dos construtores de cada instância e a forma `glyph_\u0001` vem de `ElementalAbstractForm`/`ElementalAbstractEffect` (`javap -v`, BootstrapMethods #0). Todos são registrados sem gate em `ArsNouveauRegistry.registerGlyphs()`. Os números de mana/tier abaixo são os valores literais dos bytecode locais; config efetiva instalada permanece `NÃO VERIFICADO`.

| Objeto | ID literal | Classe | registro | mana | tier | âncora material |
|---|---|---|---|---|---|---|
| Arc Projectile | `arc_projectile` | `MethodArcProjectile` | 138–141 | 10 | II | `1+Split` projéteis; `max(0.2, 1+acc/2)`; `max_lifespan=60`; `SPELL_PROJ_ARC` |
| Bubble Shield | `bubble_shield` | `EffectBubbleShield` | 6–9 | 400 | II | gate `CapabilityRegistry.getMana`; `MANA_BUBBLE`; amp 2.0; `absorption_cost=350` |
| Cauterize | `cauterize` | `EffectCauterize` | 72–75 | 80 | III | `FLARE` 3.0; cleanse `MILK`+tags; augments `Set.of()` |
| Cavitate | `cavitate` | `EffectCavitate` | 108–111 | 80 | III | exige `BubbleEntity`; `8+3*amp`; AABB `2+aoe`; `SOAKED_EFFECT` |
| Charm | `charm` | `EffectCharm` | 18–21 | 30 | II | `charm_hp_limit=150`; quatro rolagens; `ENTHRALLED`/tame; sem escola própria |
| Conflagrate | `conflagrate` | `EffectConflagrate` | 66–69 | 80 | III | exige `isOnFire`; `9+5*amp`; secundário `0.75x`; 60 ticks; BLAST 200 se `>0.9` |
| Conjure Terrain | `conjure_terrain` | `EffectConjureTerrain` | 12–15 | 20 | I (herdado) | tags `conjureable/*`; `getBuffCount(Amplify)` 0/1/2; limites 2/1; `placeBlocks` |
| Create Geyser | `geyser` | `EffectGeyser` | 90–93 | 40 | II | `EntityLavaGeyser` se `fireCheck`, senão `EntityGeyser`; `max(0,4+2*amp)` |
| Discharge | `discharge` | `EffectDischarge` | 54–57 | 40 | II | gate `SHOCKED`/`LURE` ×1.3; energia 25%/×1.1 por peça; fonte `SPARK` |
| Envenom | `envenom` | `EffectEnvenom` | 42–45 | 20 | II | muta `SpellStats.setAmpMultiplier`; `VENOM`/`POISON`; `earthCheck` |
| Homing Projectile | `homing_projectile` | `MethodHomingProjectile` | 132–135 | 75 | III | `1+Split`; `max(0.2, 0.5+acc/5)`; `max_lifespan=30`; Dampen→gravity; `basicIgnores` |
| Life Link | `life_link` | `EffectLifeLink` | 30–33 | 30 | III | `LIFE_LINK` em ambas; Sensitive inverte; `dmg_link`/`heal_link` 0.5 em `[0,1]` |

Fronteiras causais fechadas nos pontos em que o contrato poderia mudar: (a) `ConjureTerrain` usa `getBuffCount(Amplify)`, não `getAmpMultiplier()`, e `defaultTier()` vem de `AbstractSpellPart` do JAR `ars_nouveau-1.21.1-5.13.5.jar` (SHA-256 `F2CF7EA99CF4CB3DB1AA4E02C9EF3CDC8AFF6EE65EB992F7B560E99741C0B904`); (b) `Cavitate` aplica `SOAKED_EFFECT` mesmo quando o dano secundário é recusado; (c) `Discharge` usa `DamageUtil.source(level, ModRegistry.SPARK, caster)` e não debita mana própria; (d) `Geyser` é a ficha `create-geyser.md`, não uma identidade `geyser` distinta. Handlers/entidades downstream (`LIFE_LINK`, `MANA_BUBBLE`, `BLAST_EFFECT`, geysers, `GlyphEffectUtil.placeBlocks`) são consumidores citados, não objetos certificados neste lote.

## 6. Comandos reproduzíveis

```powershell
$env:JAVA_HOME='C:\Program Files\Java\jdk-21'
$jar='C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_elemental-1.21.1-0.7.11.3.jar'
Get-FileHash -LiteralPath $jar -Algorithm SHA1
Get-FileHash -LiteralPath $jar -Algorithm SHA256
(Get-Item -LiteralPath $jar).Length
jar tf $jar | Select-String 'ArsNouveauRegistry|AquaticFilter|MethodCarianPhalanx|EntityCarianPhalanx'
javap -classpath $jar -p -s -c alexthw.ars_elemental.ArsNouveauRegistry
javap -classpath $jar -p -s -c alexthw.ars_elemental.ArsElemental
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.ElementalAbstractFilter
javap -classpath $jar -p -v alexthw.ars_elemental.common.glyphs.ElementalAbstractFilter
javap -classpath $jar -p -v alexthw.ars_elemental.common.glyphs.ElementalAbstractForm
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.AquaticFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.FieryFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.AerialFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.InsectFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.UndeadFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.filters.SummonFilter
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.glyphs.MethodCarianPhalanx
javap -classpath $jar -p -s -c -constants alexthw.ars_elemental.common.entity.spells.EntityCarianPhalanx
# lote 2 — 12 glifos não-filtro (despejos em scratch/ars-elemental-27113-evidence-batch2/)
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.MethodArcProjectile
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectBubbleShield
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectCauterize
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectCavitate
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectCharm
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectConflagrate
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectConjureTerrain
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectGeyser
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectDischarge
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectEnvenom
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.MethodHomingProjectile
javap -classpath $jar -p -s -c alexthw.ars_elemental.common.glyphs.EffectLifeLink
```

Os despejos locais usados na leitura ficam em `scratch/ars-elemental-27113-evidence/` e não são versionados. Offsets acima são do `javap -c` do artefato SHA-exato indicado.

## 7. Fronteiras e pendências

`STATIC_TECHNICAL_CATALOG_ONLY`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `NO_MUTATION`, fail-closed. Config efetiva, conteúdo de tags no pack, recipes de aprendizado implantadas, C2S replay, concorrência de servidor, colisão/multiplayer, herança de `AbstractFilter` no JAR 5.13.5 e QA física permanecem `NÃO VERIFICADO` e são pendências de nível 3. A Seção 5A aplica as mesmas fronteiras aos 12 glifos não-filtro: nenhum homologa hook mutador, config efetiva ou QA física. Nenhuma afirmação do dossiê histórico `0.7.10.1` é transportada sem revalidação para o artefato atual.
