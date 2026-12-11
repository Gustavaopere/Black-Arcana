# Affix Staff Festive

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, JAR apothic_compats-0.2.4.2.jar, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Registry apotheosis:affix. Ancient Reforging ausente na modlist pinada. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/festive`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/festive.json), blob `079dea3ad6f41802b8761000c3f1592cf9333ccf`; codec `apotheosis:festive`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Chance e rolls adicionais |
|---|---|
| apotheosis:epic | 0.02–0.05 (passo 0.005); rolls=20 |
| apotheosis:mythic | 0.03–0.06 (passo 0.005); rolls=20 |

## `apothic_compats:staff/ancient/festive`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ancient/festive.json), blob `7c543d3d1e7408914364aa5979114c3d6f7b22c3`; codec `apotheosis:festive`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Chance e rolls adicionais |
|---|---|
| ancientreforging:ancient | 0.05–0.12 (passo 0.005); rolls=20 |

## Execução, targeting, parâmetros e limites

Categoria staff: AbstractStaffItem, MAINHAND, prioridade1000, gate malum; caminho melee/ranged não cria categoria distinta. [FestiveAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/FestiveAffix.java) blob 1994d550c0737efe8a0e9c43950a7a7450932348: LivingDeathEvent marca equipamentos/inventário para não duplicar (exceto players e apoth.no_pinata); modifyEntityLoot exige morto não player, sem marker no_pinata, causing Player, drops não vazios, inst válida e RNG<chance. Copia cada stack elegível rolls vezes, exclui IFestiveMarker e CANNOT_BE_DUPLICATED; reposiciona drops no morto e aplica velocidades aleatórias x/z [-.3,.3), y [.3,.6); removeMarker em LivingDropsEvent LOWEST. Não duplica entidades/XP, nem garante loot após listeners. [Contrato Scythe](affix-scythe-festive.md).

StepFunction Placebo9.9.2 (fonte pinada e fórmula em [evidência](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md)): N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca, normal L em [0,1), persistido até2. Pesos relativos, não chance absoluta.

AdventureEvents.drops(LivingDropsEvent) LOW consulta source.getEntity Player e streamAffixes da mainhand ATUAL. Cópias por ItemEntity original, rolls+1 total incluindo original, não loot roll novo. deathMark LOW marca equipamento e ItemHandler.ENTITY modificável, ItemStackMixin propaga marker ao copy, removeMarker LOWEST receiveCanceled. Bolt VOODOO causing owner pode ser Player; não pressupor stack ainda equipada. [Consumidor 8.8.0](../✅-apotheosis/affixes/melee/festive.md).

## Custos, persistência, interoperabilidade e validação

Sem cast, mana, charges ou cooldown próprios do affix (exceto parâmetro explícito se aplicável); staff mantém carga, desgaste e custo nativo de disparo. AFFIXES/RARITY/L da stack; atribuição pelo host; não duplicar proc, loot, dano, estado ou charge. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) delimita produtores; gates e chamadas de impacto relevantes delimitados no complemento causal. Source/JSON pinados, SHA-1 release, sem SHA-256, paridade binária ou QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
