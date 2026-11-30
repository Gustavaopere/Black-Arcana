# Second Wind — UNDYING Charm

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`
- Registry ID: `ars_additions:undying_charm`
- Enum / tipo: `CharmRegistry$CharmType.UNDYING` / `Charm` (`ArsNouveauCurio`)
- Capacidade: 1 cargas; custo de recarga: 2000 Source por carga faltante; recarga completa a partir de zero: 2000
- Pedestais do apparatus: totem_of_undying, crying_obsidian, glowstone
- Descrição funcional própria: cancela a morte de um Player uma vez, devolvendo 1 ponto de vida e aplicando regeneração, absorção e resistência ao fogo

## 1. Identidade e proveniência

O nome exibido e o ID são declarações do próprio enum (`getSerializedName()` aplica minúsculas e o sufixo `_charm`); os JSONs `apparatus/{base}.json` e `imbuement_charging/{base}.json` confirmam o ID registrado. A identidade é uma das 12 raízes do JAR citado; callbacks, sobrecargas de Curios e mixins são consumidores da **mesma** raiz (`+0` novas identidades). Texto de descrição oficial: "getDescription" do enum; a frase acima é interpretação documental, não texto do mod.

## 2. Ativação, causalidade e condições

`Charm.handeUndying` (296-308) reage a `LivingDeathEvent` com `UNDYING`. O filtro `$10` (622-629) limita a `entity instanceof Player`; `processCharmEvent` exige charm localizado com carga residual.

Em criativo, `processCharmEvent` retorna após aplicar a `BiFunction` e **não** debita cargas (CharmRegistry offsets 129-139). Guardas de cliente/servidor além do `ServerLevel` explícito em cada lambda não foram verificadas (`NÃO VERIFICADO`).

## 3. Efeitos primários e secundários

`$11` (offsets 574-620): `setHealth(1.0f)`, `removeAllEffects()`, `REGENERATION` com duração `900` ticks e amplificador `1`, `ABSORPTION` `100`/`1`, `FIRE_RESISTANCE` `800`/`0`, `broadcastEntityEvent((byte)35)` e `event.setCanceled(true)`. Custo `1`. `addEffect` tem retorno descartado: aplicação é tentada, aceitação pelo motor `NÃO VERIFICADA`.

Nenhum summon, projétil, dano próprio ou alteração de blocos foi encontrado nesta cadeia. `addEffect`, `setNewDamage`, `setCanceled` e `every` são tentativas/cancelamentos registrados no bytecode; aceitação final em execução não é afirmada.

## 4. Parâmetros e fórmulas exatos

`charges=1`, `costPerCharge=2000` (offsets 233-256); recarga cheia custa `2000` Source. Durações literais em ticks; vida restaurada é literal `1.0f`, não fração máxima. Sem cooldown `every`: o limite é a própria carga única. Alcance/AOE: `N/A` — evento de morte da entidade.

Fórmula de recarga: `getSourceCost(tile) = tile.stack.getDamageValue() * costPerCharge` (`CharmChargingRecipe` offsets 73-84), com `getDamage = uses - charges`. Essa grandeza (Source gasta no Imbuement Chamber) é **distinta** do custo em cargas descrito na seção 2: o débito de carga usa o `int` retornado pela `BiFunction`, a recarga usa `costPerCharge` por ponto de dano exibido. O codec de serialização usa a chave `costPerDamage` com default `10` (`Serializer` offsets 42-52); é o mesmo campo interno `costPerCharge`, não uma segunda grandeza. JSONs de apparatus têm `sourceCost: 0` serializado, portanto nenhum custo de criação é inventado.

## 5. Grafo técnico e consumidores

`LivingDeathEvent` → `Charm.handeUndying` → `$10`/`$11` → `CharmRegistry.processCharmEvent` → `CharmData.use(1)`/`write`. `isEnabled(stack)` exige `charges>0` (CharmRegistry 46-55).

Consumidores comuns: `PlayerInvUtil.findItem` (mão principal → mão secundária → primeiro Curios → inventário normal), `CharmRegistry.isEnabled`, `CharmData.use/set/write` e `CooldownManager.shouldRun` de `common/util`. Arquivos: `Charm.java`, `CharmRegistry.java`, `CharmData.java`, `CharmChargingRecipe.java`, `CharmChargingProvider.java` e os JSONs de receita do JAR.

## 6. Autoria, estado e persistência

Owner caster/target é o `Player` que morreria; atribuição de eventual dano subsequente permanece no motor vanilla. Estado: `CHARM_DATA.charges` no stack, com um único uso antes da recarga no Imbuement Chamber. Evento de entidade `(byte)35` é sincronização vanilla provider-owned; nenhum packet próprio catalogueado.

## 7. Interoperabilidade e design de perks

A janela de intervenção observável é o `LivingDeathEvent` e a lista de efeitos aplicados; `broadcastEntityEvent` é sinal de terceiros, não autorização para duplicar cura. Um perk não deve conceder segunda ressurreição pelo mesmo evento nem ignorar a carga única. `mutating_hook=NOT_VERIFIED`.

Potencial conceitual de alterar esses parâmetros **não** equivale a hook confirmado. `mutation = NO_MUTATION` (fail-closed); `runtime_dispatch = NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura: `sipush 900`, `bipush 100`, `sipush 800` e `iconst_1` confirmados; `setCanceled(true)` e custo `1` no mesmo lambda. QA de ordem de cancelamento e efeitos efetivos pendente.

Auditoria SHA-exata (2026-11-29): [dossiê de contratos nível 2](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md), `javap -p -c -s`/`-v` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` (JDK 21) e leitura read-only dos JSONs do ZIP. Nenhuma config efetiva, QA físico, multiplayer, hook mutador, implementação na main ou universo integral do provider foi verificado.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e não homologa mutação, execução real, config do pack, universo integral do provider nem implementação na main.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:undying_charm` = `UNDYING` no enum de 12 constantes e nos JSONs do JAR SHA-exato. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §1-2 |
| Comportamento | Gatilho, condição e efeito tentado com operandos literais. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §5 |
| Parâmetros e escala | 1 cargas, custo 2000 por falta, limites e janelas documentados. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §2, §4-6 |
| Alvo, área, duração | cancela a morte de um Player uma vez, devolvendo 1 ponto de vida e aplicando regeneração, absorção e resistência ao fogo | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Custo de evento e custo Source de recarga separados; criativo não debita. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §4, §6 |
| Integração e autoridade | Provider-owned; sem duplicação de efeito/custo; nenhum hook homologado. | Esta ficha, seção 7 |
| Grau de validação | Bytecode e JSON SHA-exatos; runtime/QA/config pendentes. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §7 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
