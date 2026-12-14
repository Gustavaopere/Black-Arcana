# Ars Elemental 0.7.12.1 — contratos bytecode-exatos dos oito rituais

Status: `EVIDÊNCIA SHA-EXATA / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / fail-closed`

Este dossiê é a âncora de evidência das oito fichas em [rituals/cards/INDEX.md](rituals/cards/INDEX.md). Ele registra apenas contrato técnico estático de nível 2: identidade, ativação, condições, efeitos, parâmetros, produtores/consumidores, autoria/estado e interoperabilidade observável. Não homologa hook mutador, não descreve runtime executado, não registra QA física e não copia implementação ou assets do provider (clean-room).

## 1. Proveniência e identidade do artefato

| Campo | Valor verificado |
|---|---|
| Mod ID | `ars_elemental` |
| Versão exata | `0.7.12.1` (Minecraft 1.21.1 / NeoForge / Java 21) |
| Modlist física | `C:\Users\gusta\curseforge\minecraft\Instances\Mods\minecraftinstance.json` → `installedAddons` `addonID=561470`, `installedFile.id=9716535`, `fileName=ars_elemental-1.21.1-0.7.12.1.jar`, `fileLength=2508450`, `fileDate=2026-11-20T14:21:38.467Z` |
| Artefato | `ars_elemental-1.21.1-0.7.12.1.jar`, 2.508.450 bytes |
| SHA-1 | `adfe386f02b4e09fa495e60f5f96374d9fdef2e0` |
| SHA-256 | `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` |
| Host auditado | `ars_nouveau-1.21.1-5.14.0.jar`, SHA-256 `24cb2ec429f830428fb7d133c6240605431d3ea6dfa0a0e5dc513a0f52b22092`, 19.964.709 B; herança de `AbstractRitual`, `ConjureBiomeRitual`, `FeaturePlacementRitual` e `LightningEntity` consultada nesse artefato exato |
| Divergência registrada | O dossiê anterior referenciava 0.7.11.3 / AR 5.13.5; re-validação direta do bytecode 0.7.12.1 contra o dossiê 0.7.11.3 confirma **zero divergência** nas constantes de rituais (`getSourceCost`, `getRadius`, `tick` parâmetros, string pools, IDs de registry). Host re-ancorado a AR 5.14.0: `ConjureBiomeRitual.getSourceCost()` = `bipush 50` confirmado; `AbstractRitual.getSourceCost()` default 0 confirmado. |

