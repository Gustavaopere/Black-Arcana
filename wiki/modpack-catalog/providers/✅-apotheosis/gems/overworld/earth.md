# Earth — gema

**⚠️ Contrato técnico parcial — fonte da versão exata; lacuna funcional explicitada** · Apotheosis 8.8.0

## Identidade e proveniência

Aumenta níveis efetivos de Sharpness, Protection ou Fortune já existentes, conforme a categoria equipada. Não concede esses encantamentos quando ausentes.

Registry dinâmico gems; ID `apotheosis:overworld/earth`; item/codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/overworld/earth.json), Git blob SHA-1 `f7974e9defe5f8d90662533a628e95aaf88d3c4a`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; versão declarada #030 na [modlist fixada](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1; Placebo 9.9.2. Sem releitura física do JAR. [Dossiê compartilhado](../../CORE-GEMS-8.8.0.md).

## Ativação, geração, targeting e estado

Pureza mínima `flawed`, unique=true (uma instância válida do mesmo ID por item na inserção, não limite global). Dimensão de geração: `minecraft:overworld`; pesos explicitamente definidos: frontier: weight 50, quality 2; ascent: weight 50, quality 2; summit: weight 50, quality 2; pinnacle: weight 50, quality 2. Não são probabilidades absolutas. Condição de carregamento: nenhuma no JSON stock. [Constraints.test(GenContext):boolean](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/Constraints.java) testa dimensões na geração; [Gem.canApplyTo/isValidIn](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/Gem.java) verifica unique, categoria e pureza na inserção, sem revalidar dimensão no despacho. SocketingRecipe/SocketHelper: slot vazio/inválido, eventos e elegibilidade; consome insumo na receita, helper copia item, componentes gem/purity/sockets/socketed_gems persistentes. Bônus só despacha com instância válida; não é novo cast.

## Parâmetros stock por pureza

| Categoria | Tipo/recurso/operação | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---|---|---|---|---|
| apotheosis:melee_weapon, apotheosis:trident | [enchantment](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/EnchantmentBonus.java) / minecraft:sharpness / existing | — | — | 1 | 2 | 3 | 4 |
| apotheosis:chestplate, apotheosis:leggings | [enchantment](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/EnchantmentBonus.java) / minecraft:protection / existing | — | — | 1 | 2 | 3 | 4 |
| apotheosis:breaker, apotheosis:shears | [enchantment](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/EnchantmentBonus.java) / minecraft:fortune / existing | — | — | 1 | 2 | 3 | 4 |

— = ausência de valor no mapa, não zero; a pureza da gema é clampada ao mínimo e cada bônus testa suporte específico. Atributos são modificadores, não totais; cooldown/duração em ticks, amplifier zero-based, chances e frações em escala 0–1 quando aplicável. 

## Efeitos e cadeia causal

EnchantmentBonus.getEnchantmentLevels(GemInstance,GetEnchantmentLevelEvent):void, modo EXISTING: se nível corrente n>0, solicita upgrade para n+v; se n=0, nenhuma mudança. AdventureEvents. HIGHEST não é a prioridade: o listener enchLevels é HIGH, com guarda de reentrância; gemas antes dos afixos. O mapa temporário da consulta não grava o encantamento no componente persistente. O host limita upgrade a 255 conforme a prova compartilhada de [Prosperous](../../affixes/breaker/enchantment/prosperous.md); Fortune tem fórmula dependente da loot table, não multiplicador fixo. EnchantmentHelper.getDamage e getProtectionAmount despacham os efeitos nativos por nível (espelho host pinado no dossiê).

Referências de despacho: [AdventureEvents](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) / [SocketedGems](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketedGems.java) / [GemInstance](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/GemInstance.java) / [GemBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/GemBonus.java) / [AffixHookLootModifier](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixHookLootModifier.java). As fórmulas, filtros, slots e custos compartilhados permanecem no dossiê. Custo de mana, cast, projétil novo, AOE, alcance, dano, duração e autoria próprios são N/A quando não descritos pelo ramo aplicável; não presumir mutação de outros providers.

## Integração, validação e limites

Parâmetros observáveis: mapa de pureza/categoria e consumidores indicados; manter autoridade nativa, deduplicação e custos. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `NO_MUTATION` / `mutating_hook=NOT_VERIFIED` / `physical_qa=NOT_TESTED`. Reprodução: consultar revisão e blob do JSON, conferir mapa e seguir dispatch/consumidor no source fixado. Sem paridade binária, datapack ou configuração instalada confirmada.

**Pendência de nível 2:** Faltam os recursos/consumidores específicos de Sharpness e Protection do host 1.21.1 para quantificar dano e mitigação; o nível efetivo e seus filtros estão comprovados.
