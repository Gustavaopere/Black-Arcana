# Radial

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:breaker/effect/radial, codec apotheosis:radial. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/breaker/effect/radial.json; SHA-256 atual ac2d5858269f3b69c8ad0810ae44909eb2b9a237bf2ba3da6d0bf358cb4afb3b, histórico ac2d5858269f3b69c8ad0810ae44909eb2b9a237bf2ba3da6d0bf358cb4afb3b; JSON semanticamente igual. Definição stock: {"categories": ["apotheosis:breaker", "apotheosis:shears"], "definition": {"affix_type": "basic_effect", "exclusive_set": [], "weights": {"quality": 5.0, "weight": 25}}, "type": "apotheosis:radial", "values": {"apotheosis:epic": [{"x": 3, "xOff": 0, "y": 2, "yOff": 1}, {"x": 3, "xOff": 0, "y": 3, "yOff": 0}, {"x": 5, "xOff": 0, "y": 3, "yOff": 0}], "apotheosis:mythic": [{"x": 3, "xOff": 0, "y": 3, "yOff": 0}, {"x": 5, "xOff": 0, "y": 3, "yOff": 0}, {"x": 5, "xOff": 0, "y": 5, "yOff": 0}], "apotheosis:rare": [{"x": 1, "xOff": 0, "y": 3, "yOff": 0}, {"x": 3, "xOff": 0, "y": 2, "yOff": 1}], "apotheosis:uncommon": [{"x": 1, "xOff": 0, "y": 2, "yOff": 1}, {"x": 1, "xOff": 0, "y": 3, "yOff": 0}, {"x": 3, "xOff": 0, "y": 2, "yOff": 1}]}}.

Categorias breaker/shears; Uncommon–Mythic. Peso 25 qualidade 5, exclusão bilateral com Supermassive. Índice i=min(n-1,trunc(L*n)) para lista não vazia e L>=0; não interpola raio. Uncommon: 1x2 offset y=1, 1x3, 3x2 offset y=1; Rare: 1x3 ou 3x2 offset y=1; Epic: 3x2 offset y=1, 3x3, 5x3; Mythic: 3x3, 5x3, 5x5. Outros offsets 0. Maior stock 25 posições incluindo origem, até 24 adicionais. Mesmo BreakEvent, modo radial e filtros do Supermassive, custo/drops por bloco e proteção do host; não somar dimensões com Supermassive nem alegar que todo candidato é quebrado. Cache de dados do afixo usa AFFIXES; não garante invalidação de todo datapack. Sem mana, cooldown ou dano a entidade.

Cadeia de produtores, consumidores, filtros, persistência, custos e fronteira de autorização no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-BREAKER-ABILITY-RADIAL.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Magnitudes/definições históricas mantidas. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência, proteção de região e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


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