Comandos de reprodução (JDK `C:\Program Files\Java\jdk-21`, JAR somente leitura):

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_elemental-1.21.1-0.7.12.1.jar'
$javap = 'C:\Program Files\Java\jdk-21\bin\javap.exe'
Get-FileHash $jar -Algorithm SHA1
Get-FileHash $jar -Algorithm SHA256
& 'C:\Program Files\Java\jdk-21\bin\jar.exe' tf $jar   # inventário de classes
& $javap -classpath $jar -p -s -c -constants <classe>
```

Offsets citados nas fichas são os program counters (`pc:`) exibidos por `javap -c`. Constantes declaradas no bytecode são distinguidas de valores de config efetiva; nenhum valor de config foi lido em runtime.

## 2. Inventário do universo de rituais (recorte observado, SHA-exato)

`jar tf` no artefato acima contém exatamente oito classes em `alexthw/ars_elemental/common/rituals/` (incluindo o subpacote `forest/`) que estendem a API de ritual do host:

| # | Classe | ID de registro (`ArsElemental.prefix(ID)`) | Ficha |
|---|---|---|---|
| 1 | `alexthw.ars_elemental.common.rituals.SquirrelRitual` | `ars_elemental:ritual_squirrels` | [ritual_squirrels.md](rituals/cards/ritual_squirrels.md) |
| 2 | `alexthw.ars_elemental.common.rituals.TeslaRitual` | `ars_elemental:ritual_tesla_coil` | [ritual_tesla_coil.md](rituals/cards/ritual_tesla_coil.md) |
| 3 | `alexthw.ars_elemental.common.rituals.DetectionRitual` | `ars_elemental:ritual_detection` | [ritual_detection.md](rituals/cards/ritual_detection.md) |
| 4 | `alexthw.ars_elemental.common.rituals.RepulsionRitual` | `ars_elemental:ritual_repulsion` | [ritual_repulsion.md](rituals/cards/ritual_repulsion.md) |
| 5 | `alexthw.ars_elemental.common.rituals.AttractionRitual` | `ars_elemental:ritual_attraction` | [ritual_attraction.md](rituals/cards/ritual_attraction.md) |
| 6 | `alexthw.ars_elemental.common.rituals.PollinationRitual` | `ars_elemental:ritual_pollination` | [ritual_pollination.md](rituals/cards/ritual_pollination.md) |
| 7 | `alexthw.ars_elemental.common.rituals.forest.ArchwoodForestRitual` | `ars_elemental:ritual_archwood_forest` | [ritual_archwood_forest.md](rituals/cards/ritual_archwood_forest.md) |
| 8 | `alexthw.ars_elemental.common.rituals.forest.ArchwoodForestationRitual` | `ars_elemental:ritual_archwood_forestation` | [ritual_archwood_forestation.md](rituals/cards/ritual_archwood_forestation.md) |

`ArsNouveauRegistry.registerRituals()` (PCs 0–80) instancia e chama `registerRitual(...)` para as oito classes, em ordem: Squirrel, Tesla, Detection, Repulsion, Attraction, Pollination, ArchwoodForest, ArchwoodForestation. Não há gate condicional nesse método. Cada `getRegistryName()` lê o campo `static ID` e chama `ArsElemental.prefix(String)`.

Classes auxiliares do mesmo JAR que **não** são raízes semânticas independentes e, portanto, não recebem ficha própria: `ArchwoodVariantsRegistry`, `ArchpodFeature`, `PlaceableLightFeature`, `ConfigHandler$Common`, `ModPotions`, `mixin/RitualAwakeningMixin`. Seus comportamentos relevantes são documentados aqui e nas fichas que os consomem. `provider_universe_closed=true`: o recorte comprovado é o conjunto de oito rituais acima; o universo integral do provider (40 glifos + 8 rituais = 48 objetos) é certificado e fechado neste artefato.

## 3. Contrato por ritual

### 3.1. Attraction — `ritual_attraction`

Classe `alexthw.ars_elemental.common.rituals.AttractionRitual extends AbstractRitual`. `ID="ritual_attraction"` no `<clinit>` PCs 0–5. `getLangName()` = `Attraction` (PCs 0–2).

- **Raio:** `getRadius() = 8 + itemConsumedCount(this::canConsumeItem)` (PCs 0–13; `bipush 8` @0, `invokedynamic #11` @4, `itemConsumedCount` @9, `iadd` @12). `canConsumeItem` aceita `ItemsRegistry.EARTH_ESSENCE.asItem()` via `ItemStack.is(Item)` (PCs 0–10). Cada Earth Essence consumida soma **1** ao raio.
- **Ativação:** `tick()` (PCs 0–135) exige `Level instanceof ServerLevel` (@5–9), `gameTime % 10L == 0` (@17–27) e `tile != null` (@30–34). A busca usa `ServerLevel.getEntitiesOfClass(Entity.class, new AABB(tile.getBlockPos()).inflate((double)getRadius()), predicate)` (PCs 37–70).
- **Filtro:** `lambda$tick$0(Entity)` (PCs 0–18) retorna `!entity.getType().is(ModRegistry.ATTRACT_BLACKLIST)`. A descrição em `getLangDescription()` fala em players/bosses, mas o bytecode filtra pela tag `ATTRACT_BLACKLIST` — a tag é o contrato executado; seu conteúdo em datapack não foi verificado.
- **Movimento:** para cada entidade, se `entity != null` (@98), `getPos() != null` (@103–107) e `|getPos() - entity.pos| >= 1.0` (PCs 110–168), aplica `setDeltaMovement((getDeltaMovement() + (pos - entityPos).normalize()).scale(0.30000001192092896d))` (PCs 174–195) e `hurtMarked = true` (@198–201). Entidades com distância < 1 são ignoradas (`goto 78` @171).
- **`setNeedsSource(true)`** é chamado em @204–206: é alcançado após cada entidade com distância ≥ 1 e também pelos saltos `ifnull` @98/@107 (entidade ou pos nula). Não é cobrado por entidade; é um sinalizador de necessidade de Source para o ciclo.
- **Custo:** `getSourceCost() = 10` (`bipush 10`, PCs 0–2). Herdado de `AbstractRitual` o restante do ciclo de Source. Nenhuma persistência própria (`N/A` justificado: sem `write`/`read` override).

