# Festive

## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/festive; tipo apotheosis:festive; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [festive.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/festive.json); blob Git SHA-1 `1b36340a24ee5254f91d4988c3f775516b311d80`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

[AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) drops(LivingDropsEvent) LOW exige source.getEntity Player, consulta main hand atual, streamAffixes. [FestiveAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/FestiveAffix.java) rejeita vítima Player ou apoth.no_pinata, lista vazia e instância inválida, nextFloat < chance. Snapshot dos drops; para cada ItemEntity original elegível cria rolls cópias de stack (20 extras, 21 incluindo original), não nova rolagem de loot. Exclui stack marcada ou tag apotheosis:cannot_be_duplicated ([cannot_be_duplicated.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/apotheosis/tags/item/cannot_be_duplicated.json): occultism:soul_shattered opcional, replace false). Reposiciona todos drops na vítima, velocidades x/z [-0.3,0.3), y [0.3,0.6); som/partículas sem dano. deathMark(LivingDeathEvent) LOW marca equipamento e capability ItemHandler.ENTITY modifiable de não Player sem opt-out. [ItemStackMixin.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mixin/ItemStackMixin.java) marcador boolean em memória propagado por copy; limpeza LOWEST receiveCanceled no drops. Não é componente persistido; opt-out persistent data. Cancelamento/listeners podem mudar drops finais. Sem cooldown, mana, dano ou projétil próprio.

## Parâmetros por raridade

Chance / cópias extras por drop elegível.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"chance":{"min":0.02,"max":0.05,"step":0.005},"rolls":20} | 2%/20 | 3.5%/20 | 5%/20 | 8%/20 |
| mythic | {"chance":{"min":0.03,"max":0.06,"step":0.005},"rolls":20} | 3%/20 | 4.5%/20 | 6%/20 | 9%/20 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../MELEE-EFFECT-AFFIXES-8.8.0.md).
