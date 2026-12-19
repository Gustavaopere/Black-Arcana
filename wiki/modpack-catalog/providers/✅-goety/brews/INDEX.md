# Índice do catálogo — Goety / Brews

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ⚠️ conclusão do escopo ainda não comprovada para 3.2.3; recorte observado: efeitos de brew registrados em `BrewEffects` (JAR `goety-3.2.3.jar`).

**Fichas catalogadas (somente fichas detectadas): 41/41.**

**Barra das fichas catalogadas:** `▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ 100%` (41 de 41 fichas do recorte brew-effects do artefato 3.2.3 auditado)

**Limite da prova do catálogo:** apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider continua não verificado; contagens observadas não encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 41/41.**

**Barra dos contratos técnicos estáticos:** `▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ 100%` (41 de 41 fichas com contrato técnico estático documentado e evidência reproduzível; hooks mutadores e QA física permanecem fail-closed)

**Limite da homologação:** os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico. `mutating_hook=NOT_VERIFIED` e `physical_qa=NOT_TESTED` para todas as fichas deste recorte.

**Contratos desta subpasta:** ⚠️ contratos técnicos estáticos documentados com evidência reproduzível (bytecode `javap` + decompilação Vineflower do JAR 3.2.3); física não testada em jogo.

**Fichas catalogadas (41):**

Efeitos de entidade (subclasses de `BrewEffect`, pacote `...effects.brew`):

- [AgingBrewEffect.md](AgingBrewEffect.md) — `effect.goety.aging`; instantâneo e linger; remove status baby de `Mob`s; custo de alma 100; NEUTRAL, cor 5329233.
- [BatsBrewEffect.md](BatsBrewEffect.md) — conjura morcegos ao redor do alvo; custo 50; capacity default `BatsCapacity`.
- [BeesBrewEffect.md](BeesBrewEffect.md) — instantâneo e linger; conjura abelhas hostis ao redor do alvo; custo 50; HARMFUL, cor 16701032.
- [BlindJumpBrewEffect.md](BlindJumpBrewEffect.md) — efeito de entidade; custo/capacity via `BrewConfig`.
- [BrewColorBrewEffect.md](BrewColorBrewEffect.md) — efeito utilitário de cor de brew; custo/capacity via `BrewConfig`.
- [CombustBlockEffect.md](CombustBlockEffect.md) — efeito híbrido entidade/bloco; incendeia alvo/área; custo via `BrewConfig.CombustCost`.
- [DroughtBlockEffect.md](DroughtBlockEffect.md) — seca fluidos em área; custo default 25 (`DroughtCost`).
- [ExplodeBlockEffect.md](ExplodeBlockEffect.md) — explosão no ponto de impacto; custo via `BrewConfig`.
- [ExtinguishBlockEffect.md](ExtinguishBlockEffect.md) — apaga fogo em área; custo via `BrewConfig`.
- [FertilityBrewEffect.md](FertilityBrewEffect.md) — acelera crescimento/criação de animais; custo via `BrewConfig`.
- [FlayingBrewEffect.md](FlayingBrewEffect.md) — efeito de entidade; custo/capacity via `BrewConfig`.
- [GrowCaveVinesBlockEffect.md](GrowCaveVinesBlockEffect.md) — cresce cave vines; custo default 25 (`CaveVinesCost`).
- [LaunchBrewEffect.md](LaunchBrewEffect.md) — lança alvo para cima; custo via `BrewConfig`.
- [LoveBrewEffect.md](LoveBrewEffect.md) — faz mobs entrarem em "love mode"; custo via `BrewConfig`.
- [PotionBrewEffect.md](PotionBrewEffect.md) — aplica potion effect vanilla/portado; custo via `BrewConfig`.
- [PurifyBrewEffect.md](PurifyBrewEffect.md) — remove efeitos nocivos do alvo; custo via `BrewConfig`.
- [RaiseDeadBrewEffect.md](RaiseDeadBrewEffect.md) — `effect.goety.raise_dead`; instantâneo e linger; invoca `ZOMBIE_SERVANT`/`SKELETON_SERVANT` aleatório + extras probabilísticos (amplifier×0.5 h==1 / ×0.25 h>1), raio `4 + pAreaOfEffect`; `setLimitedLife(MobUtil.getSummonLifespan(level) * (amplifier+1))`, gated por `RitualRequirements.canSummon`; custo 50/capacity 2; BENEFICIAL, cor 2036769.
- [SaturationBrewEffect.md](SaturationBrewEffect.md) — saturação de fome do alvo; custo via `BrewConfig`.
- [ShearBrewEffect.md](ShearBrewEffect.md) — tosquia mobs (lã etc.); custo via `BrewConfig`.
- [SlimyBrewEffect.md](SlimyBrewEffect.md) — `effect.goety.slimy`; instantâneo e linger; invoca `SLIME_SERVANT` `setSize(1, true)` com `1 + amplifier` extras, mesmo raio/lifetime/gate de RaiseDead; custo 50/capacity 2; BENEFICIAL, cor 7715172.
- [StripBrewEffect.md](StripBrewEffect.md) — remove strip de blocos (bark etc.); custo via `BrewConfig`.
- [ThornTrapBrewEffect.md](ThornTrapBrewEffect.md) — cria armadilha de espinhos; custo via `BrewConfig`.
- [TransposeBrewEffect.md](TransposeBrewEffect.md) — troca posição com alvo; custo via `BrewConfig`.
- [WebbedBrewEffect.md](WebbedBrewEffect.md) — aplica teias no alvo; custo via `BrewConfig`.

