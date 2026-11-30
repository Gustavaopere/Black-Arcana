# Unyielding Magic — DISPEL_PROTECTION Charm

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`
- Registry ID: `ars_additions:dispel_protection_charm`
- Enum / tipo: `CharmRegistry$CharmType.DISPEL_PROTECTION` / `Charm` (`ArsNouveauCurio`)
- Capacidade: 3 cargas; custo de recarga: 1000 Source por carga faltante; recarga completa a partir de zero: 3000
- Pedestais do apparatus: milk_bucket, shield, spider_eye, wither_rose
- Descrição funcional própria: cancela um DispelEvent.Pre externo dirigido ao portador, sem proteger dispel originado pelo próprio atirador

## 1. Identidade e proveniência

O nome exibido e o ID são declarações do próprio enum (`getSerializedName()` aplica minúsculas e o sufixo `_charm`); os JSONs `apparatus/{base}.json` e `imbuement_charging/{base}.json` confirmam o ID registrado. A identidade é uma das 12 raízes do JAR citado; callbacks, sobrecargas de Curios e mixins são consumidores da **mesma** raiz (`+0` novas identidades). Texto de descrição oficial: "getDescription" do enum; a frase acima é interpretação documental, não texto do mod.

## 2. Ativação, causalidade e condições

`Charm.handeDispel` (365-395): `DispelEvent.Pre.rayTraceResult` precisa ser `EntityHitResult` e a entidade casada precisa ser `LivingEntity`. `$23` (407-419) exige `!event.shooter.equals(target)`.

Em criativo, `processCharmEvent` retorna após aplicar a `BiFunction` e **não** debita cargas (CharmRegistry offsets 129-139). Guardas de cliente/servidor além do `ServerLevel` explícito em cada lambda não foram verificadas (`NÃO VERIFICADO`).

## 3. Efeitos primários e secundários

`$24` (397-405): `DispelEvent.Pre.setCanceled(true)` e custo `1`. Não remove efeitos, não reverte dispel já aplicado e não gera imunidade persistente.

Nenhum summon, projétil, dano próprio ou alteração de blocos foi encontrado nesta cadeia. `addEffect`, `setNewDamage`, `setCanceled` e `every` são tentativas/cancelamentos registrados no bytecode; aceitação final em execução não é afirmada.

## 4. Parâmetros e fórmulas exatos

`charges=3`, `costPerCharge=1000` (offsets 257-284); recarga cheia `3000`. Sem `every`: até três eventos cancelados por jogo de cargas cheias. Alcance: limitado ao `EntityHitResult` do evento; geometria do raytrace é do host Ars Nouveau (`NÃO VERIFICADA` além do tipo do resultado).

Fórmula de recarga: `getSourceCost(tile) = tile.stack.getDamageValue() * costPerCharge` (`CharmChargingRecipe` offsets 73-84), com `getDamage = uses - charges`. Essa grandeza (Source gasta no Imbuement Chamber) é **distinta** do custo em cargas descrito na seção 2: o débito de carga usa o `int` retornado pela `BiFunction`, a recarga usa `costPerCharge` por ponto de dano exibido. O codec de serialização usa a chave `costPerDamage` com default `10` (`Serializer` offsets 42-52); é o mesmo campo interno `costPerCharge`, não uma segunda grandeza. JSONs de apparatus têm `sourceCost: 0` serializado, portanto nenhum custo de criação é inventado.

## 5. Grafo técnico e consumidores

`DispelEvent.Pre` → `Charm.handeDispel` → `$23`/`$24` → `CharmRegistry.processCharmEvent` → `getCharm` → `CharmData.use(1)`/`write`.

Consumidores comuns: `PlayerInvUtil.findItem` (mão principal → mão secundária → primeiro Curios → inventário normal), `CharmRegistry.isEnabled`, `CharmData.use/set/write` e `CooldownManager.shouldRun` de `common/util`. Arquivos: `Charm.java`, `CharmRegistry.java`, `CharmData.java`, `CharmChargingRecipe.java`, `CharmChargingProvider.java` e os JSONs de receita do JAR.

## 6. Autoria, estado e persistência

Caster do dispel é `event.shooter`; alvo protegido é a entidade do hit. O charm não altera atribuição nem cria fonte própria. Estado: `CHARM_DATA.charges`; sem componente de imunidade, reload ou sincronização adicional. `N/A` para dano: o evento é de dispel, não de dano.

## 7. Interoperabilidade e design de perks

Pontos observáveis: o evento do host, o campo `shooter`, o resultado do raytrace e o custo fixo. Não há API mutadora comprovada; cancelar novamente em Black Arcana duplicaria autoridade e poderia proteger o próprio atirador. `mutating_hook=NOT_VERIFIED`.

Potencial conceitual de alterar esses parâmetros **não** equivale a hook confirmado. `mutation = NO_MUTATION` (fail-closed); `runtime_dispatch = NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura: `instanceof EntityHitResult`/`LivingEntity` em 5-38 e negação de igualdade em `$23` confirmados. Não verificado se outros mods cancelam o mesmo evento antes deste handler.

Auditoria SHA-exata (2026-11-29): [dossiê de contratos nível 2](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md), `javap -p -c -s`/`-v` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` (JDK 21) e leitura read-only dos JSONs do ZIP. Nenhuma config efetiva, QA físico, multiplayer, hook mutador, implementação na main ou universo integral do provider foi verificado.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e não homologa mutação, execução real, config do pack, universo integral do provider nem implementação na main.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:dispel_protection_charm` = `DISPEL_PROTECTION` no enum de 12 constantes e nos JSONs do JAR SHA-exato. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §1-2 |
| Comportamento | Gatilho, condição e efeito tentado com operandos literais. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §5 |
| Parâmetros e escala | 3 cargas, custo 1000 por falta, limites e janelas documentados. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §2, §4-6 |
| Alvo, área, duração | cancela um DispelEvent.Pre externo dirigido ao portador, sem proteger dispel originado pelo próprio atirador | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Custo de evento e custo Source de recarga separados; criativo não debita. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §4, §6 |
| Integração e autoridade | Provider-owned; sem duplicação de efeito/custo; nenhum hook homologado. | Esta ficha, seção 7 |
| Grau de validação | Bytecode e JSON SHA-exatos; runtime/QA/config pendentes. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §7 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