### 3.2. Detection — `ritual_detection`

Classe `alexthw.ars_elemental.common.rituals.DetectionRitual extends AbstractRitual`. `ID="ritual_detection"` no `<clinit>` PCs 0–5. `getName()`/`getLangName()` = `Detection`.

- **Partículas:** `tick()` PCs 8–30 chama `ParticleUtil.spawnFallingSkyEffect(...)` **antes** de qualquer gate; não é condicionado ao progresso.
- **Progresso:** `gameTime % 20L == 0` (@40–46) e `!Level.isClientSide()` (@49–55) → `incrementProgress()` (@59–60).
- **Efeito:** quando `getProgress() >= 15` (@80–86), `ServerLevel.getEntitiesOfClass(Monster.class, new AABB(tile.getBlockPos()).inflate(128.0d))` (PCs 89–112) e, para cada `LivingEntity`, `addEffect(new MobEffectInstance(MobEffects.GLOWING, 12000, 0, false, false))` (PCs 143–161; construtor `(Holder;IIZZ)V` — duração 12000 ticks = 10 min, amplificador 0, `ambient=false`, `visible=false`). Resultado de `addEffect` descartado (`pop` @164). Ao fim, `setFinished()` (@168–169).
- **Custo:** `getSourceCost() = 250` (`sipush 250`, PCs 0–3). `getCenterColor()` usa RGB `(100 + rand.nextInt(155), 50 + rand.nextInt(200), rand.nextInt(250))`.
- **Fronteira:** o AABB de 128 blocks é expandido a partir da posição do brazier, não do jogador; a duração 12000 é constante declarada, não config lida. Sem persistência própria.

### 3.3. Pollination — `ritual_pollination`

Classe `alexthw.ars_elemental.common.rituals.PollinationRitual extends AbstractRitual`. `ID="ritual_pollination"` no `<clinit>` PCs 0–5.

- **Cadência:** `getBackoff() = 60 + backoff` (PCs 0–7); `tick()` só executa quando `gameTime % (long)getBackoff() == 0` (@17–29) e `tile != null` (@32–36). `backoff` começa em 0 (`<init>` PCs 4–6), logo o primeiro período é 60 ticks; em ociosidade passa a 160 ticks.
- **Alvo:** `ServerLevel.getEntitiesOfClass(Bee.class, new AABB(tile.getBlockPos()).inflate(15.0d))` (PCs 39–65). Para cada abelha não nula (@98–100) com `beePollinateGoal.isPollinating() == true` (@103–111): acumula `successfulPollinatingTicks += 100` (PCs 132–144).
- **Flag local:** uma variável booleana acumula `!bee.hasNectar()` (PCs 114–131). Se `true` em qualquer abelha polinizando, `setNeedsSource(true)` é chamado por abelha (PCs 147–153).
- **Backoff resultante:** se a lista está vazia **e** a flag permaneceria `false`, `setBackoff(100)` (PCs 159–175); caso contrário `setBackoff(0)` (PCs 181–183).
- **Persistência:** `write` grava `CompoundTag.putInt("backoff", backoff)` (PCs 6–16) e `read` lê `getInt("backoff")` (PCs 6–16). Custo `getSourceCost() = 10` (`bipush 10`).
- **Fronteira:** a descrição fala em "nectar de abelhas errantes, não produção de mel em colmeias"; o bytecode não acessa colmeias — apenas `Bee` e seu `BeePollinateGoal`. Sem hook de modificação de velocidade da abelha, apenas o campo `successfulPollinatingTicks`.

### 3.4. Repulsion — `ritual_repulsion`

Classe `alexthw.ars_elemental.common.rituals.RepulsionRitual extends AbstractRitual`. `ID="ritual_repulsion"` no `<clinit>` PCs 0–5.

