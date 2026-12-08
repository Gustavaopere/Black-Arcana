# auxiliary-damage-tracker — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência; não releitura do binário). Subsistema AuxDmgTracker; attachment apothic_attributes:aux_dmg_tracker e flag noRecurse, sem registry de spell. [Proveniência](../EVIDENCE-AND-PROVENANCE.md).

## 2. Ativação e condições

AttributeEvents.meleeDamageAttributes LOWEST: servidor, alvo vivo, atacante direto living e fonte is_physical sem is_non_physical. noRecurse previne reentrada; ordem current HP → fire → cold. executeWith registra estado original e restaura no finally.

## 3. Efeitos primários e secundários

Se dano base >0,001, força ≥0,55 e alvo vivo, setup restaura invulnerability/lastHurt específicos da chave; target.hurt com atacante; callback e record só se true. Se alvo morrer, cancela evento original e flag apoth.killed_by_aux_dmg mantém continuidade de Player.attack via WrapOperation. PlayerMixin marca sweep durante hurt e remove flag depois. noRecurse não está protegido por finally no método externo.

## 4. Parâmetros e fórmulas

d=base×attackStrength; se flag sweep e atacante tem SWEEPING_DAMAGE_RATIO, min(d,1+ratio×d). Entry default (0,0), time e lastHurt não negativos; time decrementado em EntityTickEvent.Post servidor quando >0. Callback recebe d solicitado e delta de HP, distintos.

## 5. Grafo técnico, targeting e consumidores

LivingIncomingDamageEvent → AuxDmgTracker.executeWith → attackWith → DamageSource + LivingEntity.hurt → callback → record → end. Atribuição atacante; sem busca de alvos própria. Ver fichas current-hp, fire, cold e life steal para efeitos relacionados.

## 6. Autoria, estado e persistência

Attachment serialize CODEC unboundedMap ResourceKey<DamageType>→Entry(time int≥0,lastHurt float≥0); IdentityHashMap; origInvulTime/origLastHurt transient; não copyOnDeath/sync declarados. Flag persistente não equivale a cast ID; sem afirmar limpeza adicional não vista.

## 7. Interoperabilidade e custos

Sem cast/custo próprio; evita duplicação de settlement. Não reutilizar flag global ou fazer hurt adicional fora da cadeia homologada. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED. Não implementar mixin, duplicar efeito, alterar settlement ou presumir configuração física. A integração futura exige homologação separada.

## 8. Validação e pendências

Inspeção de fonte fixada em 686361b2c7b0e76bf4158890bb8a2e42ef805622: [AuxDmgTracker.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/util/AuxDmgTracker.java); [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java); [PlayerMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/PlayerMixin.java); [ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java); [AttributesUtil.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/util/AttributesUtil.java). Reproduzir com `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/util/AuxDmgTracker.java` no repositório oficial. Sem confirmação de JAR local, config/datapack efetivo, execução física ou hook externo. Contrato limitado à árvore de fonte e às condições descritas.
