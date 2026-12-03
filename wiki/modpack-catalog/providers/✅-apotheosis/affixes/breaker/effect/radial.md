# Radial

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/effect/radial`; codec `apotheosis:radial`; tipo `basic_effect`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [radial.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/effect/radial.json) blob `9337240109f675442bc7053aec8eeb6fe566e499`. Categorias `apotheosis:breaker`, `apotheosis:shears`. Peso/qualidade stock `{"quality":5,"weight":25}`; exclusividade `[]`, filtro bilateral em geração.   Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | — | — | — | — | — |
| uncommon | 1×2 (0,1); 1×3 (0,0); 3×2 (0,1) | 1×2 (+0,+1) | 1×3 (+0,+0) | 3×2 (+0,+1) | 3×2 (+0,+1) |
| rare | 1×3 (0,0); 3×2 (0,1) | 1×3 (+0,+0) | 3×2 (+0,+1) | 3×2 (+0,+1) | 3×2 (+0,+1) |
| epic | 3×2 (0,1); 3×3 (0,0); 5×3 (0,0) | 3×2 (+0,+1) | 3×3 (+0,+0) | 5×3 (+0,+0) | 5×3 (+0,+0) |
| mythic | 3×3 (0,0); 5×3 (0,0); 5×5 (0,0) | 3×3 (+0,+0) | 5×3 (+0,+0) | 5×5 (+0,+0) | 5×5 (+0,+0) |

Dimensão x×y e offsets; dimensões não são raio.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

[AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) onBreak(BlockEvent.BreakEvent): void LOW chama RadialAffix antes de RadialBonus (gema). [RadialAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/RadialAffix.java) lê mainhand, cache por AFFIXES e primeiro RadialAffix válido; getTrueLevel escolhe índice min(n−1,trunc(lerp(L,0,n))), L≥0. [RadialUtil.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/util/RadialUtil.java) attemptRadialMining verifica modo persistente: default REQUIRE_NOT_SNEAKING, alterna REQUIRE_SNEAKING→ENABLED→DISABLED→default; [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java) attachment radial_mining_mode serializado/copyOnDeath. [RadialStatePayload.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/net/RadialStatePayload.java) handle ignora valor C2S e alterna estado do jogador do contexto, servidor sincroniza S2C. breakExtraBlocks guarda ThreadLocal por UUID contra cascata, remove após tentativa (captura Exception). tracePlayerLook usa alcance BLOCK_INTERACTION_RANGE, OUTLINE/Fluid.NONE; exige hit BLOCK, usa face desse hit e posição do evento como centro. getBrokenBlocks(Player,Direction,BlockPos,RadialData): List<BlockPos> enumera ix de ceil(−x/2) até round(x/2) exclusivo, iy análogo; adiciona offsets, troca eixo se direção horizontal do jogador X e gira plano para face vertical; exclui origem, ar, dureza −1, dureza>3×dureza da origem e ferramenta incorreta. x,y são dimensões, não raios. Cada candidato chama ServerPlayer.gameMode.destroyBlock, sem novo raycast por candidato. [ServerPlayerGameMode.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/server/level/ServerPlayerGameMode.java.patch) destroyBlock chama CommonHooks.fireBlockBreak, cancela se evento cancelado; survival usa mineBlock da ferramenta real, tenta remoção e chama playerDestroy se harvest e remoção; criativo remove sem esse desgaste/drops. [CommonHooks.java](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/src/main/java/net/neoforged/neoforge/common/CommonHooks.java) fireBlockBreak pré-cancela por canAttackBlock, restrição de modo ou GameMasterBlock sem permissão, posta evento. Proteções externas podem cancelar cada bloco. Custos/loot do host por bloco, não transação atômica do retângulo. Sem mana, cooldown, dano a entidade ou projétil próprios. Não prometer 49 drops ou segurança de região sem QA.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