Efeitos de bloco (pacote `...effects.brew.block`):

- [ChopTreeBlockEffect.md](ChopTreeBlockEffect.md) — `chop_tree`; derruba árvores acima do impacto com ferramenta por amplifier (STONE/IRON/DIAMOND/NETHERITE_AXE); ingrediente `Items.STONE_AXE` (linha 316); NEUTRAL, cor 6967847.
- [CorrosionBlockEffect.md](CorrosionBlockEffect.md) — corrói blocos metálicos em área; custo via `BrewConfig`.
- [FloodBlockEffect.md](FloodBlockEffect.md) — `flood`; inunda área com água; ingrediente `Items.WET_SPONGE` (linha 324); custo via `BrewConfig.FloodCost`.
- [FreezeBlockEffect.md](FreezeBlockEffect.md) — `freeze`; congela superfícies/água, dano `freeze()` de `amplifier + 5.0F` a `FREEZE_HURTS_EXTRA_TYPES`; ingrediente `Items.PACKED_ICE` (linha 325).
- [GrowBlockEffect.md](GrowBlockEffect.md) — `grow`; cresce vegetação com bonemeal; ingrediente `Items.BONE_MEAL` (linha 326).
- [GrowCactusBlockEffect.md](GrowCactusBlockEffect.md) — `grow_cactus`; cresce cactos acima do impacto; ingrediente `Items.CACTUS` (linha 327).
- [GrowTreeBlockEffect.md](GrowTreeBlockEffect.md) — `grow_tree`; presente no artefato porém **NÃO registrado** em `BrewEffects.initialize()` — documentado como código-morto/não registrado.
- [HarvestBlockEffect.md](HarvestBlockEffect.md) — `harvest`; colheita com hoe por amplifier; ingrediente `Items.WOODEN_HOE` (linha 329).
- [InfestBlockEffect.md](InfestBlockEffect.md) — `infest`; infesta blocos com silverfish; ingrediente `blockItem` do loop `BuiltInRegistries.ITEM` (linha 378), não `Blocks.STONE`.
- [LeafShellBlockEffect.md](LeafShellBlockEffect.md) — `leaf_shell`; cria casca de folhas; ingrediente `Items.PEONY` (linha 331).
- [MossifyBlockEffect.md](MossifyBlockEffect.md) — `mossify`; converte cobblestone/stone-brick em variantes mossy; senão `CaveFeatures.MOSS_PATCH_BONEMEAL` se `MOSS_REPLACEABLE`/`MOSS_BLOCK` com ar acima; ingrediente `Items.MOSS_BLOCK` (linha 333).
- [PartLavaBlockEffect.md](PartLavaBlockEffect.md) — `part_lava`; particiona lava (`FluidTags.LAVA`) em esfera `pAreaOfEffect + 5` substituindo por `ModBlocks.PART_LIQUID` + `PartLiquidBlockEntity.setStats(blockState, 0, pDuration)`; duration = `MathHelper.secondsToTicks(30)`; ingrediente `Items.CAULDRON` (linha 334).
- [PartWaterBlockEffect.md](PartWaterBlockEffect.md) — `part_water`; análogo ao PartLava para `FluidTags.WATER`; ingrediente `Items.BUCKET` (linha 335).
- [PruningBlockEffect.md](PruningBlockEffect.md) — `pruning`; remove folhas/teias: `amplifier > 0` → dropa item (se `RULE_DOBLOCKDROPS`) e seta AIR, senão `destroyBlock(pos, true, source)`; alvos `LeavesBlock`/tag `LEAVES`/`WebBlock` em cubo `+2`; custo default 10 (linhas 257–258); ingrediente `Items.STONE_HOE` (linha 359).
- [PulverizeBlockEffect.md](PulverizeBlockEffect.md) — `pulverize`; destrói blocos via `PulverizeSpell().pulverize` em esfera `pAreaOfEffect + 3`; constructor com capacityExtra 2; custo default 25 (linha 252); ingrediente `Items.IRON_BLOCK` (linha 336); NEUTRAL, cor 12248627.
- [SnowBlockEffect.md](SnowBlockEffect.md) — `snow`; cresce camadas de neve (chance `0.1 + amplifier/10.0F`), dano `freeze()` de `amplifier + 1.0F` (não +5.0F) a `FREEZE_HURTS_EXTRA_TYPES`; esfera `pAreaOfEffect + 2`; `canLinger()=true`; custo default 25 (linha 263); ingrediente `Items.AIR` implícito default (linha 366); cor 16777215.
- [SweetBerriedEffect.md](SweetBerriedEffect.md) — `sweet_thorns`; planta `SWEET_BERRY_BUSH` com `AGE = pAmplifier` onde ar/substituível acima de suporte sólido com `canSurvive`; esfera `pAreaOfEffect + 2`; HARMFUL, cor 2646592; custo default 25 (linha 267); ingrediente `Items.AIR` implícito default (linha 368).

