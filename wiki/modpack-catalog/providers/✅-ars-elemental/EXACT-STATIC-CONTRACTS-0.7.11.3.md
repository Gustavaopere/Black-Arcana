# Ars Elemental 0.7.11.3 — dossiê de contratos estáticos SHA-exatos

Recorte documental: **12 filtros de categoria + Carian Phalanx** (13 objetos independentes). Não é uma certificação do universo integral do provider: rituais, familiares, perks, equipamentos, worldgen e os 27 glifos não-filtro restantes permanecem fora deste lote.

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
- os 47 arquivos de ficha herdados mais a nova ficha totalizam **48 fichas detectadas**; 13 possuem contrato estático certificado neste PR.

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
```

Os despejos locais usados na leitura ficam em `scratch/ars-elemental-27113-evidence/` e não são versionados. Offsets acima são do `javap -c` do artefato SHA-exato indicado.

## 7. Fronteiras e pendências

`STATIC_TECHNICAL_CATALOG_ONLY`. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `NO_MUTATION`, fail-closed. Config efetiva, conteúdo de tags no pack, recipes de aprendizado implantadas, C2S replay, concorrência de servidor, colisão/multiplayer, herança de `AbstractFilter` no JAR 5.13.5 e QA física permanecem `NÃO VERIFICADO` e são pendências de nível 3. Nenhuma afirmação do dossiê histórico `0.7.10.1` é transportada sem revalidação para o artefato atual.
