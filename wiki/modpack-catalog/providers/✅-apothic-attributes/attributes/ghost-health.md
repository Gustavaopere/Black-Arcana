# ghost health — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte — registro sem consumidor nativo identificado.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência, não releitura do binário). [Proveniência](../EVIDENCE-AND-PROVENANCE.md). Registro `apothic_attributes:ghost_health`, tipo atributo. [ALObjects](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java).

## 2. Ativação e condições

Atributo declarado de vida extra. ALObjects.Attributes.GHOST_HEALTH registrado e adicionado aos living por applyAttribs. Comentário upstream descreve intenção de vida extra regenerativa; censo integral das 50 classes Java da árvore fixada encontrou somente declaração, applyAttribs e ALConfig.DEFAULT_BLOCKED_ATTRIBUTES. Não existe consumidor nativo nominal encontrado, nem fórmula ou efeito de regeneração demonstrado. Consumidores externos ou lookup indireto não são excluídos.

## 3. Efeitos primários e secundários

ALObjects.Attributes.GHOST_HEALTH registrado e adicionado aos living por applyAttribs. Comentário upstream descreve intenção de vida extra regenerativa; censo integral das 50 classes Java da árvore fixada encontrou somente declaração, applyAttribs e ALConfig.DEFAULT_BLOCKED_ATTRIBUTES. Não existe consumidor nativo nominal encontrado, nem fórmula ou efeito de regeneração demonstrado. Consumidores externos ou lookup indireto não são excluídos.

## 4. Parâmetros e fórmulas

Registro RangedAttribute com base, mínimo e máximo: 0.0, 0.0, 1000.0; syncable true. Unidades conforme efeito descrito. Os parâmetros de efeito e guardas estão descritos nas seções 2–3; não presumir config física.

## 5. Grafo técnico, targeting e consumidores

LivingEntity com atributo; sem seleção ou settlement nativo identificado; atributo ocultado por padrão na GUI. [Classe/método consumidor](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java); [AttributeEvents](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java); [ALCombatRules](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java); [AuxDmgTracker](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/util/AuxDmgTracker.java); [bootstrap](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ApothicAttributes.java); [LivingEntityMixin](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java). Somente os callsites causalmente descritos são aplicáveis a esta ficha.

## 6. Autoria, estado e persistência

Valor no AttributeMap da entidade, registro syncable e adição pelo ApothicAttributes.applyAttribs(EntityAttributeModificationEvent); modificadores/serialização são do host, não há reserva ou cast autônomo.

## 7. Interoperabilidade e custos

N/A: não é cast, não possui mana, cargas, custo ou cooldown próprios; gatilho do host ou do produtor original. Não introduzir cobrança adicional. Fonte oficial imutável, não equivalência binária nem configuração efetiva instalada. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`; fail-closed. Perks podem conceitualmente ler/alterar o parâmetro no boundary descrito, mas não reexecutar o efeito nem alterar runtime sem homologação independente.

## 8. Validação e pendências

Inspeção estática das fontes fixadas: `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java` e `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java` no clone oficial Shadows-of-Fire/Apothic-Attributes. Conferir registro, assinatura e corpo do consumidor; não houve execução física. Censo das 50 classes Java, árvore recursiva não truncada: ALObjects.java:134, ApothicAttributes.java:107 e ALConfig.java:20 únicos resultados nominais. Reproduzir `git grep -inE 'ghost.?health' 686361b2c7b0e76bf4158890bb8a2e42ef805622 -- src/main/java`. Certifica-se o registro e o limite negativo do provider, não um efeito de regeneração nem o comportamento de terceiros.
