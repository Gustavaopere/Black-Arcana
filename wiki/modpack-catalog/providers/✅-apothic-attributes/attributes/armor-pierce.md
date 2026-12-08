# armor pierce — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência, não releitura do binário). [Proveniência](../EVIDENCE-AND-PROVENANCE.md). Registro `apothic_attributes:armor_pierce`, tipo atributo. [ALObjects](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java).

## 2. Ativação e condições

Penetração plana de armadura (pontos). ALCombatRules.getDamageAfterArmor(LivingEntity, DamageSource, float, float, float): lê o atacante de src.getEntity(); depois de shred, se pierce > 0,001, subtrai pierce × (1−B) da armadura. B= min(toughness×0,02;0,6) por padrão; expressão custom de B é limitada a [0,1]. Se armadura efetiva X≤0, dano D × (1+negativeArmorFactor×−X), fator padrão 0,015. Caso X>0, D×A/(A+X), A=10 se D<20, senão 10+(D−20)/2; expressão de A/armadura configurável; com arma e ServerLevel, aplica EnchantmentHelper.modifyArmorEffectiveness e limita efetividade a [0,1]. Fonte que ignora armadura não entra nesse cálculo.

## 3. Efeitos primários e secundários

ALCombatRules.getDamageAfterArmor(LivingEntity, DamageSource, float, float, float): lê o atacante de src.getEntity(); depois de shred, se pierce > 0,001, subtrai pierce × (1−B) da armadura. B= min(toughness×0,02;0,6) por padrão; expressão custom de B é limitada a [0,1]. Se armadura efetiva X≤0, dano D × (1+negativeArmorFactor×−X), fator padrão 0,015. Caso X>0, D×A/(A+X), A=10 se D<20, senão 10+(D−20)/2; expressão de A/armadura configurável; com arma e ServerLevel, aplica EnchantmentHelper.modifyArmorEffectiveness e limita efetividade a [0,1]. Fonte que ignora armadura não entra nesse cálculo.

## 4. Parâmetros e fórmulas

Registro RangedAttribute com base, mínimo e máximo: 0.0, 0.0, 1000.0; syncable true. Unidades conforme efeito descrito. Os parâmetros de efeito e guardas estão descritos nas seções 2–3; não presumir config física.

## 5. Grafo técnico, targeting e consumidores

Atacante living causador e alvo living do dano; sem aquisição de alvo própria. [Classe/método consumidor](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java); [AttributeEvents](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java); [ALCombatRules](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java); [AuxDmgTracker](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/util/AuxDmgTracker.java); [bootstrap](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ApothicAttributes.java); [LivingEntityMixin](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java). Somente os callsites causalmente descritos são aplicáveis a esta ficha.

## 6. Autoria, estado e persistência

Valor no AttributeMap da entidade, registro syncable e adição pelo ApothicAttributes.applyAttribs(EntityAttributeModificationEvent); modificadores/serialização são do host, não há reserva ou cast autônomo.

## 7. Interoperabilidade e custos

N/A: não é cast, não possui mana, cargas, custo ou cooldown próprios; gatilho do host ou do produtor original. Não introduzir cobrança adicional. Fonte oficial imutável, não equivalência binária nem configuração efetiva instalada. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`; fail-closed. Perks podem conceitualmente ler/alterar o parâmetro no boundary descrito, mas não reexecutar o efeito nem alterar runtime sem homologação independente.

## 8. Validação e pendências

Inspeção estática das fontes fixadas: `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java` e `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java` no clone oficial Shadows-of-Fire/Apothic-Attributes. Conferir registro, assinatura e corpo do consumidor; não houve execução física. Comportamento comprovado no escopo de fonte delimitado.
