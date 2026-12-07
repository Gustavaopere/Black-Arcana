# overheal — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência, não releitura do binário). [Proveniência](../EVIDENCE-AND-PROVENANCE.md). Registro `apothic_attributes:overheal`, tipo atributo. [ALObjects](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java).

## 2. Ativação e condições

Converte dano físico em absorção temporária. AttributeEvents.recordPreDamageHealth(LivingDamageEvent.Pre) LOWEST registra HP anterior. lifeStealOverheal(LivingDamageEvent.Post): directEntity living e src físico (physical && !is_non_physical), d=min(newDamage,HP anterior); se overheal>0 e absorção atual < maxHealth×0,5, chama LEInvoker.apoth_setInternalAbsorption(min(maxHealth×0,5, absorção+d×overheal)). Bypassa clamp usual de max absorption via LivingEntityMixin, não exige cura excedente; aplica depois do lifesteal. Não cria reserva BA.

## 3. Efeitos primários e secundários

AttributeEvents.recordPreDamageHealth(LivingDamageEvent.Pre) LOWEST registra HP anterior. lifeStealOverheal(LivingDamageEvent.Post): directEntity living e src físico (physical && !is_non_physical), d=min(newDamage,HP anterior); se overheal>0 e absorção atual < maxHealth×0,5, chama LEInvoker.apoth_setInternalAbsorption(min(maxHealth×0,5, absorção+d×overheal)). Bypassa clamp usual de max absorption via LivingEntityMixin, não exige cura excedente; aplica depois do lifesteal. Não cria reserva BA.

## 4. Parâmetros e fórmulas

Registro PercentageAttribute com base, mínimo e máximo: 0.0, 0.0, 10.0; syncable true. Valores são fatores/frações adimensionais; 1 equivale a 100%. Os parâmetros de efeito e guardas estão descritos nas seções 2–3; não presumir config física.

## 5. Grafo técnico, targeting e consumidores

Atacante direto living recebe absorção; vítima living fornece dados. [Classe/método consumidor](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java); [AttributeEvents](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java); [ALCombatRules](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java); [AuxDmgTracker](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/util/AuxDmgTracker.java); [bootstrap](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ApothicAttributes.java); [LivingEntityMixin](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java). Somente os callsites causalmente descritos são aplicáveis a esta ficha.

## 6. Autoria, estado e persistência

Valor no AttributeMap da entidade, registro syncable e adição pelo ApothicAttributes.applyAttribs(EntityAttributeModificationEvent); modificadores/serialização são do host, não há reserva ou cast autônomo.

## 7. Interoperabilidade e custos

N/A: não é cast, não possui mana, cargas, custo ou cooldown próprios; gatilho do host ou do produtor original. Não introduzir cobrança adicional. Fonte oficial imutável, não equivalência binária nem configuração efetiva instalada. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`; fail-closed. Perks podem conceitualmente ler/alterar o parâmetro no boundary descrito, mas não reexecutar o efeito nem alterar runtime sem homologação independente.

## 8. Validação e pendências

Inspeção estática das fontes fixadas: `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java` e `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java` no clone oficial Shadows-of-Fire/Apothic-Attributes. Conferir registro, assinatura e corpo do consumidor; não houve execução física. Comportamento comprovado no escopo de fonte delimitado.
