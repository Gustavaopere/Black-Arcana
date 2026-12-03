# Elusive

## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/mob_effect/elusive; tipo apotheosis:mob_effect; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [elusive.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/mob_effect/elusive.json); blob Git SHA-1 `963d5131cf4edbe94cd793908218d3c6f6d9f163`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

Efeito minecraft:speed; target attack_self; stack_on_reapply=true; stacking_limit=3. Sem RNG de ativação adicional no MobEffectAffix; condicionado ao dispatch e cooldown da receptora. [StatusEffects.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffects.java) define MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL 0.2F*(A+1), ID effect.speed. [StatusEffect.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffect.java) atualiza/remove modificador com o efeito. A=0 → +20%, A=3 → +80% no estágio multiplicativo; não velocidade fixa em blocos/s, alcance ou attack speed. Reaplicação mesmo ID, não modificador independente por arma. Sem dano, projétil ou AOE próprios.

## Parâmetros por raridade

D/A/CD = duração em ticks / amplificador zero-based / cooldown base em ticks.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":{"min":200,"max":400,"step":20},"amplifier":0,"cooldown":300} | 200/0/300 | 300/0/300 | 400/0/300 | 600/0/300 |
| rare | {"duration":{"min":200,"max":600,"step":20},"amplifier":0,"cooldown":300} | 200/0/300 | 400/0/300 | 600/0/300 | 1000/0/300 |
| epic | {"duration":{"min":200,"max":600,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":300} | 200/0/300 | 400/0/300 | 600/1/300 | 1000/2/300 |
| mythic | {"duration":{"min":200,"max":800,"step":20},"amplifier":{"min":0,"max":2,"step":0.25},"cooldown":300} | 200/0/300 | 500/1/300 | 800/2/300 | 1400/4/300 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem mana, item ou desgaste adicional na aplicação; custos do ataque nativo permanecem. Cooldown efetivo e persistência conforme dossiê compartilhado. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).
