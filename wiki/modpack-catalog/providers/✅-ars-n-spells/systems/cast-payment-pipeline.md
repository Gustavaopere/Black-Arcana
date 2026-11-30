# Pipeline de pagamento de cast

**Estado 3.4.3:** ✅ contrato técnico estático certificado no JAR SHA-exato. É o subsistema de assentamento de custo, não uma magia.

## Contrato técnico estático — 3.4.3

1. **Identidade e proveniência:** raiz `com.otectus.arsnspells.casting.IronsCastLifecycle`, com `AlternativePayment`, `ArsCastPayments`, `IronsCastPayments`, `NativePayment`, `QuoteService`, `CastLedger`, `PaymentRecovery`, `PaymentTimeline`, `TransactionSnapshot`. Provider `ars_n_spells` 3.4.3, SHA-1 `540b166576e47c5995e52b1389471846eecf881d`. Evidência: [EXACT-BINARY-3.4.3.md](../EXACT-BINARY-3.4.3.md), seções 3 e 4.

2. **Ativação, causalidade e condições:** `QuoteService` produz um `CostQuote` imutável; o cast consulta `CastingAuthority`, `RequestAdmission` e `PaymentOpenFailurePolicy` antes de abrir o pagamento. `IronsCastLifecycle` mantém `Frame`/`Session` por cast e trata `PaymentRefused`. `AlternativePayment` oferece pernas (`Leg`) alternativas com `Result`/`Outcome` próprios. A recusa fecha a sessão sem aplicar efeito no host e sem débito duplicado.

3. **Efeitos primários e secundários:** debita uma vez no boundary nativo final, suprimindo o débito nativo substituído; `PaymentRecovery` lida com débito/refundo e `PaymentTimeline` registra a sequência. Não há dano, cura ou efeito de mundo nesta raiz — ela determina **se e quanto** o cast é pago.

4. **Parâmetros e fórmulas exatos:** `cross_cast_cost_multiplier` default `1.25`, faixa `0.5..5.0` (javap 2060–2065), aplicado ao custo antes da dedução via `BridgeManager`. `conversion_policy` default `flat_legacy` e `RoundingRule`/`ConversionKind` definem conversão e arredondamento. `Dual-cost` em modo `separate` usa `dual_cost_ars_percentage`/`dual_cost_iss_percentage` default `0.5` cada (javap 1048–1062). Nenhuma fórmula adicional foi inferida além das callsites observadas.

5. **Grafo técnico e consumidores:** `CrossCastingHandler.onArsSpellCost(SpellCostCalcEvent)` → `QuoteService`/`QuotePolicy` → `CastingAuthority`/`RequestAdmission` → `AlternativePayment` → `IronsCastLifecycle` → `IronsCastPayments`/`ArsCastPayments`/`NativePayment` → `BridgeManager` → host. `CastLedger.BridgeResourceAccess` e `TransactionSnapshot` registram assentamento; `mixin.irons.MixinIronsCastPayment`, `MixinIronsCastTicker` e `MixinIronsCastValidation` são os pontos de integração no host.

6. **Autoria, estado e persistência:** `Frame`/`Session` são estado de cast em memória; `AttemptLedger`/`AttemptState` e `TransactionSnapshot` registram tentativas e estágios. `PaymentRecovery` pode reverter débito conforme política do provider. Persistência de longo prazo e reconciliação após crash não foram verificadas (`NÃO VERIFICADO`).

7. **Interoperabilidade e design de perks:** custo, multiplicador, política e arredondamento são pontos de leitura. Black Arcana não deve re-debitar, refundar após commit ou recalcular a cotação de um cast já assentado. `NO_MUTATION`/`mutating_hook=NOT_VERIFIED`/fail-closed; perks de custo devem atuar apenas em boundary provider homologado no futuro.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c -constants com.otectus.arsnspells.casting.IronsCastLifecycle`, `...casting.AlternativePayment`, `...casting.PaymentRecovery`, `...casting.QuoteService`, `...casting.CastLedger`; `AnsConfig` 3.4.3 linhas 1048–1062 e 2060–2065; dossiê 3.4.3. Config efetiva, concorrência de cast e QA em cliente real `NOT_TESTED`.