- **Augment:** `boolean hasBone = didConsumeItem(Items.BONE)` (PCs 0–7). `canConsumeItem(ItemStack)` compara `stack.getItem() == Items.BONE` (`if_acmpne`, PCs 0–15).
- **Cadência:** `getBackoff() = 20 + backoff` (PCs 0–7); `tick()` em `gameTime % getBackoff() == 0` (@25–37) e `tile != null` (@40–44). Período base 20 ticks; em ociosidade 80 ticks.
- **Alvo/filtro:** `getEntitiesOfClass(LivingEntity.class, AABB(tile).inflate(15.0d), predicate)` (PCs 47–87). Com osso, `lambda$tick$0` = `entity.getType().is(EntityTypeTags.UNDEAD)` (PCs 0–10) — sem guarda adicional de Player/Boss, divergente da descrição "won't work on player and bosses". Sem osso, `lambda$tick$1` = `!(entity instanceof Player) && !entity.getType().is(Tags.EntityTypes.BOSSES)` (PCs 0–25).
- **Efeito:** para cada entidade não nula (@124–126), `addEffect(new PosCarryMEI(ModPotions.REPEL, 200, 0, true, true, getPos()))` (PCs 129–151) — construtor `(Holder;IIZZBlockPos)`: potion, duração 200 ticks, amplificador 0, `ambient=true`, `visible=true`, posição carregada do ritual. Se `addEffect` retorna `true`, `setNeedsSource(true)` é chamado (@156–163).
- **Detalhe de implementação observado:** a variável local `accepted` é **sobrescrita** a cada iteração (`istore 4` @154), não acumulada com OR. Consequentemente `setNeedsSource` ocorre por aceitação individual, enquanto o backoff final usa apenas o último valor.
- **Backoff resultante:** se lista vazia **e** último `accepted == false`, `setBackoff(60)` (PCs 169–186); senão `setBackoff(0)` (@192–194).
- **Persistência:** `write`/`read` de `backoff` (PCs 6–16 em ambos). Custo `getSourceCost() = 10`.
- **Consumidor do efeito:** `alexthw.ars_elemental.common.mob_effects.RepelEffect.applyEffectTick` exige uma instância `PosCarryMEI`, itera `getAllOrigins()`, chama `repel(entity, origin)` quando `distance < 15` e aplica `(entity - origin).normalize().scale(0.5)` somado ao delta com `hurtMarked=true`; `shouldApplyEffectTickThisTick` retorna `true`. `RepelEffect` é registrado em `ModPotions` via `ModPotions.REPEL`. A direção "para longe da origem" é implementada no efeito, não no ritual.

### 3.5. Squirrel — `ritual_squirrels`

Classe `alexthw.ars_elemental.common.rituals.SquirrelRitual extends AbstractRitual`. `ID="ritual_squirrels"` no `<clinit>` PCs 0–5. `getLangName()` = `Fast Squirrels`.

- **Raio:** `multiplier = didConsumeItem(Items.GOLD_BLOCK) ? 2 : 1` (PCs 0–15); `AABB.inflate((double)(15 * multiplier))` (@67–85) → 15 ou 30 blocks. `canConsumeItem` aceita gold block somente se `getConsumedItems().isEmpty()` (PCs 0–27); chamadas posteriores com item não-sapling não alteram o estado já consumido.
- **Cadência:** `gameTime % (long)ConfigHandler$Common.SQUIRREL_REFRESH_RATE.get() == 0` (PCs 33–55). A config é declarada em `ConfigHandler$Common` com `defineInRange("squirrelRefreshRate", 600, 1, 2147483647)` (PCs 631–650): **default 600 ticks**, mínimo 1, máximo 2147483647. A descrição diz "every 30 seconds", mas o valor executado vem da config (600 ticks = 30 s apenas no default).
- **Alvo/efeito:** `ServerLevel.getEntitiesOfClass(Starbuncle.class, AABB(tile).inflate(15 * multiplier))` (@59–88). Para cada Starbuncle não nulo (@122–124), `addEffect(MobEffectInstance(MOVEMENT_SPEED, 2400, 1, false, false))` (PCs 127–145) e `addEffect(MobEffectInstance(JUMP, 2400, 0, false, false))` (PCs 149–167). Resultados descartados (`pop`). `setNeedsSource(true)` em @171–173.
- **Custo:** `getSourceCost() = 150` (`sipush 150`, PCs 0–3). Sem persistência própria.

