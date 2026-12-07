# Mysterious Orb

**✅ Contrato técnico estático certificado — Alshanex 5.1.**

## Identidade

`alshanex_familiars:mysterious_orb`, ItemRegistry.<clinit> @510; registro condicional a Tunes N' Tomes @501–528; factory lambda$static$22. Superclasse `net/minecraft/world/item/Item`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md), identidade física instalada não verificada.

## Ativação e comportamento

use consulta FamiliarAdvancementsHelper.hasCompletedTamingEvents @8 e isTunesNTomesInstalled @14; quando ambos verdadeiros, shrink(1), Inventory.add(TunesCompat.getBardHarp), se holder BARD_TRINKET não nulo adiciona uma unidade. Os retornos de add são descartados; ao fim delega Item.use. O gate de servidor é indireto, por hasCompletedTamingEvents; não assumir atomicidade ou entrega efetiva. TunesCompat.getBardHarp cria ItemStack de TItemRegistry.BARD_HARP count 1. O advancement exato está identificado abaixo; falta origem stock do orb; não inferir conjuração, cooldown ou acesso fora da condição.

## Localizadores e autoridade

- `net/alshanex/alshanex_familiars/item/MysteriousOrb.<init>(Lnet/minecraft/world/item/Item$Properties;)V` — class SHA-256 `89c311c2446750a60044631479a6d41d0fde1c3724404149a209c802ee10f1bf`; code SHA-256 `405f81f0b51683db4ab14a729fb164a2c889439967d0bfe6248ebe8183a4873d`; offsets 2.
- `net/alshanex/alshanex_familiars/item/MysteriousOrb.use(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder;` — class SHA-256 `89c311c2446750a60044631479a6d41d0fde1c3724404149a209c802ee10f1bf`; code SHA-256 `6f96ca3a69ffbc9623ac59717d64f62d0e4bbf727fc20a37d5248d7a575cdf7f`; offsets 2, 8, 11, 14, 17, 22, 23, 27, 30, 33, 36, 37, 40, 44, 51, 54, 59, 62, 63, 66, 69, 74.

[Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Não há hook homologado; NO_MUTATION; physical_qa=NOT_TESTED; provider_universe_closed=false. Manter parcial até fechar a cadeia causal material.

## Gate de progressão — 5.1

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. `net/alshanex/familiarslib/util/familiars/FamiliarAdvancementsHelper.hasCompletedTamingEvents(Lnet/minecraft/world/entity/player/Player;)Z` code SHA-256 `dcd8099abd002e0e22699e3f7ef69f939f7dbf2ffee6f848784fbe3010951be8`: @1–8 exige ServerPlayer; @23–30 resolve advancement `alshanex_familiars:alshanex_familiars/anthropologist`; @35 exige holder existente; @39–48 consulta AdvancementProgress.isDone, senão false. Não tratar como contagem arbitrária de pets. Não presume que Tunes esteja instalado. A rota de obtenção stock permanece em pesquisa; o gate binário e a ação de recompensa estão localizados.

## Critérios stock do advancement — replay 47708945519

O recurso `data/alshanex_familiars/advancement/alshanex_familiars/anthropologist.json` (SHA-256 `756edbf4d05f86d9ef283b19e2942086c2cd779e03976817b6e275a7d600c1e5`) observado no [replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) declara parent `alshanex_familiars:alshanex_familiars/origin_island` e 12 critérios de domesticação, cada um com trigger `familiarslib:<tipo>_taming`: archmage, cleric, druid, frostling, hunter, illusionist, mage, necromancer, plague, scorcher, summoner e dragoon. Não há critério Bard nem campo `requirements` explícito; a condição do item é o progresso efetivamente concluído pelo servidor, não uma contagem de entidades atualmente invocadas. O recurso não contém `rewards`; não é prova de entrega do orb. Origem do item permanece pendente.

## Disponibilidade no menu criativo

`AFCreativeTab.lambda$static$1(ItemDisplayParameters,Output)V` (corpo SHA-256 `00bdd5a671aa21669332f804fe6ced05e4ea0c0de0752feb87a3435e03055c82`), @75–96: somente se `ItemRegistry.MYSTERIOUS_ORB` não null, resolve holder e chama `Output.accept(ItemLike)`. [Replay exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135). Não é prova de aquisição em sobrevivência. A wiki pública do provider [Items](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items) menciona ausência de receita padrão e possibilidade de receita customizada; não está versionada, portanto apenas corroboração, não prova do publisher 5.1. A busca integral de referências nos três arquivos exatos ainda precisa de replay.

## Fechamento da disponibilidade stock — replay 47897813014

Factory lambda$static$22()Item, corpo f5683f01341b46b9c228d50db18dddffa7d84822ca0eb4da8bebebd4ebe138dc, @11–21 define stack 1, RARE. Registro somente quando isTunesNTomesInstalled; senão holder null. Busca dos nomes literais MYSTERIOUS_ORB/mysterious_orb em todas as classes dos três publishers pinados: somente AFCreativeTab e ItemRegistry, já analisados. Busca dos JSON data/ por mysterious_orb: nenhum resultado; nenhum loot/recipe selecionado contém a identidade. Advancement não concede reward. Não há rota stock de sobrevivência identificada nesses artefatos; menu criativo condicional comprovado. Comandos/receitas externas/datapacks podem conceder o item. Ausência de rota não invalida o contrato de uso. Integração candidata: ação condicional consome um orb e tenta inserir harp/trinket; não presumir sucesso de Inventory.add. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251) (saída ALSHANEX_51_NEXT/RESOURCE/REFERENCE/EVENT_METADATA). Contrato estático concluído, condicionado à dependência opcional.
