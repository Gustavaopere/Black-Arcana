# Instant Brazier of Search

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:instant_search_brazier` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.instant_search_brazier`. **Interpretação funcional** — Consumível que instala um sinalizador de busca de estruturas com alcance fixado pela configuração.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

Em `use` o cliente consome a interação. `SearchBeaconSummoning.validate` exige ServerPlayer, nenhuma reserva pendente e nenhum sinalizador vivo do mesmo UUID na dimensão, em AABB ±30 milhões XZ e ±2048 Y. Faz pick de 12 blocos sem fluidos. Para bloco, desloca 0,35 na normal sem componente Y negativa e acrescenta 0,05 em Y. Nos outros casos usa olhos + 4,5 na direção de visão. Testa caixa 0,7 × 1,45 × 0,7 em cinco alturas de 0 até +1 em passos de 0,25 sem colisão ou outras entidades não espectadoras. Recalcula a posição no spawn. Só reduz o stack em uma unidade se `addFreshEntity` aceitar, exceto instabuild, e então registra a estatística.

## Efeitos, custos e parâmetros

`InstantSearchBrazierServerConfig.initialRange` padrão 500 blocos, 0–5000, adicional por item = 0. `SearchBeaconEntity.getMaxAcceptedItemCount` limita a uma oferta ou nenhuma quando alcance zero. Sem mana, recarga de magia ou dano direto. O dono usa a mão principal. No estado ocioso, agachar dispensa o sinalizador e a mão normal consulta dicas. `SearchBeaconTargetManager` determina itens válidos via dados. O sinalizador verifica ofertas próximas a cada 4 ticks com margem 0,85. Armado, permite retirar a oferta agachado ou iniciar a busca. `SearchBeaconSearchService` processa até 48 passos por tick. Resultado após pelo menos 60 ticks e conclusão da sessão, com indicação direcional a cada 8 ticks. Devolução por resultado vazio ou sem desconhecidas é piso da metade, zero para a oferta unitária. Ver [Search Beacon](../evocation/search-beacon.md) para a busca compartilhada.

## Autoria, estado e sincronização

A entidade fixa âncora e UUID do jogador e não é salva. Perda do dono, reserva divergente ou distância superior a 32 blocos encerram o uso. Fora de instabuild, `SearchBeaconRefundManager` reserva cópia de uma unidade por dono e UUID da entidade antes do spawn, desfaz a reserva se falhar e a consome ao iniciar a pesquisa. Antes disso, `remove` com dono vivo tenta devolver via drop em destruição ou recuperação no inventário ao descarregar. `resetsSpellCooldownOnCancel` é falso. `InstantSearchBrazierConfigSyncEvents` replica o alcance do tooltip.

## Interoperabilidade

Uma perk de alcance em `summonFromInstantBrazier` precisaria manter o teto do serviço. Mastery só ao aceitar uma pesquisa por UUID, sem contar dicas, reembolso ou indicação periódica. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/magicitem/InstantSearchBrazier.java) · `registry.ItemRegistry.<clinit>` BCI 2126–2137 para `INSTANT_SEARCH_BRAZIER`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.magicitem.InstantSearchBrazier` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `InstantSearchBrazier` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–232
- `InstantSearchBrazierServerConfig` · `InstantSearchBrazierServerConfig define(ModConfigSpec$Builder)` · BCI 0–39

Referência em `gametest/spell/searchbeacon`. Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar alcances 0 e 5000, duas tentativas simultâneas, cancelamento antes e depois da oferta, unload e recuperação.
