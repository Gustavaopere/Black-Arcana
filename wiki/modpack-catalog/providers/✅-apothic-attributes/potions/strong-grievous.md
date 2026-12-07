# strong_grievous — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência; não releitura do binário). Registro `apothic_attributes:strong_grievous`, tipo Potion; efeito `apothic_attributes:grievous` (Grievous). [ALObjects.Potions](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java); [proveniência](../EVIDENCE-AND-PROVENANCE.md).

## 2. Ativação e condições

Aquisição padrão por brewing, sem cast do provider. Receitas declaradas:

- apothic_attributes:strong_vitality + minecraft:fermented_spider_eye → apothic_attributes:strong_grievous ([JSON](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/generated/resources/data/apothic_attributes/brewing_mixes/strong_grievous_from_strong_vitality.json)).
- apothic_attributes:grievous + minecraft:glowstone_dust → apothic_attributes:strong_grievous ([JSON](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/generated/resources/data/apothic_attributes/brewing_mixes/strong_grievous_from_grievous.json)).

A aplicação é do host: bebida no próprio LivingEntity, arremessável em AABB expandida (4,2,4), distância²<16, fator 1 no impacto direto ou 1−distância/4, duração arredondada e >20 ticks; lingering em nuvem raio inicial 3, espera 10 ticks, duração 600, redução −0,5 por aplicação e −3/600 por tick ativo, duração de efeito T/4; flecha com efeito T/8 (mínimo 1). Amplificador preservado. Nenhuma entrega própria de Apothic; ver [evidência comum](../POTION-DELIVERY-EVIDENCE.md).

## 3. Efeitos primários e secundários

Healing received −0,4 por nível ADD_VALUE; clamp do atributo e cura efetiva pelo evento; ver [efeito](../effects/grievous.md). Registro singlePotion: uma instância do efeito, sem dano/entidade/cast adicionais criados pela poção.

## 4. Parâmetros e fórmulas

Duração nominal 3600 ticks (180 s a 20 TPS); amplificador 1, nível 2. Bebida/impacto direto 3600 ticks; lingering 900 ticks; flecha 450 ticks, se aplicação aceita.

## 5. Grafo técnico, targeting e consumidores

ALObjects.Potions → Placebo DeferredHelper.singlePotion → registries Potion → PotionContents → PotionItem/ThrownPotion/AreaEffectCloud/Arrow → LivingEntity.addEffect → consumidor de apothic_attributes:grievous. Filtros, autoria, reapplication e cancelamentos em [evidência comum](../POTION-DELIVERY-EVIDENCE.md). Receitas: MiscDatagen.genPotionRecipes/addMix → JSON → Placebo MixRegistry → PotionBrewing.

## 6. Autoria, estado e persistência

Estado da instância e merge de efeitos, owner de projétil/nuvem, componente de poção e armazenamento pertencem ao host; bebida aplica sem source explícita; aplicação pode ser recusada ou não renovar efeito ativo. Não existe reserva ou estado paralelo por esta poção.

## 7. Interoperabilidade e custos

Brewing consome ingrediente/combustível conforme host; consumo de item e entrega conforme host, não há mana, cast, cargas ou cooldown próprios. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED. Alterações de duração/amplificador ou atributos são apenas possibilidades de desenho, não hooks homologados; não duplicar o efeito nem presumir configuração física.

## 8. Validação e pendências

Fonte fixada, declaração singlePotion, receita em MiscDatagen e caminho JSON confirmado na árvore, consumidor do efeito e entrega comum inspecionados. Não foi conferido o conteúdo binário local, datapack/config efetivos ou execução física. Fonte de host de referência, com patches NeoForge delimitados no documento comum. Reproduzir `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java` e `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/util/MiscDatagen.java` no repositório oficial.
