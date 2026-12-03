# Bloodletting

## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/mob_effect/bloodletting; tipo apotheosis:mob_effect; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [bloodletting.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/mob_effect/bloodletting.json); blob Git SHA-1 `2a28503d4d7d53fb4e8984f1e88ba55681acec42`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

Efeito apothic_attributes:bleeding; target attack_target; stack_on_reapply=true; stacking_limit=3. Sem RNG de ativação adicional no MobEffectAffix; condicionado ao dispatch e cooldown da receptora. [BleedingEffect.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/BleedingEffect.java) applyEffectTick(LivingEntity,int):boolean quando duração restante %40==0 solicita hurt com 1+A pontos HP; D finita sem refresh produz floor(D/40) tentativas. Fonte apothic_attributes:bleeding usa getLastAttacker() atual da vítima (pode mudar ou ser nulo), não caster inicial persistido. [bleeding.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/apothic_attributes/damage_type/bleeding.json) exhaustion 0.1, scaling never; [bypasses_armor.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/minecraft/tags/damage_type/bypasses_armor.json) inclui tipo. Não implica bypass de toda mitigação/invulnerabilidade. Dano solicitado não é HP efetivamente perdido. Sem AOE/projétil próprio.

## Parâmetros por raridade

D/A/CD = duração em ticks / amplificador zero-based / cooldown base em ticks.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":100,"amplifier":0,"cooldown":80} | 100/0/80 | 100/0/80 | 100/0/80 | 100/0/80 |
| rare | {"duration":{"min":100,"max":120,"step":20},"amplifier":0,"cooldown":80} | 100/0/80 | 120/0/80 | 120/0/80 | 140/0/80 |
| epic | {"duration":{"min":100,"max":120,"step":20},"amplifier":0,"cooldown":80} | 100/0/80 | 120/0/80 | 120/0/80 | 140/0/80 |
| mythic | {"duration":{"min":100,"max":120,"step":20},"amplifier":{"min":0,"max":1,"step":0.125},"cooldown":80} | 100/0/80 | 120/0/80 | 120/1/80 | 140/2/80 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem mana, item ou desgaste adicional na aplicação; custos do ataque nativo permanecem. Cooldown efetivo e persistência conforme dossiê compartilhado. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).
