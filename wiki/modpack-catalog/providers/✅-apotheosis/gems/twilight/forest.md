# Forest — gema

**⚠️ Contrato técnico parcial — fonte da versão exata; lacuna funcional explicitada** · Apotheosis 8.8.0

## Identidade e proveniência

Gema condicional Twilight Forest: pode invocar Redcap de tesouro ao atacar, aciona ore magnet em ferramenta e modifica atributos de escudo/peitoral.

Registry dinâmico gems; ID `apotheosis:twilight/forest`; item/codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/twilight/forest.json), Git blob SHA-1 `2a6e74d0eaf9cecd596eeac12deb80f1a3e1c8db`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; versão declarada #030 na [modlist fixada](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1; Placebo 9.9.2. Sem releitura física do JAR. [Dossiê compartilhado](../../CORE-GEMS-8.8.0.md).

## Ativação, geração, targeting e estado

Pureza mínima `flawed`, unique=true (uma instância válida do mesmo ID por item na inserção, não limite global). Dimensão de geração: `twilightforest:twilight_forest`; pesos explicitamente definidos: summit: weight 50, quality 2; pinnacle: weight 50, quality 2. Não são probabilidades absolutas. Condição de carregamento: neoforge:mod_loaded:twilightforest. [Constraints.test(GenContext):boolean](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/Constraints.java) testa dimensões na geração; [Gem.canApplyTo/isValidIn](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/Gem.java) verifica unique, categoria e pureza na inserção, sem revalidar dimensão no despacho. SocketingRecipe/SocketHelper: slot vazio/inválido, eventos e elegibilidade; consome insumo na receita, helper copia item, componentes gem/purity/sockets/socketed_gems persistentes. Bônus só despacha com instância válida; não é novo cast.

## Parâmetros stock por pureza

| Categoria | Tipo/recurso/operação | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---|---|---|---|---|
| apotheosis:melee_weapon, apotheosis:trident, apotheosis:bow | [twilight_treasure_goblin](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/compat/twilight/TreasureGoblinBonus.java) | — | — | chance=0.005; cooldown=4800 | chance=0.0075; cooldown=4800 | chance=0.01; cooldown=4800 | chance=0.015; cooldown=4800 |
| apotheosis:shield | [multi_attribute](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MultiAttrBonus.java) / apothic_attributes:healing_received / add_multiplied_base | — | — | 0.1 | 0.2 | 0.3 | 0.45 |
| apotheosis:shield | [multi_attribute](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MultiAttrBonus.java) / minecraft:generic.attack_speed / add_multiplied_base | — | — | -0.05 | -0.1 | -0.15 | -0.25 |
| apotheosis:breaker | [twilight_ore_magnet](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/compat/twilight/OreMagnetBonus.java) | — | — | 24 | 20 | 16 | 10 |
| apotheosis:chestplate | [multi_attribute](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MultiAttrBonus.java) / apothic_attributes:armor_shred / add_multiplied_base | — | — | 0.35 | 0.5 | 0.75 | 1 |
| apotheosis:chestplate | [multi_attribute](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MultiAttrBonus.java) / apothic_attributes:armor_pierce / add_multiplied_base | — | — | -0.15 | -0.225 | -0.325 | -0.4 |
| apotheosis:chestplate | [multi_attribute](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MultiAttrBonus.java) / apothic_attributes:prot_pierce / add_multiplied_base | — | — | -0.05 | -0.125 | -0.225 | -0.2 |

— = ausência de valor no mapa, não zero; a pureza da gema é clampada ao mínimo e cada bônus testa suporte específico. Atributos são modificadores, não totais; cooldown/duração em ticks, amplifier zero-based, chances e frações em escala 0–1 quando aplicável. 

## Efeitos e cadeia causal

TreasureGoblinBonus.doPostAttack(GemInstance,LivingEntity,Entity):void verifica CD do usuário; sorteia nextFloat<=chance. Cria Redcap; attachment BONUS_LOOT_TABLES com TREASURE_GOBLIN, marcador apoth.treasure_goblin, velocidade +0.2 e vida máxima +60 (ADD_VALUE), preenche vida; até 8 tentativas de posição relativa ao alvo (x/z inteiros −5..5, y −1..1), teste noCollision, fallback posição do alvo; Glowing 96000 ticks, amp0, tenta addFreshEntity e inicia CD independentemente do retorno. AdventureTwilightCompat.doGoblins no join remove goals/targets do marcado e instala AvoidEntityGoal<Player>(6,1,1.25). OreMagnetBonus.onItemUse(GemInstance,UseOnContext):InteractionResult retorna null se bloco air; senão startUsingItem, releaseUsing(gemStack,level,player,0) do item ore_magnet, stopUsingItem, hurtAndBreak(custo) da ferramenta, retorna resultado default null. Não confirma sucesso de deslocamento antes do desgaste. MultiAttrBonus conforme dossiê. Modlist consultada não contém uma linha Twilight Forest identificável; não se presume ausente no PC.

Referências de despacho: [AdventureEvents](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) / [SocketedGems](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketedGems.java) / [GemInstance](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/GemInstance.java) / [GemBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/GemBonus.java) / [AffixHookLootModifier](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixHookLootModifier.java). As fórmulas, filtros, slots e custos compartilhados permanecem no dossiê. Custo de mana, cast, projétil novo, AOE, alcance, dano, duração e autoria próprios são N/A quando não descritos pelo ramo aplicável; não presumir mutação de outros providers.

### Loot de tesouro

[Apoth.LootTables.TREASURE_GOBLIN](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java) resolve apotheosis:entity/treasure_goblin; [loot table stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/loot_table/entity/treasure_goblin.json) (6581eb69b26a5b1373a95d43e48d9cef425f5dfa) contém pools ponderados, com poções (regeneração forte, velocidade forte, resistência ao fogo longa, cura forte, entre outras) no primeiro pool. Não são todos drops garantidos nem concedidos no spawn.

## Integração, validação e limites

Parâmetros observáveis: mapa de pureza/categoria e consumidores indicados; manter autoridade nativa, deduplicação e custos. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `NO_MUTATION` / `mutating_hook=NOT_VERIFIED` / `physical_qa=NOT_TESTED`. Reprodução: consultar revisão e blob do JSON, conferir mapa e seguir dispatch/consumidor no source fixado. Sem paridade binária, datapack ou configuração instalada confirmada.

**Pendência de nível 2:** Faltam versão/artefato Twilight Forest, consumidor OreMagnetItem (alcance, filtros, movimentação e guardas), dispatch de ataque/uso e consumidor do attachment BONUS_LOOT_TABLES. Identidade do loot stock confirmada; disponibilidade não comprovada.
