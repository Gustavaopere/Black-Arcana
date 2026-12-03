# Caustic

## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/mob_effect/caustic; tipo apotheosis:mob_effect; slot basic_effect; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [caustic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/mob_effect/caustic.json); blob Git SHA-1 `6acbd7bb1df7447dfe14888bab91dafa5bea2db5`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

Efeito apothic_attributes:sundering; target attack_target; stack_on_reapply=true; stacking_limit=3. Sem RNG de ativação adicional no MobEffectAffix; condicionado ao dispatch e cooldown da receptora. [SunderingEffect.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/SunderingEffect.java) não tem dano periódico próprio. [LivingEntityMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java) em getDamageAfterMagicAbsorb(DamageSource,float):float redireciona hasEffect/amplifier ausente (R=-1 sem resistência). No caminho sem bypass de efeitos/resistência, valor bruto D*(1-0.2*(R+1)) recebe D*0.2*(A+1); redirecionamento Math.max atualiza damage container se valor >= newDamage e retorna max(valor,0). [LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/LivingEntity.java.patch) registra redução MOB_EFFECTS quando aplicável; proteção de encantamento, absorção e eventos posteriores permanecem. D entrada após armadura, não dano final. Não é aumento universal de HP perdido. Sem dano direto, AOE ou projétil próprio.

## Parâmetros por raridade

D/A/CD = duração em ticks / amplificador zero-based / cooldown base em ticks.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| rare | {"duration":{"min":100,"max":180,"step":20},"amplifier":0,"cooldown":60} | 100/0/60 | 140/0/60 | 180/0/60 | 260/0/60 |
| epic | {"duration":{"min":100,"max":200,"step":20},"amplifier":{"min":0,"max":1,"step":0.125},"cooldown":60} | 100/0/60 | 160/0/60 | 200/1/60 | 300/2/60 |
| mythic | {"duration":{"min":200,"max":400,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":60} | 200/0/60 | 300/0/60 | 400/1/60 | 600/2/60 |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem mana, item ou desgaste adicional na aplicação; custos do ataque nativo permanecem. Cooldown efetivo e persistência conforme dossiê compartilhado. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../../MELEE-EFFECT-AFFIXES-8.8.0.md).
