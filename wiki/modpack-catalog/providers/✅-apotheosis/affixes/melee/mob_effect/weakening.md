# Weakening

## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/mob_effect/weakening; tipo apotheosis:mob_effect; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [weakening.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/mob_effect/weakening.json); blob Git SHA-1 `4c96e10eb414c7cb5f1589b4d98a2c09db4d120d`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

Efeito minecraft:weakness; target attack_target; stack_on_reapply=false; stacking_limit=255 (default, não utilizado no ramo não stacking). Sem RNG de ativação adicional no MobEffectAffix; condicionado ao dispatch e cooldown da receptora. [StatusEffects.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffects.java) ATTACK_DAMAGE ADD_VALUE -4*(A+1), mesmo ID de efeito/modificador; limites e consumidor nativo do atributo permanecem. A=0 → -4 pontos de atributo, não redução plana de todo dano mágico/indireto. Sem stacking explícito: addEffect/merge nativo não força substituição de efeito mais forte. Sem dano direto, projétil ou AOE próprio.

## Parâmetros por raridade

D/A/CD = duração em ticks / amplificador zero-based / cooldown base em ticks.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":{"min":80,"max":140,"step":20},"amplifier":0,"cooldown":300} | 80/0/300 | 120/0/300 | 140/0/300 | 200/0/300 |
| rare | {"duration":{"min":80,"max":160,"step":20},"amplifier":0,"cooldown":300} | 80/0/300 | 120/0/300 | 160/0/300 | 240/0/300 |
| epic | {"duration":{"min":80,"max":180,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":300} | 80/0/300 | 140/0/300 | 180/1/300 | 280/2/300 |
| mythic | {"duration":{"min":80,"max":200,"step":20},"amplifier":{"min":0,"max":2,"step":0.125},"cooldown":300} | 80/0/300 | 140/1/300 | 200/2/300 | 320/4/300 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem mana, item ou desgaste adicional na aplicação; custos do ataque nativo permanecem. Cooldown efetivo e persistência conforme dossiê compartilhado. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).