### 3.6. Tesla — `ritual_tesla_coil`

Classe `alexthw.ars_elemental.common.rituals.TeslaRitual extends AbstractRitual`. `ID="ritual_tesla_coil"` no `<clinit>` PCs 0–5. `getLangName()` = `Zapping`.

- **Cadência:** `gameTime % 100L == 0` (PCs 17–27) e `tile != null` (@30–34).
- **Filtro:** `didConsumeItem(AIR_ESSENCE)` escolhe o predicado (PCs 37–60). Com Air Essence, `lambda$tick$0` retorna sempre `true` (PCs 0–1), incluindo players; sem Air Essence, `lambda$tick$1` = `!(entity instanceof Player)` (PCs 0–12). A descrição cita "11x7x11 cube" — o bytecode usa `AABB(tile).inflate(5.0d, 3.0d, 5.0d)` (PCs 64–87), coerente com 11×7×11.
- **Efeito:** para cada `LivingEntity` da lista, cria `new LightningEntity(ModEntities.LIGHTNING_ENTITY.get(), serverLevel)` (PCs 132–149), `setPos(entity.position().x/y/z)` (@151–168), `setCause((ServerPlayer)null)` (@171–174) e `ServerLevel.addFreshEntity(...)` (@177–180). O retorno booleano de `addFreshEntity` é descartado (`pop` @183); `setNeedsSource(true)` é chamado por entidade (@184–186).
- **Fronteira causal:** o ritual **não** configura `amps`, `damage`, `wetBonus` ou `setVisualOnly` em `LightningEntity`; apenas posição e causa nula. O comportamento de dano pertence a `com.hollingsworth.arsnouveau.common.entity.LightningEntity` do host (campos `amps`, `ampScalar`, `wetBonus`, `extendTimes`, método `getDamage`), não verificado além da assinatura neste lote.
- **Custo:** `getSourceCost() = 500` (`sipush 500`, PCs 0–3). Sem persistência própria.

### 3.7. Archwood Forest — `ritual_archwood_forest`

Classe `alexthw.ars_elemental.common.rituals.forest.ArchwoodForestRitual extends ConjureBiomeRitual` (host Ars Nouveau 5.14.0). `ID="ritual_archwood_forest"` no `<clinit>` PCs 0–5.

- **Construtor:** chama `super(BiomeRegistry.ARCHWOOD_FOREST)` (PCs 0–11). O host `ConjureBiomeRitual` inicializa `radius=7`, `blocksBeforeSourceNeeded=5` (PCs 4–12) e `getSourceCost() = 50` (PCs 0–2). Herdado, não redeclarado.
- **Bioma por pod:** `onStart(Player)` (PCs 0–60) chama `super.onStart`, faz stream de `getConsumedItems()` → `Item` → `BlockItem.getBlock()` → filtro `instanceof ArchfruitPod` → `findFirst()`, e `ifPresent(block -> biome = ArchwoodVariantsRegistry.getByPod(block.asItem()).biome().get())`, com fallback para `ARCHWOOD_FOREST` se o variant ou seu supplier de bioma for nulo (`lambda$onStart$2` PCs 0–46).
- **Geometria herdada:** o host soma `ItemStack.getCount()` de cada Source gem ao `radius` no `onStart` (PCs 16–68) e cria `ManhattenTracker(getPos().below(3), radius, 2, radius)` (PCs 71–89). A cada `blocksBeforeSourceNeeded` blocos colocados, `setNeedsSource(true)` (PCs 215–233).
- **Blocos próprios:** `stateForPos(BlockPos)` retorna `Blocks.GRASS_BLOCK.defaultBlockState()` se `pos.getY() == getPos().getY() - 1`, senão `Blocks.DIRT.defaultBlockState()` (PCs 0–53).
- **Persistência:** `write` grava `putString("biome", biome.location().toString())` somente se `biome != ARCHWOOD_FOREST` (PCs 0–32); `read` reconstrói via `ResourceKey.create(Registries.BIOME, ResourceLocation.parse(...))` se a chave existir (PCs 0–34).
- **Fronteira:** a conversão de bioma é operação do host/vanilla; a tabela de variantes está em `ArchwoodVariantsRegistry.init()` (5 variantes: Blazing/Bombegrante, Cascading/Frostaya, Vexing/Bastion, Flourishing/Mendosteen, Flashing/Flashing Pod). Nenhum hook mutador verificado.

