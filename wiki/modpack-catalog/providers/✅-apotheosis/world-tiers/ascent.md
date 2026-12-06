# Ascent — World Tier

**⚠️ Contrato parcial — consumidor externo de max_eterna pendente**

## Identidade e proveniência

Apotheosis 8.8.0, modid apotheosis; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. JAR `Apotheosis-1.21.1-8.8.0.jar`, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, [modlist física declarada #030](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Fonte fixada `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. Sem nova leitura física ou equivalência binária comprovada. Valor serializado `ascent`, ordinal 2 do enum [WorldTier](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/WorldTier.java). Não é dimension ID, raridade nem feitiço. Advancement `apotheosis:progression/ascent` ([JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/advancement/progression/ascent.json), blob `26e724ad658852390b53417dca8e17e14b97f349`); parent `apotheosis:progression/frontier`.

## Ativação, targeting, custos e estado

Equipar itens com raridade Uncommon, Rare, Epic ou Mythic em head, chest, legs, feet e hand; matar entidade cujo persistentData contém Invader.BOSS_KEY (apoth.boss). Cada critério tem grupo próprio; progressos podem acumular em eventos distintos. A verificação de desbloqueio usa WorldTier.isUnlocked(Player,WorldTier):boolean, que consulta o progresso concluído da advancement, não mera existência do recurso. O jogador seleciona o tier via payload com validação no servidor; mudança manual é configurável. Comando de permissão 2 tem caminho administrativo distinto. Desbloquear não ativa automaticamente. A mudança persiste o tier no jogador; remove os ajustes PLAYERS do antigo e aplica os do novo, sem acumular perfis anteriores por design. Retorno antecipado se o tier é o mesmo e tutorial inativo. A cadeia, guardas e regras de spawn estão no [dossiê compartilhado](../WORLD-TIERS-8.8.0.md).

Custos de mana, cooldown de cast, projétil, AOE e distância de spell: N/A, trata-se de seleção de perfil, não execução de uma magia. Os requisitos de progressão acima são gates, não consumo de itens. O alcance de contexto de spawn não é alcance de combate. Receptores: player e mobs elegíveis, conforme o momento e o dispatcher, não todo o mundo simultaneamente.

## Componentes de ajuste stock

| ID (apotheosis:) | Target | Sort | Atributo / tipo | Operação | Valor | Blob Git SHA-1 |
|---|---|---:|---|---|---:|---|
| [ascent/armor](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/ascent/armor.json) | monsters | 100 | `minecraft:generic.armor` | add_value | 8 | `4909122430ca95b59c9ef0b62f8c13e4fc111a66` |
| [ascent/armor_pierce](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/ascent/armor_pierce.json) | monsters | 200 | `apothic_attributes:armor_pierce` | add_value | 5 | `b46de5adc0e24157dc9e61fd3900adf95383cc04` |
| [ascent/experience](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/ascent/experience.json) | players | 100 | `apothic_attributes:experience_gained` | add_multiplied_total | 0.55 | `d3cbfbb160ede5bcd999d11e73862d7544e225a6` |
| [ascent/luck](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/ascent/luck.json) | players | 200 | `minecraft:generic.luck` | add_multiplied_total | 0.3 | `9f97a28ae6e0d8f02c3a27e94b0765725eadf3f4` |
| [ascent/max_eterna](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/ascent/max_eterna.json) | players | 90 | `apothic_enchanting:max_eterna` | add_value | -40 | `39819830d884c812c3df3f5783d50099dedca87a` |

O JSON max_eterna carrega condicionalmente a presença de apothic_enchanting; aplica um ADD_VALUE negativo ao atributo, não um custo de mana. A liquidação final na mesa depende do consumidor do Apothic Enchanting 1.6.2 e de outros modificadores; não congelar valor absoluto de Eterna sem prova dessa fronteira. Experience multiplica o XP de bloco/mob em AttributeEvents, com cast para int; Luck multiplica o atributo agregado, portanto base zero permanece zero sem outros componentes. Armadura e penetração são modificadores de atributos usados pela mitigação normal, não dano adicional direto. Ver fórmulas e referências do [dossiê](../WORLD-TIERS-8.8.0.md) e [contratos de armadura](../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Pesos de raridade

| Raridade | Peso base | Quality |
|---|---:|---:|
| [common](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/common.json) | 100 | 0 |
| [uncommon](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/uncommon.json) | 300 | 0 |
| [rare](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/rare.json) | 500 | 2.5 |
| [epic](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/epic.json) | 100 | 5 |
| [mythic](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/mythic.json) | 0 | 0 |

Pesos stock, não chances universais. A fórmula de TieredWeights é max(0, weight + Math.round(luck*quality)); filtros/pools e fallback de seleção podem alterar disponibilidade. Em sorteio de todos os cinco com luck=0 e sem filtro/fallback a soma dos pesos é 1000. Esses números não garantem a raridade de todo loot; objetos de outros registries possuem seus próprios pesos.

## Interoperabilidade e validação

Pontos observáveis: WorldTier.getTier/isUnlocked, map de pesos, seleção de TierAugmentRegistry e consumidores de atributos/attachments. Não autorizar mudança externa de tier, bypass de advancement, reroll global de mobs, nem duplicar modificadores. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`; hook `NOT_VERIFIED`; QA física `NOT_TESTED`. Reproduzir consultando enum, JSON de advancement, os 5 JSONs de ajuste listados, recursos de raridade e callsites com hashes no dossiê. Pendência material: localizar o consumidor de max_eterna na versão/artefato Apothic Enchanting 1.6.2 para fechar a restrição de Eterna, sem presumir valores finais.
