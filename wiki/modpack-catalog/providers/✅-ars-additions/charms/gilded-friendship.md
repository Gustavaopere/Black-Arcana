# Gilded Friendship — GOLDEN Charm

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`
- Registry ID: `ars_additions:golden_charm`
- Enum / tipo: `CharmRegistry$CharmType.GOLDEN` / `Charm` (`ArsNouveauCurio`)
- Capacidade: 1000 cargas; custo de recarga: 5 Source por carga faltante; recarga completa a partir de zero: 5000
- Pedestais do apparatus: golden_helmet, golden_chestplate, golden_leggings, golden_boots, gilded_blackstone
- Descrição funcional própria: torna piglins neutralizados e cancela o gatilho de raiva; o desvio de alvo de Piglin Brute consome 10 cargas por janela de 20 ticks

## 1. Identidade e proveniência

O nome exibido e o ID são declarações do próprio enum (`getSerializedName()` aplica minúsculas e o sufixo `_charm`); os JSONs `apparatus/{base}.json` e `imbuement_charging/{base}.json` confirmam o ID registrado. A identidade é uma das 12 raízes do JAR citado; callbacks, sobrecargas de Curios e mixins são consumidores da **mesma** raiz (`+0` novas identidades). Texto de descrição oficial: "getDescription" do enum; a frase acima é interpretação documental, não texto do mod.

## 2. Ativação, causalidade e condições

`makesPiglinsNeutral(entity)` (210-216) checa somente `CharmRegistry.isEnabled(GOLDEN, entity)`, sem custo. `PiglinAiMixin.angerNearbyPiglins` (offsets 10-45) exige flag `true` e lista de piglins não vazia; `PiglinBruteAiMixin.modifyTarget` (10-49) filtra o `Optional` por `processCharmEvent`.

Em criativo, `processCharmEvent` retorna após aplicar a `BiFunction` e **não** debita cargas (CharmRegistry offsets 129-139). Guardas de cliente/servidor além do `ServerLevel` explícito em cada lambda não foram verificadas (`NÃO VERIFICADO`).

## 3. Efeitos primários e secundários

`PiglinAiMixin` `$1` chama `CallbackInfo.cancel()` e retorna custo `1` (sem throttle). `PiglinBruteAiMixin` `$2` devolve `false` para alvo com GOLDEN ativo, removendo-o do alvo; `$1` retorna `every(GOLDEN, 20, entity, 10)`. O `makesPiglinsNeutral` puro não debita carga.

Nenhum summon, projétil, dano próprio ou alteração de blocos foi encontrado nesta cadeia. `addEffect`, `setNewDamage`, `setCanceled` e `every` são tentativas/cancelamentos registrados no bytecode; aceitação final em execução não é afirmada.

## 4. Parâmetros e fórmulas exatos

`charges=1000`, `costPerCharge=5` (offsets 417-448); recarga cheia `5000`, mas o custo do desvio de Brute é literal `10`, não `5`. Janela `20` ticks apenas no ramo Brute. Alcance/AOE: `N/A` — AI de piglins, sem geometria própria no provider.

Fórmula de recarga: `getSourceCost(tile) = tile.stack.getDamageValue() * costPerCharge` (`CharmChargingRecipe` offsets 73-84), com `getDamage = uses - charges`. Essa grandeza (Source gasta no Imbuement Chamber) é **distinta** do custo em cargas descrito na seção 2: o débito de carga usa o `int` retornado pela `BiFunction`, a recarga usa `costPerCharge` por ponto de dano exibido. O codec de serialização usa a chave `costPerDamage` com default `10` (`Serializer` offsets 42-52); é o mesmo campo interno `costPerCharge`, não uma segunda grandeza. JSONs de apparatus têm `sourceCost: 0` serializado, portanto nenhum custo de criação é inventado.

## 5. Grafo técnico e consumidores

`Charm.makesPiglinsNeutral` → `CharmRegistry.isEnabled`; `PiglinAiMixin`/`PiglinBruteAiMixin` → `CharmRegistry.processCharmEvent` → `getCharm` → (`every` no Brute) → `CharmData`.

Consumidores comuns: `PlayerInvUtil.findItem` (mão principal → mão secundária → primeiro Curios → inventário normal), `CharmRegistry.isEnabled`, `CharmData.use/set/write` e `CooldownManager.shouldRun` de `common/util`. Arquivos: `Charm.java`, `CharmRegistry.java`, `CharmData.java`, `CharmChargingRecipe.java`, `CharmChargingProvider.java` e os JSONs de receita do JAR.

## 6. Autoria, estado e persistência

A entidade agressora é o piglin/Brute vanilla; o charm altera apenas a decisão de AI. Estado: `CHARM_DATA.charges`; nenhuma marca persistente em piglins. `N/A` para dano e teleporte.

## 7. Interoperabilidade e design de perks

Pontos observáveis: `makesPiglinsNeutral`, `CallbackInfo.cancel()` e o filtro de `Optional`. São mixins provider-owned, não hooks homologados para Black Arcana. Um perk não deve tornar piglins neutros sem o charm nem duplicar o custo 10 do Brute. `mutating_hook=NOT_VERIFIED`.

Potencial conceitual de alterar esses parâmetros **não** equivale a hook confirmado. `mutation = NO_MUTATION` (fail-closed); `runtime_dispatch = NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura: `iconst_1` em `$1` do PiglinAi e `bipush 10` em `$1` do PiglinBrute confirmados; `WixieCharmMixin` foi examinado e é alheio a estes efeitos. AI efetiva e config de dificuldade `NÃO VERIFICADAS`.

Auditoria SHA-exata (2026-11-29): [dossiê de contratos nível 2](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md), `javap -p -c -s`/`-v` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` (JDK 21) e leitura read-only dos JSONs do ZIP. Nenhuma config efetiva, QA físico, multiplayer, hook mutador, implementação na main ou universo integral do provider foi verificado.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e não homologa mutação, execução real, config do pack, universo integral do provider nem implementação na main.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:golden_charm` = `GOLDEN` no enum de 12 constantes e nos JSONs do JAR SHA-exato. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §1-2 |
| Comportamento | Gatilho, condição e efeito tentado com operandos literais. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §5 |
| Parâmetros e escala | 1000 cargas, custo 5 por falta, limites e janelas documentados. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §2, §4-6 |
| Alvo, área, duração | torna piglins neutralizados e cancela o gatilho de raiva; o desvio de alvo de Piglin Brute consome 10 cargas por janela de 20 ticks | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Custo de evento e custo Source de recarga separados; criativo não debita. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §4, §6 |
| Integração e autoridade | Provider-owned; sem duplicação de efeito/custo; nenhum hook homologado. | Esta ficha, seção 7 |
| Grau de validação | Bytecode e JSON SHA-exatos; runtime/QA/config pendentes. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §7 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
