# gravity-fall-distance — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência; não releitura do binário). Alteração de acumulação de queda por atributo vanilla GRAVITY. [Proveniência](../EVIDENCE-AND-PROVENANCE.md).

## 2. Ativação e condições

EntityMixin @ModifyVariable HEAD checkFallDamage(DZLnet/minecraft/world/level/block/state/BlockState;Lnet/minecraft/core/BlockPos;)V argsOnly; apenas yMotion<0 e this LivingEntity.

## 3. Efeitos primários e secundários

Ajusta argumento vertical para checkFallDamage; afeta acumulação e cálculo de queda do host, não altera velocidade física real. Se gravidade≤0,01, argumento 0; sem alegar imunidade a toda fonte de fall damage.

## 4. Parâmetros e fórmulas

yMotion' = yMotion×gravity/0,08 se elegível; gravity≤0,01 → 0; caso contrário argumento inalterado para yMotion≥0 ou não living.

## 5. Grafo técnico, targeting e consumidores

Entity.checkFallDamage → EntityMixin.apoth_checkFallDamageWithGravity(double) → LivingEntity.getAttributeValue(Attributes.GRAVITY) → host. Alvo próprio da movimentação.

## 6. Autoria, estado e persistência

Sem attachment, estado de queda e atributo no host; sem side guard explícita no mixin.

## 7. Interoperabilidade e custos

Sem cast/custo/cooldown; não reimplementar física nem inferir dano final. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED. Não implementar mixin, duplicar efeito, alterar settlement ou presumir configuração física. A integração futura exige homologação separada.

## 8. Validação e pendências

Inspeção de fonte fixada em 686361b2c7b0e76bf4158890bb8a2e42ef805622: [EntityMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/EntityMixin.java). Reproduzir com `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/mixin/EntityMixin.java` no repositório oficial. Sem confirmação de JAR local, config/datapack efetivo, execução física ou hook externo. Contrato limitado à árvore de fonte e às condições descritas.
