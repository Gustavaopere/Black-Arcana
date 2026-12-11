# Tarantula Hawk Elytra

**Estado:** ✅ COMPLETE_PERK_READY — contrato técnico estático N2 certificado; hook NOT_VERIFIED; QA NOT_TESTED.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:tarantula_hawk_elytra`.
- Registro binário: AMItemRegistry.<clinit> @1856–1867; factory $87.
- Classes/declaracões relevantes: ItemTarantulaHawkElytra 60057b61d4bb6604bbadc9384f2d5f2a69f4e37ca0343396433375b7bfa3a493; use, canElytraFly, elytraFlightTick, isUsable.

## Comportamento e escopo

Equipamento de voo com callbacks próprios; disposição anterior registra mobilidade. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver slot, duração/desgaste, condicionais de voo e delegação ao host. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato observado no binário — voo e desgaste

Factory `$87` Code `431221c78a1bd5fbb79ebff2b26e91793cc687a7cf324a7116d6be660c9ee2d1`: durabilidade declarada 800, UNCOMMON, AMCompat.glider, material TARANTULA_HAWK_ELYTRA. `canElytraFly` Code `e464673af3ff3265008063f13a17dd811720825c1569bc3d66e364aa19091198` delega a `isUsable`, Code `955c93786f2a35740cf6053e694634b40d3af1b110aa794bf91a27a04f0d3e9a`: damageValue < maxDamage-1. `elytraFlightTick(ItemStack,LivingEntity,I)Z` Code `46e283431bdc908590099a75ab5a34938d0287fdce3a56d59c44b20757375fc0`: somente servidor, quando (flightTicks+1)%20==0, solicita AMCompat.hurtAndBreak(1, CHEST); retorna true. `use` delega a ArmorItem.use. Não é consumo fixo de durabilidade efetiva na presença de modificadores; falta dispatch de voo host, helper glider e material/atributos. Sem afirmar autonomia total ou velocidade de voo.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeções binárias, sem executar jogo. Estado permanece PARTIAL; `NO_MUTATION`.

### Fronteira de voo e desgaste do host
AMCompat.glider Code `f99858239d4e38fd12a7d76d1d7ffce3bd311a43bc78a96befa18329790f7b28` retorna o mesmo Properties, sem mutação; não inferir componente glider adicionado por esse helper. AMCompat.hurtAndBreak(ItemStack,int,LivingEntity,EquipmentSlot) Code `870778373dab78e7e25a506cb5d2ce62ed155a42a0bc501490a24f07b0b29cd7` delega diretamente ao ItemStack.hurtAndBreak. LivingEntity.updateFallFlying Code `37b50119e33a1975a83a3afafdd3c77628b9cf9cb36371d61d8ab783eb03f000`: usa shared flag 7; fora do solo, não passageiro, sem levitação; stack CHEST deve passar canElytraFly e elytraFlightTick; servidor atualiza flag. Receita 2 wings + elytra, SHA `b298234d828a2f19e45a941c3895bd0c95d0cd20de024dc12ec67f9f8fc3edf6`; reparo via tag wing_fragment SHA `ba6b40253875b12b0ecda7fed34b92e65b575dcf60c012022d8925a8aaf8653f`. Restam dispatch ItemStack→item, início de voo e componentes/atributos. PARTIAL.

**Evidência complementar SHA-exata:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`; ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Ambos conferidos novamente. Publisher 2.1.13; host NeoForge 21.1.250; análise estática, NO_MUTATION.

### Callbacks de equipamento e reparo

ItemTarantulaHawkElytra.getEquipmentSlot(ItemStack) Code `0e014c15c479e0fdbdcb5deda857ab9c87901dba87baeca24b40de6495d29d55` retorna CHEST. isValidRepairItem(ItemStack,ItemStack) Code `7c74111f223b71fc5d09d9ae14a7253726b59ea7e9d9dbe387847ce57a17b85a` compara identidade do item reparador com supplier TARANTULA_HAWK_WING_FRAGMENT; prevalece sobre inferência de tag do material. Construtor Code `049a1abc63966335b176bcca9430e0b6fbbb7776a08f6fba913a07b4335591ff` delega ArmorItem(holder,CHESTPLATE,Properties); use Code `7ce65a17367e9c1f52a892a1a7bdb86ee8ae5a0531fcc227d2ca0094f245b1c5` delega ArmorItem.use. O método de stack não foi encontrado como declaração de ItemStack na coleta host; investigar interface IItemStackExtension para comprovar despacho ao item. Não afirmar que a ausência de declaração elimina o voo.

