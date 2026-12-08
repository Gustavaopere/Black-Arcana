# Tiered Trade

**✅ Contrato técnico estático — despacho de oferta por World Tier.**

## Identidade e proveniência

Provider apotheosis, Apotheosis 8.9.0 / Minecraft 1.21.1 / NeoForge / Java 21. Fonte release `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; JAR físico anteriormente documentado `Apotheosis-1.21.1-8.9.0.jar`, SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada em `d487474675ac20a6fd11491c9e26fc1a031302e0` ainda declara 8.8.0; não inferir versão instalada atual. [Dossiê](../EVIDENCE-8.9.0-WANDERER-TRADES.md). Tipo `apotheosis:tiered_trade`, record affix.trades.TieredTrade(Map<WorldTier,WandererTrade>). Dez templates stock rare_gear com outputs encantados, discriminados individualmente no [dossiê](../EVIDENCE-8.9.0-WANDERER-TRADES.md); parâmetros do dispatcher e encantamentos de outros donos, não dez novos efeitos próprios.

## Ativação, parâmetros, efeitos e custos

CODEC usa WorldTier.mapCodec(WandererTradesRegistry.INSTANCE.elementCodec()) no campo trades. getOffer(Entity,RandomSource):MerchantOffer encontra jogador mais próximo com distância -1 e busca WorldTier. Quando mapa contém listing, devolve diretamente seu getOffer(trader,random), inclusive null; não tenta fallback se listing existente falhar. Sem jogador ou chave do tier, instancia AutomaticAffixTrade com rarities/entries vazios, rare=false e delega; sem jogador essa rota retorna null. isRare():boolean é anyMatch dos listings internos, independente do tier atual. Dez stock mapeiam SUMMIT e PINNACLE com mesma BasicWandererTrade rara; outros tiers podem receber fallback automático mesmo no pool raro. Oito templates condicionais dependem de Apothic Enchanting e/ou Spawners (mod_loaded); dois incondicionais. Cada oferta mapeada tem máximo 1 uso e multiplicador 1; XP e custos por template no dossiê, sem duplicar semântica de encantamentos externos. BasicItemListing.getOffer cria custos de identidade/count com predicado de componentes EMPTY, inclusive equipamentos de entrada; não exige equipamento encantado. Output é stack parametrizado. Sem cooldown, mana ou dano próprio.

## Authority, persistência e interoperabilidade

A oferta é construída no servidor e guardada pelo comerciante; jogador de contexto pode diferir do comprador. Aquisição usa MerchantOffer e não cast, mana, cooldown de perk, dano ou status próprio. A venda é distinta da criação da oferta. Ver preço, seleção, persistência e evento de trade no [dossiê](../EVIDENCE-8.9.0-WANDERER-TRADES.md). Não duplicar geração, pagamento nem entrega. Parâmetros candidatos: seleção, tier, raridade, custos e elegibilidade, sem autorização de mutação. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NO_MUTATION`, fail-closed, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova paridade binária, QA física ou confirmação de overrides.

## Versão declarada 8.8.0 — complemento de fonte

O dispatcher e os dez templates stock mantêm fonte; a chave Capturing apenas mudou de proprietário no gerador, não de resource ID ou nível. Ver [comparação pinada com Placebo 9.9.2](../EVIDENCE-8.9.0-WANDERER-TRADES.md#complemento-diferencial--versão-declarada-880--placebo-992). A divergência de instalação permanece; o certificado ativo 8.8.0 usa a evidência específica acima, sem transferência automática da prova 8.9.0 ou promoção de QA/hook.
