# sundering — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência, não releitura do binário). [Proveniência](../EVIDENCE-AND-PROVENANCE.md). Registro `apothic_attributes:sundering`, tipo efeito de status. [ALObjects](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java).

## 2. Ativação e condições

Vulnerabilidade que se contrapõe à resistência. SunderingEffect é marcador sem tick. LivingEntityMixin.apoth_sunderingHasEffect força entrada na condição vanilla; apoth_sunderingGetAmplifier retorna −1 se instância nula. apoth_sunderingApplyEffect(float value,float max,DamageSource,float damage): se efeito e !BYPASSES_RESISTANCE, value+=damage×(amp+1)×0,2F; se value≥damageContainers.peek().getNewDamage(), grava value diretamente no container; retorna Math.max(value,max). Portanto não confundir retorno com settlement NeoForge. Não afeta fonte bypass resistance no ramo de aumento; proteção posterior e outros handlers continuam.

## 3. Efeitos primários e secundários

SunderingEffect é marcador sem tick. LivingEntityMixin.apoth_sunderingHasEffect força entrada na condição vanilla; apoth_sunderingGetAmplifier retorna −1 se instância nula. apoth_sunderingApplyEffect(float value,float max,DamageSource,float damage): se efeito e !BYPASSES_RESISTANCE, value+=damage×(amp+1)×0,2F; se value≥damageContainers.peek().getNewDamage(), grava value diretamente no container; retorna Math.max(value,max). Portanto não confundir retorno com settlement NeoForge. Não afeta fonte bypass resistance no ramo de aumento; proteção posterior e outros handlers continuam.

## 4. Parâmetros e fórmulas

Amplificador zero-based e duração em ticks determinados pela instância do produtor; fórmulas e limites explicitados na seção 2. Os parâmetros de efeito e guardas estão descritos nas seções 2–3; não presumir config física.

## 5. Grafo técnico, targeting e consumidores

Receptor LivingEntity da instância de MobEffect; sem aquisição de alvos ou AOE próprio. [Classe/método consumidor](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/SunderingEffect.java); [AttributeEvents](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java); [ALCombatRules](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java); [AuxDmgTracker](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/util/AuxDmgTracker.java); [bootstrap](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ApothicAttributes.java); [LivingEntityMixin](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java). Somente os callsites causalmente descritos são aplicáveis a esta ficha.

## 6. Autoria, estado e persistência

Instância de efeito vive no host; nenhum caster ou persistência adicional criada pela classe; contexto de dano ou atributo conforme seção 2.

## 7. Interoperabilidade e custos

N/A: não é cast, não possui mana, cargas, custo ou cooldown próprios; gatilho do host ou do produtor original. Não introduzir cobrança adicional. Fonte oficial imutável, não equivalência binária nem configuração efetiva instalada. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`; fail-closed. Perks podem conceitualmente ler/alterar o parâmetro no boundary descrito, mas não reexecutar o efeito nem alterar runtime sem homologação independente.

## 8. Validação e pendências

Inspeção estática das fontes fixadas: `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/SunderingEffect.java` e `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java` no clone oficial Shadows-of-Fire/Apothic-Attributes. Conferir registro, assinatura e corpo do consumidor; não houve execução física. Comportamento comprovado no escopo de fonte delimitado.
