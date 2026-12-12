# Gear Set Frontier Undergarden Cloggrum

**Estado:** ⚠️ condicionado — perfil de dados e consumidor host comprovados; target não localizado na composição declarada, sem promover conteúdo dormente a ativo.

## Identidade e proveniência

`apothic_compats:frontier/undergarden/cloggrum`; codec `placebo:gear_set`, registry `gear_sets` (Placebo). Apothic Compats 0.2.4.2, JAR `apothic_compats-0.2.4.2.jar`, SHA-1 de release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`, CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apotheosis 8.8.0 / Placebo 9.9.2. [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gear_sets/frontier/undergarden/cloggrum.json), blob `eb7b79edb91856f54fbd264378bed7764626cc8a`; modlist `ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`.

## Ativação e seleção

Gates: `{"type":"neoforge:mod_loaded","modid":"undergarden"}`; presença declarada: undergarden: não localizado na modlist pinada. Sem afirmar carregamento físico; um gate mod-loaded não satisfeito torna o recurso inelegível. Tags de seleção: `frontier_melee`. Peso 25, quality 0 (default). Peso efetivo max(0,weight+int(luck*quality)); truncamento em direção a zero; chance condicional peso efetivo / soma dos pesos positivos da população elegível. `BasicBossData.applyGearSet` consulta predicados do tier; `GearSetRegistry.getRandomSet` usa OR por tag ou ID e pode recorrer ao pool geral se não houver match. Caminho/tags não garantem restrição absoluta de tier. Sem predicados em BasicBossData não aplica set.

## Efeito e parâmetros exatos

| Slot | Stack declarada | Peso do slot | Drop chance |
|---|---|---:|---|
| Mão principal | `undergarden:cloggrum_sword` (count 1) | 10 | omitida (-1, não altera) |
| Mão principal | `undergarden:cloggrum_axe` (count 1) | 10 | omitida (-1, não altera) |
| Mão principal | `undergarden:cloggrum_pickaxe` (count 1) | 10 | omitida (-1, não altera) |
| Mão principal | `undergarden:cloggrum_shovel` (count 1) | 10 | omitida (-1, não altera) |
| Mão secundária | `undergarden:cloggrum_shield` (count 1) | 8 | omitida (-1, não altera) |
| Cabeça | `undergarden:cloggrum_helmet` (count 1) | 10 | omitida (-1, não altera) |
| Tórax | `undergarden:cloggrum_chestplate` (count 1) | 10 | omitida (-1, não altera) |
| Pernas | `undergarden:cloggrum_leggings` (count 1) | 10 | omitida (-1, não altera) |
| Pés | `undergarden:cloggrum_boots` (count 1) | 10 | omitida (-1, não altera) |

`GearSet.apply(LivingEntity)` sorteia independentemente uma opção ponderada por slot com RNG da entidade; lista vazia preserva slot; opção única positiva selecionada deterministicamente. `WeightedItemStack.apply` grava cópia e altera chance de drop só se >=0 e alvo Mob. `Invader.initBoss` pode reprocessar slot garantido, dropChance=2F, raridade/affixes e encantamentos; o set não garante drop ou afixação de todos os itens.

## Targeting, custos, estado e integração

Alvo = LivingEntity/Mob fornecido pelo gerador; não é cast. N/A para mana, charges, cooldown, dano direto, cura, status, alcance, AOE ou duração próprios. Equipamento/estado pertence à entidade e aos componentes host; seleção e reload ao Placebo, loot e spawn ao Apotheosis. Não duplica habilidades dos itens base. Pontos observáveis: `GearSetRegistry.getRandomSet(RandomSource,float,List<SetPredicate>)`, `BasicBossData.applyGearSet(Mob,GenContext)`, `GearSet.apply(LivingEntity)`, `WeightedItemStack.apply(LivingEntity,EquipmentSlot)`. Sem hook mutador homologado; não duplicar geração de loot.

## Validação e limites

[Evidência compartilhada](EVIDENCE-GEAR-SETS-0.2.4.2.md); reproduzir git show dos paths e comparar blobs. Dependência(s) não localizada(s): undergarden. Manter perfil condicionado, não presumir comportamento ativo ou equivalência de versão futura. Sem SHA-256, paridade binária, datapack/configuração física ou QA. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed.
