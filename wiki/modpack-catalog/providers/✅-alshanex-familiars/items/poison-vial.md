# Poison Vial

**⚠️ Contrato técnico parcial · Alshanex 5.1 · transformação Druid → Plague Pet comprovada no callback; aquisição e efeitos reais dos setters de progressão pendentes.**

## 1. Identidade e proveniência

Item de transformação de familiar, classe `net.alshanex.alshanex_familiars.item.consumables.PoisonVial`. O inventário binário confirma `data/alshanex_familiars/recipe/alchemist_cauldron/poison_vial.json`; ID de saída/factory a verificar no recurso e registro. Publisher Minecraft 1.21.1 / NeoForge / Java 21, `alshanex_familiars-1.21.1_v5.1.jar` (CF 9681347), SHA-1 `063a3422929d55ff2d96f5a3b4822ef3d933ac8e`, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Class SHA-256 `6c6801693722241dbc71d22d0564571013e7974c828f9c7b4fec7c9f62e1bb99`, code SHA-256 `bcf2c3a37b0286720705f472301ad1b943707beaea804ff55c53c41c36db26b0`. [Modlist e pins](../PUBLISHER-5.1-INVENTORY.md).

## 2. Ativação e targeting

`interactLivingEntity(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResult;`: exige ServerPlayer, DruidPetEntity, summoner resolvido e igual ao jogador (@1–43), familiar no roster por UUID (@52–71). Falha retorna FAIL antes de transformação. Não usa raio/AOE ou spell targeting próprio; é interação de item com entidade, alcance depende da autoridade de interação do host. Não atribuir efeito à tentativa cliente.

## 3. Efeitos, ordem e settlement

Instancia PlaguePetEntity pelo holder PLAGUE_PET no nível do Druid (@94–108). Copia por getters/setters legados armorStacks, healthStacks, enragedStacks, isBlocking (@117–150); transfere ownerUUID, posição, YRot e marca persistência (@157–195). Essas chamadas não demonstram que o componente atual FamiliarConsumableData, valores de magia, resistências ou todos os dados NBT sejam preservados.

Remove UUID anterior do roster e multi-selection Curio, chama handleFamiliarDismissed e descarta Druid (@202–221). Solicita addFreshEntity do Plague Pet (@231); o bytecode observado não mostra ramo condicional sobre o retorno entre a inserção e a leitura do novo UUID. Depois cria NBT do novo pet, adiciona ao roster tamed/summoned e atualiza selected se o antigo era selecionado ou não havia seleção (@237–281). Chama handleFamiliarSummoned @285. A ordem permite distinguir transformação solicitada e inserção aceita; não assumir transação atômica.

Solicita partícula Blastwave com targeting color da escola Nature e tamanho 2 na posição do Druid com Y+0,165 aproximadamente (@290–340). Reduz stack em 1 (@344–345), dispara TAMING_PLAGUE_TRIGGER e sincroniza snapshot (@348–366), retorna SUCCESS. Não declara custo de mana, cooldown próprio ou dano direto. Criativo/alteração de stack pelo host e falhas de inserção exigem validação em jogo; não confundir o efeito com cast de magia Nature.

## 4. Parâmetros e consumidores

| Campo | Prova 5.1 |
|---|---|
| Alvo | Druid próprio resolvido, UUID no roster |
| Saída | PlaguePetEntity nova, EntityRegistry.PLAGUE_PET |
| Custo | shrink(1) no callback; receita de caldeirão existente, conteúdo ainda não decodificado |
| Estado | transferência explícita por quatro getters/setters legados; owner, posição e rotação; não é cópia NBT integral |
| Gatilhos de progressão | TAMING_PLAGUE_TRIGGER e sync.snapshot; IDs exatos do trigger e da saída ainda não selados |

## 5. Interoperabilidade

Owner/UUID, seleção e estado de pet têm authority FamiliarsLib; tipo de saída e sequência de conversão pertencem ao Alshanex. A conversão remove o antigo UUID e cria nova identidade; não atribuir kill, summon de combate ou Mastery automaticamente ao discard ou à mera tentativa de spawn. Identificar transferência efetiva de consumíveis antes de qualquer perk de preservação de atributos.

## 6. Validação e pendências

[CI 47588758355 / job 145889922915](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588758355/job/145889922915) sucesso em `7f2337aaf5a55e6b9e4fc6e0f1445d08d73efa1c`, publisher pinado e método descoberto por referência ao FamiliarAttributesHelper. Reprodução com sonda Switcheroo no HEAD citado. Falta verificar registry e receita, setters/getters legados, criação de NBT/roster e transferência de dados de consumíveis (material para progressão). `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`. Não certificar antes de fechar essas lacunas.
