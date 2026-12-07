# cold-damage — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência; não releitura do binário). Registro DamageType `apothic_attributes:cold_damage`, distinto de efeito ou atributo homônimo. [Proveniência](../EVIDENCE-AND-PROVENANCE.md).

## 2. Ativação e condições

Bypasses armor, is_magic e portanto is_non_physical nos tags padrão; não marcado cannot_critically_strike. Produtor meleeDamageAttributes → AuxDmgTracker, após current_hp e fire.

## 3. Efeitos primários e secundários

Bypasses armor, is_magic e portanto is_non_physical nos tags padrão; não marcado cannot_critically_strike. Produtor meleeDamageAttributes → AuxDmgTracker, após current_hp e fire.

## 4. Parâmetros e fórmulas

JSON exhaustion 0.1; scaling when_caused_by_living_non_player; message_id apothic_attributes:cold_damage. Atributo cold_damage×força de ataque, sweep min(d,1+ratio×d); em hurt true, lentidão duração int(min(150,15×d)), amplificador max(0,log2(round(d/5))). Usa dano solicitado, não delta.

## 5. Grafo técnico, targeting e consumidores

Atacante direto living de ataque físico, alvo living, guardas tracker; sem projétil/AOE próprio. Ver [atributo](../attributes/cold-damage.md).

## 6. Autoria, estado e persistência

DamageSource resolvido no registro do mundo; tags são datapack, os valores aqui são da fonte padrão, não do pack efetivo. Atribuição depende do produtor. Sem reserva própria do tipo.

## 7. Interoperabilidade e custos

Tipo de dano não constitui cast; sem mana, cooldown ou carga próprios. Exhaustion é parâmetro do DamageType no host, não custo de caster. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED. Não implementar mixin, duplicar efeito, alterar settlement ou presumir configuração física. A integração futura exige homologação separada.

## 8. Validação e pendências

Inspeção de fonte fixada em 686361b2c7b0e76bf4158890bb8a2e42ef805622: [cold_damage.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/apothic_attributes/damage_type/cold_damage.json); [bypasses_armor.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/minecraft/tags/damage_type/bypasses_armor.json); [is_magic.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/neoforge/tags/damage_type/is_magic.json); [is_physical.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/neoforge/tags/damage_type/is_physical.json); [cannot_critically_strike.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/apothic_attributes/tags/damage_type/cannot_critically_strike.json); [is_non_physical.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/apothic_attributes/tags/damage_type/is_non_physical.json); [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java); [AuxDmgTracker.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/util/AuxDmgTracker.java). Reproduzir com `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/resources/data/apothic_attributes/damage_type/cold_damage.json` no repositório oficial. Sem confirmação de JAR local, config/datapack efetivo, execução física ou hook externo. Contrato limitado à árvore de fonte e às condições descritas.
