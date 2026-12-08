# combat-rules — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência; não releitura do binário). Subsistema de substituição de CombatRules, abrangendo fórmulas básicas mesmo sem bypass positivo. [Proveniência](../EVIDENCE-AND-PROVENANCE.md).

## 2. Ativação e condições

CombatRulesMixin @Overwrite getDamageAfterAbsorb e getDamageAfterMagicAbsorb; LivingEntityMixin redireciona proteção com contexto. Armadura somente quando host não a ignora, proteção conforme estágio host.

## 3. Efeitos primários e secundários

Atacante LivingEntity: shred depois pierce, ambos apenas >0,001; toughness reduz bypass. Armadura negativa amplifica dano; proteção não positiva devolve dano. Sem atacante, fórmula de base ainda se aplica. Overwrite de proteção sem contexto calcula diretamente fator, sem pierce/shred.

## 4. Parâmetros e fórmulas

A=10 se d<20, senão 10+(d−20)/2; resistência bypass min(toughness×0,02,0,6), expressão custom clamp 0..1; armor>0 d×A/(A+armor); armor≤0 d+negativeArmorFactor×(−armor)×d (padrão 0,015, config 0..1); protection d×(1−min(0,025×points,0,85)). Com arma e ServerLevel, converte reduction para effectiveness, EnchantmentHelper.modifyArmorEffectiveness, clamp 0..1 e retorna fator inverso. ALConfig permite expressões de A, proteção, armor, toughness; inválidas na carga caem no padrão; não presumir clamp adicional nas demais expressões.

## 5. Grafo técnico, targeting e consumidores

CombatRulesMixin → ALCombatRules.getDamageAfterArmor/getDamageAfterProtection; LivingEntityMixin.apoth_applyProtPen; ALConfig.readConfigExpression. Alvo do dano host e atacante source.getEntity; sem targeting adicional. Atributos armor-pierce/shred, prot-pierce/shred vinculados.

## 6. Autoria, estado e persistência

Config do provider, recarregável; cálculos não guardam estado de cast. ConfigPayload CLIENTBOUND sincroniza knowledgeMultiplier, não prova sync de todas as fórmulas.

## 7. Interoperabilidade e custos

Sem custo/cooldown próprio; não aplicar redução novamente no resultado já mitigado. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED. Não implementar mixin, duplicar efeito, alterar settlement ou presumir configuração física. A integração futura exige homologação separada.

## 8. Validação e pendências

Inspeção de fonte fixada em 686361b2c7b0e76bf4158890bb8a2e42ef805622: [ALCombatRules.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java); [CombatRulesMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/CombatRulesMixin.java); [LivingEntityMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java); [ALConfig.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ALConfig.java); [ConfigPayload.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/payload/ConfigPayload.java). Reproduzir com `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java` no repositório oficial. Sem confirmação de JAR local, config/datapack efetivo, execução física ou hook externo. Contrato limitado à árvore de fonte e às condições descritas.