**Proveniência complementar SHA-exata:** CI 47918608043, jobs 146975207595 e 146975206938 SUCCESS em 9983081318997e2204aa4949ca704208eb137bb5; artifact 16103377590, interoperability-followup.json SHA-256 `89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b`, ZIP `bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418`; artifact host 16104243280, host-followup.json SHA-256 `85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394`, ZIP `0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce`. Hashes conferidos. Publisher 2.1.13 e host NeoForge 21.1.250; reproduzir --interoperability-followup-output / --host-followup-output no HEAD citado. PARTIAL, NO_MUTATION, QA NOT_TESTED.


### Despacho host confirmado

IItemStackExtension.canElytraFly(LivingEntity)Z Code `edc4af406e2eebd5fb9979cbdcff7d02bb869ea7202dbab2d844dc164a396cfc`: self→ItemStack, getItem, invocação virtual Item.canElytraFly(stack,entity). IItemStackExtension.elytraFlightTick(LivingEntity,I)Z Code `79f2e5cbd16d5749e2c270077b83ce45c2c2428da3000a0f132f5f94924f7dc2`: invocação virtual Item.elytraFlightTick. O callsite de LivingEntity.updateFallFlying documentado acima despacha ao override do item; início de voo e física são do host, não efeitos próprios da elytra. ArmorItem.<init> Code `b72cdcfb00a098e784090c51455f597af15b8afde5efe90ad4fd70551930c18a` grava material/type, registra dispenser e supplier memoizado de atributos; não atribuir valores sem inicialização exata do material TARANTULA_HAWK_ELYTRA. PARTIAL até fechar esses valores e início do voo.

**Reprodução SHA-exata:** CI 47954261456, jobs 147100069365 e 147100069925 SUCCESS em `480dabbd09aace386169acf0d141bde3c3cad0a1`; artifact 16119989835, interoperability-followup.json SHA-256 `c2ba55a34c271805c3146e9b585a2f2c0894b3cf98093d20151ef1dcd5f32c9f`, ZIP `0a3275c218a63dcb1fb837392f1f20e854bce6c4c2f517e7fb4ead4220437e23`; host artifact 16121505312, host-followup.json SHA-256 `7ae911aee9a75715ac74ff58e01de4510f00905d675de9bacf9dd3a25218a6a0`, ZIP `7bc0325c54f64a885c56b47a29359f96a3bf19c361e3db41d34ba501b31c5ff8`. Hashes ZIP/JSON recalculados; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, host NeoForge 21.1.250. Reproduzir --interoperability-followup-output / --host-followup-output. QA NOT_TESTED, hook NOT_VERIFIED, NO_MUTATION.


### Fechamento N2 — material e limites do equipamento

AMItemRegistry.<clinit>()V @380–416 (desmontagem integral do JAR exato): TARANTULA_HAWK_ELYTRA_MATERIAL recebe AMArmorMaterial nome tarantula_hawk_elytra, fator 50, array defesa [3,3,3,3], encantabilidade 5, ARMOR_EQUIP_LEATHER e toughness 0. Construtor AMArmorMaterial inicializa knockbackResistance=0; holder usa ordinal do tipo; CHESTPLATE ordinal 1, base durabilidade 16 (prova host acima). Defesa nominal do slot 3, toughness 0, knockback 0, capacidade declarada pelo factory 800 (50×16 é consistente). Não inferir atributos efetivos após encantamentos/modificadores. `isValidRepairItem` compara identidade do wing fragment. Item não implementa produtor próprio de input/estado inicial do voo: a mecânica específica é a elegibilidade e solicitação de desgaste no ciclo host, cujo despacho foi fechado nas seções anteriores. Autoridade host para start, física, velocidade, colisão, custos vanilla e atributos efetivos; nenhum impulso adicional, custo de mana ou targeting próprio no código provider. Perks podem observar o slot, a margem damageValue<maxDamage−1, o callback de desgaste e material, sem promover hook nem duplicar durability tick. `NO_MUTATION`, QA físico NOT_TESTED. Fechamento restrito à mecânica deste equipamento, não ao sistema vanilla inteiro.

Artefato histórico exato [CI 36949047824](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824), HEAD `59cb7ffaba397a84f64d047be4b51096e5a392e7`, artifact 11202548934, ZIP SHA-256 `e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d` recalculado; `javap-all-item-bytecode.txt` SHA-256 `16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07`, `javap-all-block-signatures.txt` SHA-256 `fbcb13e86a4efb7829c2909f413acc5fa288e6574994493e993968b663453330`, `javap-semantic-seams.txt` SHA-256 `d823c5f5820255f63afd81478f89a403b2016e7945a06de32d4d6ea868e18609`, `recipes-json.txt` SHA-256 `311985e03f41e5d5c2b3a01629f2d09c25e32f88c9e245b54b420bca355a64e3`, todos recalculados. Publisher 2.1.13, Minecraft 1.21.1 NeoForge, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Proveniência: [auditoria exata](../EXACT-2.1.13-ARTIFACT-AUDIT.md); não inferir igualdade física atual.
