# Stoneforming

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:breaker/ability/stoneforming, codec apotheosis:stoneforming. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/breaker/ability/stoneforming.json; SHA-256 atual d112cbd543f1602050a0ec313b3bbb0d3512d2dde6cac28a203a2f9db75ad9c7, histórico d112cbd543f1602050a0ec313b3bbb0d3512d2dde6cac28a203a2f9db75ad9c7; JSON semanticamente igual. Definição stock: {"candidates": "#apotheosis:stoneforming_candidates", "categories": ["apotheosis:breaker"], "definition": {"affix_type": "ability", "exclusive_set": ["apotheosis:breaker/ability/sandforming"], "weights": {"quality": 0.1, "weight": 25}}, "type": "apotheosis:stoneforming"}.

Categoria breaker, nível independente (excluído de Malice); sem mapa de raridades. Candidatos stock #minecraft:base_stone_overworld e #c:cobblestones; exclusão bilateral com Sandforming. Shift+uso em bloco candidato diferente do alvo, servidor grava STONEFORMING_TARGET, notifica e retorna SUCCESS; cliente não altera componente. Alvo persistido e sincronizado, fallback primeiro candidato ou AIR quando vazio. Loot hook usa TOOL, exige BLOCK_STATE candidato e drop BlockItem candidato, substitui pelo alvo via transmuteCopy; preserva count e patch, não altera bloco quebrado diretamente. Sem custo adicional, mana, duração, dano, área ou cooldown próprios. Expansão de tags efetivas não reconciliada.

Cadeia de produtores, consumidores, filtros, persistência, custos e fronteira de autorização no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-BREAKER-ABILITY-RADIAL.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Magnitudes/definições históricas mantidas. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência, proteção de região e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

**Identidade:** provider apotheosis; registry dinâmico apotheosis:affix; ID `apotheosis:breaker/ability/stoneforming`; codec `apotheosis:stoneforming`; tipo `ability`. JAR Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; artefato não relido. [stoneforming.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/breaker/ability/stoneforming.json) blob `e034b59450bc04a89e6aa7650c884798aa3ab9b5`. Categorias `apotheosis:breaker`. Peso/qualidade stock `{"quality":0.1,"weight":25}`; exclusividade `["apotheosis:breaker/ability/sandforming"]`, filtro bilateral em geração.   Raridades ausentes no mapa são inelegíveis quando este existe.

## Parâmetros e escalonamento

Sem mapa de raridades nem escala por nível; canApplyTo exige categoria; isLevelIndependent=true. Disponibilidade real depende das regras de geração.

Nível normal [0,1), persistido [0,2]; fórmula StepFunction e critérios de geração no [dossiê comum de atributos](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md). Tabelas calculadas da fonte, não execução do JAR. Estado AFFIXES/RARITY do item; configuração/datapack podem alterar comportamento.

## Ativação, efeitos e cadeia causal

[ItemStackMixin.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mixin/ItemStackMixin.java) apoth_useItemOnBlockPost no RETURN não consumido e evento não cancelado: gemas antes do primeiro resultado não nulo. [StoneformingAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/StoneformingAffix.java) onItemUse(AffixInstance,UseOnContext): InteractionResult lê bloco clicado; candidato diferente do alvo e jogador agachado → servidor grava STONEFORMING_TARGET, mensagem, SUCCESS; senão null. [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java) stoneforming_target persistente por registry de bloco e sincronizado. getTarget(AffixInstance): Block valida no HolderSet, ausente/inválido usa primeiro candidato ou AIR se vazio. [stoneforming_candidates.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/apotheosis/tags/block/stoneforming_candidates.json) replace=false: #minecraft:base_stone_overworld, #c:cobblestones. Ordem/expansão efetiva depende de datapack. [global_loot_modifiers.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/neoforge/loot_modifiers/global_loot_modifiers.json) inclui apotheosis:affix_hook, tipo code_hook registrado em Apoth. [AffixHookLootModifier.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixHookLootModifier.java) doApply(ObjectArrayList<ItemStack>,LootContext): ObjectArrayList<ItemStack> usa TOOL se presente, senão arma de DIRECT_ATTACKING_ENTITY se não nula, gemas antes de afixos. modifyLoot exige BLOCK_STATE candidato; apenas BlockItem cujo bloco também candidato vira stack.transmuteCopy(target). [ItemStack.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/item/ItemStack.java) withItem/copyComponentsToNewStack (mapping terceiro) preserva count e patch de componentes, stack vazia vira EMPTY. Não duplica quantidade por si, altera loot já produzido, não bloco diretamente. Sem dano, projétil, mana, cooldown ou custo extra explícito; ferramenta real conserva regras de quebra. Não equiparar a Silk Touch/Fortune.

## Integração e validação

Perks devem conservar autoridade do host/provider, sem segunda liquidação de efeito, atributo ou loot. Escopo estático do source; sem paridade de JAR ou configuração física. [Dossiê reproduzível](../../../BREAKER-AFFIXES-8.8.0.md). `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência da fonte, não identidade compilada); `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
