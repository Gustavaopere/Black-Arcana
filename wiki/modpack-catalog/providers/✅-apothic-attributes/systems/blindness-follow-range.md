# blindness-follow-range — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência; não releitura do binário). Alteração nativa do MobEffect vanilla BLINDNESS e atualização de alcance de IA. [Proveniência](../EVIDENCE-AND-PROVENANCE.md).

## 2. Ativação e condições

ApothicAttributes common setup adiciona modifier em MobEffects.BLINDNESS.value(); NearestAttackableTargetGoalMixin injeta HEAD de findTarget()V, atualizando targetConditions.range(getFollowDistance()).

## 3. Efeitos primários e secundários

Blindness reduz FOLLOW_RANGE por modificador total; busca de alvo passa a usar distância atual, inclusive outras fontes de modificadores. Não altera seleção de tipo ou predicados; construtor cacheia predicado mas método só atualiza range.

## 4. Parâmetros e fórmulas

ID apothic_attributes:blindness, −0,75 ADD_MULTIPLIED_TOTAL por nível pela curva default do host; nível I fator 0,25 antes de demais modificadores/clamp. Para níveis maiores não presumir alcance negativo efetivo.

## 5. Grafo técnico, targeting e consumidores

MobEffect.addAttributeModifier → AttributeInstance FOLLOW_RANGE → TargetGoal.getFollowDistance → TargetingConditions.range no findTarget. Consumidor Mob/NearestAttackableTargetGoal; não é cegueira nova nem efeito jogador de visão.

## 6. Autoria, estado e persistência

Estado de efeito/atributo no host; targetConditions em goal. Sem estado de cast próprio.

## 7. Interoperabilidade e custos

Sem cast, mana, cooldown próprio; não duplicar cegueira nem manipular IA. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED. Não implementar mixin, duplicar efeito, alterar settlement ou presumir configuração física. A integração futura exige homologação separada.

## 8. Validação e pendências

Inspeção de fonte fixada em 686361b2c7b0e76bf4158890bb8a2e42ef805622: [ApothicAttributes.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ApothicAttributes.java); [NearestAttackableTargetGoalMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/NearestAttackableTargetGoalMixin.java). Reproduzir com `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/ApothicAttributes.java` no repositório oficial. Sem confirmação de JAR local, config/datapack efetivo, execução física ou hook externo. Contrato limitado à árvore de fonte e às condições descritas.