### 3.8. Archwood Forestation — `ritual_archwood_forestation`

Classe `alexthw.ars_elemental.common.rituals.forest.ArchwoodForestationRitual extends FeaturePlacementRitual` (host Ars Nouveau 5.14.0). `ID = "ritual_archwood_forestation"` campo `public static final` (linha 3 do dump). `getLangName()` = `Forestation - Archwood`.

- **Serviços herdados:** `FeaturePlacementRitual` inicializa `checkRadius=7` (PCs 15–18); `onStart` soma `ItemStack.getCount()` de cada Source gem a `checkRadius` (PCs 5–60) e chama `setup()`; `canConsumeItem` aceita itens em `ItemTagProvider.SOURCE_GEM_TAG` (PCs 0–7). **Não há override de `getSourceCost()`** nem nesta classe nem no host `FeaturePlacementRitual`; `AbstractRitual.getSourceCost()` retorna `0` (PCs 0–1). Custo Source direto do ritual = **0**; o custo real de placement é o próprio sistema de features do host.
- **`addFeatures(List)` (PCs 0–281):** sempre adiciona `BonemealFeature(6.0d, 0.4d)` (PCs 0–26) e, ao final, `PlaceableLightFeature(4.0d, 0.1d)` (PCs 261–280). Se `selectedSapling` mapeia para um variant, adiciona `treeFeature`, `plantFeature` e `podFeature` daquele variant (PCs 28–89). Caso contrário, monta lista com `defaultBlockState()` de todos os saplings de `ArchwoodVariantsRegistry.getAll()` (PCs 92–153); se não vazia, adiciona `RandomTreeFeature(list, 8.0d, 0.8d)` (PCs 156–185); em seguida adiciona `plantFeature` e `podFeature` de todos os variants (PCs 186–258).
- **Augment:** `canConsumeItem(ItemStack)` (PCs 0–32) — se `ArchwoodVariantsRegistry.get(stack.getItem())` retorna um variant, grava `selectedSapling = stack.getItem()` e retorna `true`; caso contrário zera `selectedSapling` e delega ao `super` (SOURCE_GEM_TAG).
- **Persistência observada:** não há override de `write`/`read` nesta classe; `selectedSapling` **não** sobrevive a reload. `FeaturePlacementRitual.read/write` persistem `checkRadius`/índices de feature, não o sapling selecionado.
- **Auxiliares:** `PlaceableLightFeature(double,double)` usa `BlockRegistry.LIGHT_BLOCK.get()` como supplier de bloco via `Objects.requireNonNull`; `ArchpodFeature` implementa `IPlaceableFeature` com `distance/chance/cocoaStates`. Ambos são componentes, não raízes independentes.

## 4. Fronteira comum de interoperabilidade

Para os oito rituais, a autoridade de mana/Source, gramática, execução, targeting, custos, world effects e cleanup permanece em Ars Nouveau/Ars Elemental. Pontos observáveis documentados (classes, descritores, PCs, constantes, predicados e tags) **não** são hooks homologados. Não foi verificado nenhum `setNeedsSource` mutável por terceiros, API de ajuste de raio/custo, evento público ou adapter seguro. `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `provider_universe_closed=true`.

## 5. Limites e pendências

- Conteúdo das tags `ATTRACT_BLACKLIST`, `EntityTypeTags.UNDEAD`, `Tags.EntityTypes.BOSSES`, `SOURCE_GEM_TAG` em datapack efetivo: `NÃO VERIFICADO`.
- Corpo de `PosCarryMEI`, `RepelEffect.repel`, `LightningEntity.getDamage`, implementação das features do host e geração de bioma em mundo: `NÃO VERIFICADO` além dos callsites citados.
- Config efetiva de `squirrelRefreshRate`, receitas implantadas, custos modificados, sincronização C2S, boot em servidor e QA física/Survival: `NÃO TESTADO`.
- Nenhuma afirmação deste dossiê prova que um ritual foi executado, que um efeito foi aceito em jogo ou que um perk pode alterar o contrato.