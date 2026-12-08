# Poison Vial

**✅ Contrato técnico estático · Alshanex 5.1 · transformação Druid → Plague Pet, consumíveis e aquisição stock SHA-exatos.**

## 1. Identidade e proveniência

Item de transformação de familiar, classe `net.alshanex.alshanex_familiars.item.consumables.PoisonVial`. O inventário binário confirma `data/alshanex_familiars/recipe/alchemist_cauldron/poison_vial.json`; ID `alshanex_familiars:poison_vial`, ItemRegistry.<clinit> @453–464, lambda factory @456 vinculado a PoisonVial.<init>()V (stack máximo 16, UNCOMMON). EntityRegistry.<clinit> @158–168 registra `alshanex_familiars:plague_pet`. Publisher Minecraft 1.21.1 / NeoForge / Java 21, `alshanex_familiars-1.21.1_v5.1.jar` (CF 9681347), SHA-1 `063a3422929d55ff2d96f5a3b4822ef3d933ac8e`, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Class SHA-256 `6c6801693722241dbc71d22d0564571013e7974c828f9c7b4fec7c9f62e1bb99`, code SHA-256 `bcf2c3a37b0286720705f472301ad1b943707beaea804ff55c53c41c36db26b0`. [Modlist e pins](../PUBLISHER-5.1-INVENTORY.md).

## 2. Ativação e targeting

`interactLivingEntity(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResult;`: exige ServerPlayer, DruidPetEntity, summoner resolvido e igual ao jogador (@1–43), familiar no roster por UUID (@52–71). Falha retorna FAIL antes de transformação. Não usa raio/AOE ou spell targeting próprio; é interação de item com entidade, alcance depende da autoridade de interação do host. Não atribuir efeito à tentativa cliente.

## 3. Efeitos, ordem e settlement

Instancia PlaguePetEntity pelo holder PLAGUE_PET no nível do Druid (@94–108). Copia por getters/setters legados armorStacks, healthStacks, enragedStacks, isBlocking (@117–150); transfere ownerUUID, posição, YRot e marca persistência (@157–195). A prova complementar do FamiliarsLib 2.1 fecha os getters: getCurrentBonus(pet,tipo) lê getConsumableData/getValue; os setters obtêm o acumulado do novo UUID e chamam ConsumableData.setValue, clamp 0..255. setIsBlocking traduz boolean para 0/1; getIsBlocking verifica BLOCKING > 0. Os quatro setters chamam updateConsumableData; servidor reaplica os modificadores de consumível. ARMOR = valor ADD_VALUE, HEALTH = valor/100 ADD_MULTIPLIED_BASE, ENRAGED = 0,5 × valor ADD_VALUE ao dano de ataque; bloqueio é booleano. Não há cópia explícita de spell power/resist ou NBT integral; não assumir seus defaults da nova entidade sem prova.

Remove UUID anterior do roster e multi-selection Curio, chama handleFamiliarDismissed e descarta Druid (@202–221). Solicita addFreshEntity do Plague Pet (@231); o bytecode observado não mostra ramo condicional sobre o retorno entre a inserção e a leitura do novo UUID. Depois cria NBT do novo pet (FamiliarManager.createFamiliarNBT: saveWithoutId, id, FamiliarConsumableIntegration.saveConsumableData do acumulado em cache, trim), adiciona ao roster tamed/summoned e atualiza selected se o antigo era selecionado ou não havia seleção (@237–281). Chama handleFamiliarSummoned @285. A ordem permite distinguir transformação solicitada e inserção aceita; não assumir transação atômica.

Solicita partícula Blastwave com targeting color da escola Nature e tamanho 2 na posição do Druid com Y+0,165 aproximadamente (@290–340). Reduz stack em 1 (@344–345), dispara TAMING_PLAGUE_TRIGGER e sincroniza snapshot (@348–366), retorna SUCCESS. Não declara custo de mana, cooldown próprio ou dano direto. Criativo/alteração de stack pelo host e falhas de inserção exigem validação em jogo; não confundir o efeito com cast de magia Nature.

## 4. Parâmetros e consumidores

| Campo | Prova 5.1 |
|---|---|
| Alvo | Druid próprio resolvido, UUID no roster |
| Saída | PlaguePetEntity nova, EntityRegistry.PLAGUE_PET |
| Custo | shrink(1) no callback; caldeirão: spider_fang + amount 1000 de irons_spellbooks:potion com bottle regular e minecraft:strong_poison; byproduct poison_vial, results [] |
| Estado | transferência explícita por quatro getters/setters legados; owner, posição e rotação; não é cópia NBT integral |
| Gatilhos de progressão | TAMING_PLAGUE_TRIGGER e sync.snapshot; saída alshanex_familiars:plague_pet; trigger identificado pelo holder nativo, não inferir ID de registro |

## 5. Interoperabilidade

Owner/UUID, seleção e estado de pet têm authority FamiliarsLib; tipo de saída e sequência de conversão pertencem ao Alshanex. A conversão remove o antigo UUID e cria nova identidade; não atribuir kill, summon de combate ou Mastery automaticamente ao discard ou à mera tentativa de spawn. A transferência de ARMOR, HEALTH, ENRAGED e BLOCKING é demonstrada; os demais acumulados não são copiados por esse callback.

## 6. Validação e pendências

[CI 47588758355 / job 145889922915](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588758355/job/145889922915) sucesso em `7f2337aaf5a55e6b9e4fc6e0f1445d08d73efa1c`, publisher pinado e método descoberto por referência ao FamiliarAttributesHelper. Reprodução com sonda Switcheroo no HEAD citado. [Replay complementar 47596409251](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754) fecha registry, recipe SHA-256 `9016264ee58fef2e22392cfb0a49b1a84fcb11e74ddd6fa4f49e5b6375d64dd4`, getters/setters e transferência. [Dossiê](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md) e [selo do altar](../EXACT-5.1-RITUAL-ALTAR.json) sustentam a cadeia de dados. O retorno de addFreshEntity não autoriza afirmar sucesso físico nem atomicidade. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Aquisição do reagente Spider Fang — replay 48068088508

O JAR publisher 5.1 contém o modificador stock `data/alshanex_familiars/loot_modifiers/entity_loot/spider_loot.json` (SHA-256 `f9ff60f8a6d145b8b07011d6c87a42c676108ac764a0d069b6d0129cd141d256`), incluído em global_loot_modifiers.json (SHA-256 `a72375e00b9a5d856b00d3d78223fcf8f533dac9f3834155c7411d9310ac602d`). Tipo `irons_spellbooks:append_loot`; filtro de tabela `minecraft:entities/cave_spider`, não todas as aranhas. Referencia `alshanex_familiars:entities/additional_spider_loot`, SHA-256 `208b4a86153559649158798219a7b02ae7e0803dd4aca3ba32cc1203c3112722`: pool com uma rolagem, zero bonus_rolls, killed_by_player, chance sem Looting 0,20 e curva linear encantada 0,25 + 0,05 × (nível − 1); única entrada Spider Fang. São valores declarativos do loot, não resultado garantido, e a avaliação final pertence ao host/engine. Factory lambda$static$21 é Item simples stack 64 COMMON sem componente alimentar; PlaguePetEntity não redefine isFood e a base exige FAMILIAR_FOOD (ver [reconciliação](../EXACT-5.1-DISCOVERY-ROSTER.md#reconciliação-residual--replay-48068088508-08122026)). Portanto a afirmação editorial de alimento não demonstra cura stock da 5.1. Não contar ingrediente como novo cast ou novo efeito. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48068088508/job/147483326258).
