# Gear Set Ascent Deeperdarker Resonarium

**Estado:** ✅ contrato técnico estático de fonte; NO_MUTATION, hook/QA não verificados.

## Identidade e proveniência

Gear set `apothic_compats:ascent/deeperdarker/resonarium`, codec declarado `placebo:gear_set`, registry `gear_sets` do Placebo. Apothic Compats 0.2.4.2, JAR `apothic_compats-0.2.4.2.jar`, SHA-1 de release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`, CF 8483936; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gear_sets/ascent/deeperdarker/resonarium.json), blob `af01124c27f9a4d22988051c9b09e9b9b19dd098`. Host Apotheosis 8.8.0 / Placebo 9.9.2; modlist `ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`.

## Ativação, condições e seleção

Condições de dados: `{"type":"neoforge:mod_loaded","modid":"deeperdarker"}`. Presença declarada: deeperdarker: Deeper and Darker 1.4.1. Sem afirmar que o mod efetivamente carregou; se condição de mod-loaded não for satisfeita, o recurso não fica elegível. Tag(s) de seleção: `ascent_melee`; caminho não é restrição automática de tier. Peso declarado 15; quality 0 (default). Peso efetivo Placebo max(0,weight+int(luck*quality)), truncamento Java, e chance condicional peso efetivo / soma da população elegível. `BasicBossData.applyGearSet` consulta predicados do tier; `GearSetRegistry.getRandomSet` usa OR por tag ou ID e pode recorrer ao pool global se não houver match. Sem predicados em BasicBossData, não aplica. Não é chance de spawn ou cast.

## Composição exata e efeito

| Slot | Stack declarada | Peso de seleção | Drop chance |
|---|---|---:|---|
| Mão principal | `deeperdarker:resonarium_sword` (count 1) | 10 | omitida (-1, não altera) |
| Mão principal | `deeperdarker:resonarium_pickaxe` (count 1) | 10 | omitida (-1, não altera) |
| Mão principal | `deeperdarker:resonarium_axe` (count 1) | 10 | omitida (-1, não altera) |
| Mão principal | `deeperdarker:resonarium_shovel` (count 1) | 10 | omitida (-1, não altera) |
| Mão secundária | sem entrada (preserva slot) | — | — |
| Cabeça | `deeperdarker:resonarium_helmet` (count 1) | 10 | omitida (-1, não altera) |
| Tórax | `deeperdarker:resonarium_chestplate` (count 1) | 10 | omitida (-1, não altera) |
| Pernas | `deeperdarker:resonarium_leggings` (count 1) | 10 | omitida (-1, não altera) |
| Pés | `deeperdarker:resonarium_boots` (count 1) | 10 | omitida (-1, não altera) |

`GearSet.apply(LivingEntity)` realiza um sorteio por slot com RNG da entidade; uma alternativa positiva única implica seleção determinística daquele slot, alternativas múltiplas concorrem pelos pesos do slot; lista vazia não substitui o equipamento. `WeightedItemStack.apply` grava cópia da stack e altera drop chance somente se >=0 e entidade Mob. `Invader.initBoss` pode reprocessar item de slot garantido com dropChance=2F, raridade/affixes e encantamentos; o conjunto não garante afixação ou drop de todos os itens.

## Targeting, custos, estado e integração

Alvo é o LivingEntity recebido pelo gerador de equipamento, não alvo de feitiço. N/A para mana, cast, charges, cooldown, dano direto, cura, efeitos de status, AOE, alcance ou duração próprios: este perfil fornece equipamento, não uma ação de combate. Estado da stack e slots pertence à entidade e aos componentes host; reload e seleção a Placebo, loot e progressão a Apotheosis. Custos de spawn, efeitos nativos dos itens, atributos e IA não pertencem ao gear set. Pontos observáveis: `GearSetRegistry.getRandomSet(RandomSource,float,List<SetPredicate>)`, `GearSet.apply(LivingEntity)`, `WeightedItemStack.apply(LivingEntity,EquipmentSlot)` e `BasicBossData.applyGearSet(Mob,GenContext)`. Não homologados para mutação; não duplicar geração de loot ou progressão.

## Validação e limites

[Evidência compartilhada](EVIDENCE-GEAR-SETS-0.2.4.2.md) fixa host e assinaturas; reproduzir git show do JSON e dos blobs host. IDs de itens confrontados com source do target na versão declarada; classificação final e configuração física não presumidas. Não inferir que a geração foi aceita. Sem SHA-256, paridade binária, configuração física ou QA. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed.

## Fechamento do contrato de fonte

Deeper and Darker 1.4.1, tag v1.4.1: [registro pinado](https://github.com/KyaniteMods/DeeperAndDarker/blob/f7ba235d078411a1165a8cac184adfe0ccc8cebe/src/main/java/com/kyanite/deeperdarker/content/DDItems.java), blob `a085e2f5d4ea77a961f272d6258fc825ef6c89fd`; gradle.properties da mesma revisão declara mod_version=1.4.1 e MC 1.21.1. 8/8 IDs conferidos (`deeperdarker:resonarium_sword`, `deeperdarker:resonarium_pickaxe`, `deeperdarker:resonarium_axe`, `deeperdarker:resonarium_shovel`, `deeperdarker:resonarium_helmet`, `deeperdarker:resonarium_chestplate`, `deeperdarker:resonarium_leggings`, `deeperdarker:resonarium_boots`). Peso do perfil 15, quality default 0, quatro opções mainhand de peso 10 cada (25% condicional após seleção do set); quatro peças de armadura determinísticas e offhand preservado; drop_chance ausente (-1). Sem efeitos/custos/cast próprios; seleção, equipamento e loot são autoridade host, sem garantia de afixo ou dano final. STATIC_TECHNICAL_CATALOG_ONLY, fonte exata e SHA-1 declarado, sem paridade SHA-256/QA físico. Não promover mutação.
