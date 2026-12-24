# Merchant Trade Utils — sistema de Ace's Spell Utils 1.2.7.5

**Classe utilitária:** `net.acetheeldritchking.aces_spell_utils.entity.mobs.trading.MerchantTradeUtils` · **Estado:** ✅ contrato estático source-pinned; hook e QA não homologados.

## Registro, ativação e propósito

- Nova classe utilitária introduzida em v1.2.7.5 para facilitar criação de trocas customizadas do Wandering Trader (comerciante ambulante) usando moedas alternativas (não-émeraldas).
- **Sem registro próprio de entidade, loot table ou registry:** expõe duas `static class` internas que estendem `SimpleTrade` do Iron's Spellbooks (`io.redspace.ironsspellbooks.player.AdditionalWanderingTrades.SimpleTrade`). O consumo/registro das trocas ocorre no Iron's ou em datapacks do pack; este artefato apenas fornece os builders.
- **Contrato observável:** dois templates de fábrica para `MerchantOffer` com `ItemCost` comprador/vendedor usando `Item` currency genérico + range aleatório de quantidade (`minEmeralds`..`maxEmeralds`), `tradeCount` (usos), `xp`=0, `priceMultiplier`=0.05F.

## API e causalidade

- `OtherCurrencyBuy(int tradeCount, ItemCost buy, Item currency, int minEmeralds, int maxEmeralds)`: cria oferta onde o **jogador compra** `buy` pagando com `currency` (quantidade aleatória no range). Exemplo: comprar poção pagando com diamantes.
- `OtherCurrencySell(int tradeCount, ItemStack sell, Item currency, int minEmeralds, int maxEmeralds)`: cria oferta onde o **jogador vende** `sell` recebendo `currency` (quantidade aleatória no range). Exemplo: vender livro encantado recebendo esmeraldas/outro item.
- Ambos delegam para `SimpleTrade` do Iron's que por sua vez usa `MerchantOffer` vanilla. `tradeCount` = maxUses; `xp`=0; `priceMultiplier`=0.05F fixos.
- `currency` é `Item` (não `ItemStack`); a stack de pagamento/recebimento é criada internamente com `new ItemStack(currency, random.nextIntBetweenInclusive(minEmeralds, maxEmeralds))`.

## Parâmetros, targeting e custos

- **Mana / cooldown / charges / duração:** N/A — não é spell, não é habilidade de jogador; é fábrica de ofertas de comerciante.
- **Targeting:** N/A — aplica-se ao `WanderingTrader` (ou qualquer `Merchant` que use `AdditionalWanderingTrades` do Iron's) via datapack/registry externo.
- **Efeito autônomo:** nenhum. Apenas simplifica criação de `MerchantOffer` com moeda custom.

## Integração, estado e autoria

- Fonte `AceTheEldritchKing/Aces_Spell_Utils@main` (branch móvel, não fixada; instalação desta versão não demonstrada); JAR publicado `aces_spell_utils-1.2.7.5-1.21.1.jar`, SHA-1 `1890b948a0e4456b8d4df6c501170be03130759a`; Iron's source dependency 3.16.2 versus pack 3.16.4.
- `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`.
- Não homologar como hook mutador; o registro efetivo das trocas no comerciante ambulante depende de datapack/registry do Iron's ou do pack. Observar apenas como utilitário de economia para contratos downstream.

## Reprodução

Fontes oficiais da revisão correspondente ao JAR publicado 1.2.7.5: [MerchantTradeUtils.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/main/src/main/java/net/acetheeldritchking/aces_spell_utils/entity/mobs/trading/MerchantTradeUtils.java). JAR `aces_spell_utils-1.2.7.5-1.21.1.jar`, SHA-1 `1890b948a0e4456b8d4df6c501170be03130759a`. Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; Iron's instalado 3.16.4 versus build Ace 3.16.2; não inferir equivalência binária, linkage ou QA.