*Recorte observado do artefato 3.2.3 (SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`): 41 classes de efeito de brew/efeito de bloco materializadas como fichas individuais. `GrowTreeBlockEffect` existe no artefato mas não é registrado — ficha documenta código-morto. Demais superfícies do provider (focuses 123, rituais 238 não-Focus, servants, systems) permanecem sob seus próprios recortes/índices e não fazem parte deste denominador.*

## Critério do ✅

**Contratos desta subpasta:** documentados com evidência reproduzível (`Get-FileHash`, `jar tf`, `javap -p -s`, decompilação Vineflower de apoio) para o JAR 3.2.3; física não testada.

**Catálogo:** fichas cobertas por fechamento validado de fonte/artefato no manifesto alfabético, ou por certificado técnico individual. O ✅ de uma subpasta cobre apenas seu recorte; o provider exige prova de escopo fechado.

**Contrato estático:** somente fichas individualmente auditadas no manifesto [PERK-READY-CERTIFICATIONS.json](../../../meta/PERK-READY-CERTIFICATIONS.json) recebem ✅ nessa coluna, exigindo identidade, comportamento, parâmetros, targeting, custos, boundary de integração e validação documentados. Hook inseguro ou desconhecido nunca é presumido. Hooks e QA exigem seus próprios estados verificados no certificado, sem promoção a partir do catálogo.

Arquivos técnicos de apoio e inventários agregados continuam relevantes, mas não são contabilizados como objetos concluídos. O algoritmo deve ser revisado por provider antes de declarar universo fechado.
