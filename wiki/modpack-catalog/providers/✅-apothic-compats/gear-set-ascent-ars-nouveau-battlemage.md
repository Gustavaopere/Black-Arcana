# Gear Set Ascent Ars Nouveau Battlemage

**Estado:** ✅ contrato técnico estático do perfil de fonte; sem promoção de hook, QA ou universo integral.

## Identidade e proveniência

Perfil de equipamento de invader `apothic_compats:ascent/ars_nouveau/battlemage` no registry Placebo gear_sets, codec `placebo:gear_set`. Apothic Compats 0.2.4.2, JAR `apothic_compats-0.2.4.2.jar`, SHA-1 de release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`, CurseForge 8483936. Minecraft 1.21.1, NeoForge 21.1.250, Java 21; Apotheosis 8.8.0, Placebo 9.9.2, Ars Nouveau 5.14.0 declarados. [JSON da fonte exata](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/gear_sets/ascent/ars_nouveau/battlemage.json), blob `b9b81553c31243472b729eb1a5b4c7d195e23980`. Gate `neoforge:mod_loaded` para `ars_nouveau`; fonte de registro dos 6 IDs confrontada com Ars 5.14.0.

## Ativação, seleção e condições

O perfil não é magia, bônus de conjunto no jogador ou habilidade de equipamento. Quando o host solicita gear set, `BasicBossData.applyGearSet(Mob,GenContext)` resolve predicados para tier do contexto; `GearSetRegistry.getRandomSet(RandomSource,float,List<SetPredicate>)` testa OR por ID ou tag. Tag literal `ascent_melee`. O tier no path não é filtro próprio. Sem match, registry pode sortear do pool geral; ausência de lista no BasicBossData não aplica set. O peso do perfil é 15; quality omitida/default 0; peso efetivo max(0,15+int(luck*0))=15. Probabilidade condicional 15/soma dos pesos efetivos dos candidatos elegíveis, não 15% nem chance de spawn.

## Efeitos e parâmetros

| Slot | Item (quantidade) | Peso do slot | Drop chance declarada |
|---|---|---:|---|
| Mão principal | `ars_nouveau:enchanters_sword` (1) | 10 | omitida (-1, não altera) |
| Mão secundária | `ars_nouveau:enchanters_shield` (1) | 10 | omitida (-1, não altera) |
| Cabeça | `ars_nouveau:battlemage_hood` (1) | 10 | omitida (-1, não altera) |
| Tórax | `ars_nouveau:battlemage_robes` (1) | 10 | omitida (-1, não altera) |
| Pernas | `ars_nouveau:battlemage_leggings` (1) | 10 | omitida (-1, não altera) |
| Pés | `ars_nouveau:battlemage_boots` (1) | 10 | omitida (-1, não altera) |

Cada lista contém uma única opção de peso positivo: uma vez selecionado e aplicado este perfil, todas as seis escolhas são determinísticas, uma cópia de stack por slot. Não é garantia de drop, afixo, dano, encantamento ou seleção do perfil. `Invader.initBoss` pode modificar o item garantido e setar dropChance 2F, encantar outros e aplicar atributos/efeitos de sua própria ficha/raridade; não atribuir esses valores ao gear set. Alcance, AOE, projétil, duração, dano direto, cura e status próprios: N/A (só composição de equipamento).

## Grafo técnico, targeting e estado

`GearSetRegistry` → `GearSet.apply(LivingEntity)` → `WeightedItemStack.apply(LivingEntity,EquipmentSlot)` → `setItemSlot` com cópia; alvo = entidade recebida pelo gerador, sem targeting de combate. A chamada observada é `BasicBossData.applyGearSet` em `Invader.initBoss` no host. A configuração e seleção são server-side no fluxo de geração do invader. Não há caster, mana, charges, cooldown, permissão ou custo de ação do addon; custos de loot/progressão e cooldown de spawn pertencem ao host. Estado persistido é o equipamento da entidade e seus componentes nativos; registry/data reload é autoridade Placebo. Nenhuma persistência própria do perfil além do dado registrado. Não inferir ataque aceito, equipamento utilizável por IA ou comportamento de armadura em mobs.

## Interoperabilidade e validação

Parâmetros observáveis de interesse: peso/quality, predicados/tags, composição por slot, drop chance e categoria no consumidor host. Pontos de observação: getRandomSet, applyGearSet, GearSet.apply e WeightedItemStack.apply; não são hooks mutadores homologados. Preservar autoridade de Placebo/Apotheosis e Ars, não duplicar loot, custos ou cast. [Evidência compartilhada e reprodução](EVIDENCE-GEAR-SETS-0.2.4.2.md) inclui os blobs e o registro Ars. Fonte exata + SHA-1 de release, não paridade binária, datapack implantado ou QA física. `STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED`. Fail-closed para mutação e carregamento não comprovados.
