# Supermassive

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:breaker/ability/supermassive, codec apotheosis:radial. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/breaker/ability/supermassive.json; SHA-256 atual 1012f5c50d34b5239d208a28dd88bf5363b3e7758d96372aaa8f9242179aa28b, histórico 1012f5c50d34b5239d208a28dd88bf5363b3e7758d96372aaa8f9242179aa28b; JSON semanticamente igual. Definição stock: {"categories": ["apotheosis:breaker"], "definition": {"affix_type": "ability", "exclusive_set": ["apotheosis:breaker/effect/radial"], "weights": {"pinnacle": {"quality": 0.75, "weight": 20}}}, "type": "apotheosis:radial", "values": {"apotheosis:mythic": [{"x": 7, "xOff": 0, "y": 7, "yOff": 0}]}}.

Mythic; peso stock Pinnacle 20, qualidade .75; exclusivo bilateralmente com Radial. Dados x=7,y=7,xOff=0,yOff=0 constantes para qualquer nível válido. Retângulo 49 posições incluindo origem, até 48 candidatas adicionais, não raio de 7 blocos nem cubo 7³. Usa mão principal, evento BreakEvent LOW e estado radial do jogador, seleção por categoria/raridade, raycast com alcance vivo BLOCK_INTERACTION_RANGE e face do hit; centro é posição do evento. Filtra ar, origem, dureza -1, dureza superior a 3 vezes a origem e ferramenta incorreta. Cada posição usa destroyBlock do ServerPlayer com evento e custo/loot nativo por bloco, sem raycast adicional por candidato, sem transação atômica nem garantia de 49 drops. Cliente possui rota de previsão, servidor é autoridade. Sem mana, cooldown, projétil ou dano a entidade.

Cadeia de produtores, consumidores, filtros, persistência, custos e fronteira de autorização no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-BREAKER-ABILITY-RADIAL.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Magnitudes/definições históricas mantidas. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência, proteção de região e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/ability/supermassive`; codec `apotheosis:radial`; tipo `ability`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [supermassive.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/ability/supermassive.json) blob `45919d595e4254a8e66d34673f8351251ed98686`. Categorias `apotheosis:breaker`. Peso/qualidade stock `{"pinnacle":{"quality":0.75,"weight":20}}`; exclusividade `["apotheosis:breaker/effect/radial"]`, filtro bilateral em geração.   Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | — | — | — | — | — |
| uncommon | — | — | — | — | — |
| rare | — | — | — | — | — |
| epic | — | — | — | — | — |
| mythic | 7×7 (0,0) | 7×7 (+0,+0) | 7×7 (+0,+0) | 7×7 (+0,+0) | 7×7 (+0,+0) |

Dimensão x×y e offsets; dimensões não são raio.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

[AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) onBreak(BlockEvent.BreakEvent): void LOW chama RadialAffix antes de RadialBonus (gema). [RadialAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/RadialAffix.java) lê mainhand, cache por AFFIXES e primeiro RadialAffix válido; getTrueLevel escolhe índice min(n−1,trunc(lerp(L,0,n))), L≥0. [RadialUtil.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/util/RadialUtil.java) attemptRadialMining verifica modo persistente: default REQUIRE_NOT_SNEAKING, alterna REQUIRE_SNEAKING→ENABLED→DISABLED→default; [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java) attachment radial_mining_mode serializado/copyOnDeath. [RadialStatePayload.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/net/RadialStatePayload.java) handle ignora valor C2S e alterna estado do jogador do contexto, servidor sincroniza S2C. breakExtraBlocks guarda ThreadLocal por UUID contra cascata, remove após tentativa (captura Exception). tracePlayerLook usa alcance BLOCK_INTERACTION_RANGE, OUTLINE/Fluid.NONE; exige hit BLOCK, usa face desse hit e posição do evento como centro. getBrokenBlocks(Player,Direction,BlockPos,RadialData): List<BlockPos> enumera ix de ceil(−x/2) até round(x/2) exclusivo, iy análogo; adiciona offsets, troca eixo se direção horizontal do jogador X e gira plano para face vertical; exclui origem, ar, dureza −1, dureza>3×dureza da origem e ferramenta incorreta. x,y são dimensões, não raios. Cada candidato chama ServerPlayer.gameMode.destroyBlock, sem novo raycast por candidato. [ServerPlayerGameMode.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/server/level/ServerPlayerGameMode.java.patch) destroyBlock chama CommonHooks.fireBlockBreak, cancela se evento cancelado; survival usa mineBlock da ferramenta real, tenta remoção e chama playerDestroy se harvest e remoção; criativo remove sem esse desgaste/drops. [CommonHooks.java](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/src/main/java/net/neoforged/neoforge/common/CommonHooks.java) fireBlockBreak pré-cancela por canAttackBlock, restrição de modo ou GameMasterBlock sem permissão, posta evento. Proteções externas podem cancelar cada bloco. Custos/loot do host por bloco, não transação atômica do retângulo. Sem mana, cooldown, dano a entidade ou projétil próprios. Não prometer 49 drops ou segurança de região sem QA.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
