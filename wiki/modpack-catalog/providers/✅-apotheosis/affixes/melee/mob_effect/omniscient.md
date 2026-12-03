# Omniscient

## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/mob_effect/omniscient; tipo apotheosis:mob_effect; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: Pinnacle peso 20, quality 0.75; exclusivo apotheosis:melee/mob_effect/sophisticated.
- [omniscient.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/mob_effect/omniscient.json); blob Git SHA-1 `a7dcc95bf8db7dbabb33eee20911c6511416d572`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

Efeito apothic_attributes:knowledge; target attack_self; stack_on_reapply=true; stacking_limit=8. Sem RNG de ativação adicional no MobEffectAffix; condicionado ao dispatch e cooldown da receptora. [KnowledgeEffect.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/KnowledgeEffect.java) modifica EXPERIENCE_GAINED por ADD_MULTIPLIED_TOTAL K*(A+1); ALConfig.knowledgeMultiplier default 4, intervalo 1–1024. Atributo base 1, clamp 0–1000; isoladamente multiplicador 1+K*(A+1), A=0 → 5×, A=1 → 9×, A=3 → 17×, A=8 → 37×. [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) consome valor efetivo em BlockDropsEvent (breaker LivingEntity) e LivingExperienceDropEvent (attacking player não nulo), HIGH, XP anterior × atributo convertido a int. Não gera XP ao acertar nem altera universalmente todas fontes. Ambos afixos compartilham efeito e modificador, mas não cooldown por ID. Exclusividade declarada com Sophisticated na geração, não entre itens equipados; somente Mythic/Pinnacle.

## Parâmetros por raridade

D/A/CD = duração em ticks / amplificador zero-based / cooldown base em ticks.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| mythic | {"duration":{"min":100,"max":160,"step":20},"amplifier":{"min":0,"max":1,"step":0.125},"cooldown":80} | 100/0/80 | 140/0/80 | 160/1/80 | 220/2/80 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem mana, item ou desgaste adicional na aplicação; custos do ataque nativo permanecem. Cooldown efetivo e persistência conforme dossiê compartilhado. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).
