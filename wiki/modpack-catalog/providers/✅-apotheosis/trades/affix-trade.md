# Affix Trade

**✅ Contrato técnico estático — codec de oferta com preço explícito.**

## Identidade e proveniência

Provider apotheosis, Apotheosis 8.9.0 / Minecraft 1.21.1 / NeoForge / Java 21. Fonte release `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; JAR físico anteriormente documentado `Apotheosis-1.21.1-8.9.0.jar`, SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada em `d487474675ac20a6fd11491c9e26fc1a031302e0` ainda declara 8.8.0; não inferir versão instalada atual. [Dossiê](../EVIDENCE-8.9.0-WANDERER-TRADES.md). Tipo registrado `apotheosis:affix_trade` no WandererTradesRegistry de Placebo; classe `affix.trades.AffixTrade`. Sem instância nos 36 JSONs stock 8.9.0 consultados por conteúdo/blob; codec disponível a datapacks, não presumir oferta instalada.

## Ativação, condições e efeitos

`getOffer(Entity,RandomSource):MerchantOffer` retorna null no cliente ou sem jogador encontrado por `getNearestPlayer(trader,-1)`. `GenContext.forPlayer(rand,player)` usa tier, luck, dimensão, biome da posição do jogador e stages, com RNG recebido. Com entries vazias, sorteia raridade pelo pool informado e chama `LootController.createRandomLootItem`; este seleciona entrada contextual e retorna stack vazia quando não há entrada. Raridade null recai sobre raridades da entrada. Com entries explícitas, ignora holders não bound (log), pesa restantes por tier/luck, chama `WeightedRandom.getRandomItem(...).get()` sem proteção de Optional vazio (não prometer retorno null nesse ramo), usa raridades da entrada se conjunto de raridades vazio e chama `createLootItem(entry.stack(),rarity,ctx)`. Nesse ramo não há filtro explícito adicional de constraints da entrada. Categoria NONE pode retornar stack sem afixos; ausência de afixos após regras também não garante rejeição. Ver [pool de loot](../EVIDENCE-8.9.0-AFFIX-LOOT-POOLS.md) e [raridades](../rarities/INDEX.md). Stack vazia cancela oferta; stack não vazia recebe componente persistente `apotheosis:from_trader=true`, não prova compra efetuada.

## Parâmetros e custo

Codec: input_1:ItemCost obrigatório; input_2:Optional<ItemCost>; rarities:Set<LootRarity> default vazio; entries:List<DynamicHolder<AffixLootEntry>> obrigatório inclusive quando vazio; rare:boolean default false. Constrói MerchantOffer(price,price2,affixItem,1,100,1): máximo 1 uso, 100 XP de comerciante (não XP entregue ao jogador), multiplicador de preço 1. isRare() devolve flag armazenada. unwrap(DynamicHolder):AffixLootEntry resolve ou retorna null com log.

## Authority, persistência e interoperabilidade

A oferta é construída no servidor e guardada pelo comerciante; jogador de contexto pode diferir do comprador. Aquisição usa MerchantOffer e não cast, mana, cooldown de perk, dano ou status próprio. A venda é distinta da criação da oferta. Ver preço, seleção, persistência e evento de trade no [dossiê](../EVIDENCE-8.9.0-WANDERER-TRADES.md). Não duplicar geração, pagamento nem entrega. Parâmetros candidatos: seleção, tier, raridade, custos e elegibilidade, sem autorização de mutação. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NO_MUTATION`, fail-closed, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova paridade binária, QA física ou confirmação de overrides.

## Versão declarada 8.8.0 — complemento de fonte

O codec e os registros têm a mesma fonte nas duas releases; a igualdade não garante o mesmo equipamento gerado por outros pools/afixos. Ver [comparação pinada com Placebo 9.9.2](../EVIDENCE-8.9.0-WANDERER-TRADES.md#complemento-diferencial--versão-declarada-880--placebo-992). A divergência de instalação permanece; o certificado ativo 8.8.0 usa a evidência específica acima, sem transferência automática da prova 8.9.0 ou promoção de QA/hook.
