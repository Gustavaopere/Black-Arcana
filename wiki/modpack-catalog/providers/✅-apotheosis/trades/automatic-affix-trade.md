# Automatic Affix Trade

**✅ Contrato técnico estático — oferta de afixos com custo derivado.**

## Identidade e proveniência

Provider apotheosis, Apotheosis 8.9.0 / Minecraft 1.21.1 / NeoForge / Java 21. Fonte release `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; JAR físico anteriormente documentado `Apotheosis-1.21.1-8.9.0.jar`, SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada em `d487474675ac20a6fd11491c9e26fc1a031302e0` ainda declara 8.8.0; não inferir versão instalada atual. [Dossiê](../EVIDENCE-8.9.0-WANDERER-TRADES.md). Tipo `apotheosis:automatic_affix_trade`, classe `affix.trades.AutomaticAffixTrade`. Dez recursos stock apotheosis:affix/automatic_1 a automatic_10 no registry wanderer_trades são idênticos por blob Git, não dez algoritmos.

## Ativação, condições e efeitos

`getOffer(Entity,RandomSource):MerchantOffer` retorna null no cliente ou sem jogador encontrado por `getNearestPlayer(trader,-1)`. `GenContext.forPlayer(rand,player)` usa tier, luck, dimensão, biome da posição do jogador e stages, com RNG recebido. Com entries vazias, sorteia raridade pelo pool informado e chama `LootController.createRandomLootItem`; este seleciona entrada contextual e retorna stack vazia quando não há entrada. Raridade null recai sobre raridades da entrada. Com entries explícitas, ignora holders não bound (log), pesa restantes por tier/luck, chama `WeightedRandom.getRandomItem(...).get()` sem proteção de Optional vazio (não prometer retorno null nesse ramo), usa raridades da entrada se conjunto de raridades vazio e chama `createLootItem(entry.stack(),rarity,ctx)`. Nesse ramo não há filtro explícito adicional de constraints da entrada. Categoria NONE pode retornar stack sem afixos; ausência de afixos após regras também não garante rejeição. Ver [pool de loot](../EVIDENCE-8.9.0-AFFIX-LOOT-POOLS.md) e [raridades](../rarities/INDEX.md). Stack vazia cancela oferta; stack não vazia recebe componente persistente `apotheosis:from_trader=true`, não prova compra efetuada.

## Parâmetros e custo

Codec: rarities default vazio, entries obrigatório, rare default false. getRepairMaterial(ItemStack):ItemStack seleciona primeiro stack do repair ingredient de TieredItem ou ArmorItem, ou oak_planks se e somente se ShieldItem for Items.SHIELD; demais classes e lista vazia resultam EMPTY e oferta descartada após geração. Não assume suporte a bow/crossbow, trident, shears ou escudos de outros mods. Material não é sorteado. Preço base: cinco itens do material (somente identidade do item no ItemCost) e 7*ordinal(tier)+1 esmeraldas: Haven 1, Frontier 8, Ascent 15, Summit 22, Pinnacle 29. MerchantOffer máximo 1 uso, XP comerciante 100 e priceMultiplier 1. Flag rare classifica listing; dez stock têm entries=[], rarities e rare omitidos. Sem garantia de afixo específico ou oferta em cada geração.

## Authority, persistência e interoperabilidade

A oferta é construída no servidor e guardada pelo comerciante; jogador de contexto pode diferir do comprador. Aquisição usa MerchantOffer e não cast, mana, cooldown de perk, dano ou status próprio. A venda é distinta da criação da oferta. Ver preço, seleção, persistência e evento de trade no [dossiê](../EVIDENCE-8.9.0-WANDERER-TRADES.md). Não duplicar geração, pagamento nem entrega. Parâmetros candidatos: seleção, tier, raridade, custos e elegibilidade, sem autorização de mutação. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NO_MUTATION`, fail-closed, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova paridade binária, QA física ou confirmação de overrides.

## Versão declarada 8.8.0 — complemento de fonte

O codec, a fórmula de preço e os dez JSONs stock mantêm a fonte; composição de loot ainda depende da versão e dos pools carregados. Ver [comparação pinada com Placebo 9.9.2](../EVIDENCE-8.9.0-WANDERER-TRADES.md#complemento-diferencial--versão-declarada-880--placebo-992). A divergência de instalação permanece; o certificado ativo 8.8.0 usa a evidência específica acima, sem transferência automática da prova 8.9.0 ou promoção de QA/hook.
