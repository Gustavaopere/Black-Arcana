# Magelight Lantern

**Estado:** ⚠️ contrato source-pinned parcial; `NO_MUTATION`.

## 1. Identidade e proveniência

Família de seis blocos/BlockItems no namespace ars_additions: magelight_lantern, golden_magelight_lantern, sourcestone_magelight_lantern, polished_sourcestone_magelight_lantern, archwood_magelight_lantern, soul_magelight_lantern. Uma BlockEntityType magelight_lantern compartilhada. [Roster](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/setup/registry/names/AddonBlockNames.java) e [factory](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/setup/registry/AddonBlockRegistry.java). Ars Additions 21.3.0, Minecraft 1.21.1 NeoForge Java 21; JAR e SHA de referência: ars_additions-1.21.1-21.3.0.jar, SHA-1 ce2440b606acb20b79a42bf7c6c24d163c93241f, SHA-256 e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b. Fonte fixada Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4; sem novo hash calculado.

## 2. Ativação e causalidade

[MagelightLantern](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/common/block/MagelightLantern.java) estende LanternBlock, adiciona propriedade SconceBlock.LIGHT_LEVEL, cria [MagelightLanternTile](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/common/block/tile/MagelightLanternTile.java) que estende SconceTile. A iluminação por magia é uma cadeia de host: [EffectLight.onResolveBlock](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/common/spell/effect/EffectLight.java) verifica proteção do bloco adjacente ao hit via destroyRespectsClaim, testa ILightable no tile do bloco atingido e delega onLight; [SconceTile.onLight](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/common/block/tile/SconceTile.java) registra cor/timeline, lit=true, altera blockstate e updateBlock. Não há novo cast do addon. A mesma classe base implementa IDispellable e IWololoable; onDispel define lit=false e nível 0, setColor altera cor e atualiza bloco. Host fonte de referência 5.13.1, sem confirmação de equivalência binária desses métodos neste turno.

## 3. Efeitos

Emissão de luz real pelo blockstate, cor de partículas configurada pelo host; não apenas modelo decorativo. Tick override do addon é visual: retorna sem client ou lit, exige HANGING e emite partículas. Dispel remove iluminação. Sem dano, cura, summon ou status independente.

## 4. Parâmetros e fórmulas

SconceBlock.LIGHT_LEVEL na [fonte host](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/common/block/SconceBlock.java) é propriedade inteira level 0..15. onLight em SconceTile usa clamp(15 - quantidade de Dampen,0,15). Não confundir com ramo de criação de LightTile livre do glyph. O addon usa strength 3.5, PushReaction.DESTROY, noOcclusion e luz lida diretamente da propriedade. Partículas: 10 por tick visual, x/z no centro do bloco, yOffset 0.2 pendurada ou 0.1 apoiada + aleatório 0..0.1, velocidade y 0..0.01, cor transition((int)(gameTime*10)). Duração no fluxo onLight do SconceTile não tem timer explícito; mantém estado até mudança/dispel. Custo mana pertence ao cast do host (EffectLight default 25; não custo final de qualquer spell composto); sem débito Source/cooldown próprio no tile.

## 5. Grafo técnico

AddonBlockRegistry.registerMagelightLanterns() -> MagelightLantern() -> createBlockStateDefinition(StateDefinition.Builder) -> newBlockEntity(BlockPos,BlockState) -> MagelightLanternTile(BlockPos,BlockState). Host ITickableBlock.getTicker delega ITickable.tick; override tick() do tile substitui partículas do SconceTile, não onLight/onDispel. Consultar [ITickableBlock](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/common/block/ITickableBlock.java), [SconceTile](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/common/block/tile/SconceTile.java) e [EffectLight](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/common/spell/effect/EffectLight.java). Todas as seis variantes reutilizam a factory, sem seis contratos distintos de cast. Quatro lanternas comuns registradas separadamente têm luz fixa 15 e não usam essa classe; demais blocos decorativos devem ser classificados sem inventar mecânicas mágicas.

## 6. Autoria, estado e persistência

SconceTile salva color, lit e timeline em NBT e reconstrói timeline/particleEmitter ao carregar. O nível de luz reside no blockstate. Não há owner/caster persistente no fluxo observado; proteção é delegada ao host. Nenhum espelho de estado.

## 7. Interoperabilidade

Eixos potenciais: nível de luz por Dampen, dispel, cor e persistência; autoridade do glyph e spell settlement do Ars Nouveau, tile provider do addon. Não aplicar buffs de dano/range a tick cosmético. Não há hook seguro confirmado. Sem autorização para alterar proteção de mundo.

## 8. Validação

Fontes fixadas acima e evidência histórica de versão no README. Confirmar registro, construtor, tick, recursos e herança no JAR publisher SHA-exato; comparar SconceTile/EffectLight/SconceBlock/ITickableBlock no host 5.13.1. Nenhuma leitura binária nova ou QA física executada; mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED, runtime_dispatch=NOT_VERIFIED; sem certificado individual no ledger.

## Complemento causal — aquisição, estado e host

Sete receitas na [pasta fixada](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/generated/resources/data/ars_additions/recipe/crafting/lanterns/), todas saída ×1. Cinco shaped com padrão imi/msm/imi: 4 iron_nugget, 4 material m, 1 source_gem; m = iron_ingot (normal), gold_nugget (golden), sourcestone (sourcestone), archwood_planks (archwood) ou soul_sand (soul). Duas shapeless de conversão recíproca sourcestone/polished_sourcestone, sem ingrediente extra. Não inventar receita shaped própria da polished. `Source Gem` é item consumido no craft, não débito de Source de tile.

Host 5.13.1 [ITickable.tick(Level,BlockState,BlockPos)](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/common/block/ITickable.java) delega tick(); [GlowParticleData.createData(ParticleColor)](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/client/particle/GlowParticleData.java) usa ColorParticleTypeData, [IParticleColor.transition(int)](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/api/particle/IParticleColor.java) default retorna a própria cor; [RainbowParticleColor](https://github.com/baileyholl/Ars-Nouveau/blob/112920ff774831f204031da75b4c4e73d3765157/src/main/java/com/hollingsworth/arsnouveau/client/particle/RainbowParticleColor.java) sobrescreve transition com Color.rainbowColor(ticks), preservando tickOffset. Esses consumers são apresentação, sem novo efeito de combate. Estado de luz em NBT de worldgen: Arcane Library contém 69 lanternas level=0; Nexus Tower preenchida 27, vazia 23, ambas level=15 crus; portais grandes 6 ou 10 lanternas archwood. [WORLDGEN](../WORLDGEN.md). Não confundir level no blockstate com lit no tile, nem afirmar DFU ou emissão efetivamente observada.

Proposta de certificação delimitada: `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; sete eixos comprovados na tag/recursos oficiais e host de referência, sem alegar bytecode novo, aceitação em jogo ou config efetiva. Ledger canônico pendente. `NO_MUTATION`.
