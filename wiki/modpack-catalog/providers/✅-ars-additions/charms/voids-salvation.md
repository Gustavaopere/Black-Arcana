# Void's Salvation — VOID_PROTECTION Charm

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`
- Registry ID: `ars_additions:void_protection_charm`
- Enum / tipo: `CharmRegistry$CharmType.VOID_PROTECTION` / `Charm` (`ArsNouveauCurio`)
- Capacidade: 1 cargas; custo de recarga: 2000 Source por carga faltante; recarga completa a partir de zero: 2000
- Pedestais do apparatus: ars_nouveau:stable_warp_scroll, end_stone_bricks
- Descrição funcional própria: registra um destino de lodestone enquanto o portador está apoiado em bloco conductor e, ao cair no void, anula o dano e tenta teleportar para esse destino

## 1. Identidade e proveniência

O nome exibido e o ID são declarações do próprio enum (`getSerializedName()` aplica minúsculas e o sufixo `_charm`); os JSONs `apparatus/{base}.json` e `imbuement_charging/{base}.json` confirmam o ID registrado. A identidade é uma das 12 raízes do JAR citado; callbacks, sobrecargas de Curios e mixins são consumidores da **mesma** raiz (`+0` novas identidades). Texto de descrição oficial: "getDescription" do enum; a frase acima é interpretação documental, não texto do mod.

## 2. Ativação, causalidade e condições

Dois ramos: (1) `Charm.tick` 38-56 com `$8` (657-679) exige `onGround()` e `blockPosition().below()` com `isRedstoneConductor(level,pos)`; (2) `handleDamage` 46-68 com `$16` (516-524) exige `source.is(DamageTypes.FELL_OUT_OF_WORLD)`.

Em criativo, `processCharmEvent` retorna após aplicar a `BiFunction` e **não** debita cargas (CharmRegistry offsets 129-139). Guardas de cliente/servidor além do `ServerLevel` explícito em cada lambda não foram verificadas (`NÃO VERIFICADO`).

## 3. Efeitos primários e secundários

Ramificação de gravação `$9` (631-655): `LODESTONE_TRACKER = new LodestoneTracker(Optional.of(GlobalPos.of(dimension, blockPosition)), false)` no stack, custo `0`. Ramificação de queda `$18` (466-496): `setNewDamage(0.0f)`; se `level instanceof ServerLevel`, lê `LODESTONE_TRACKER.target()` e `$17` (498-514) chama `server.getLevel(GlobalPos.dimension())`, `TeleportUtil.teleport(level, GlobalPos.pos(), entity.getRotationVector(), entity)` e `resetFallDistance()`; custo `1`. Sem alvo, anula dano e cobra `1` sem teleporte.

Nenhum summon, projétil, dano próprio ou alteração de blocos foi encontrado nesta cadeia. `addEffect`, `setNewDamage`, `setCanceled` e `every` são tentativas/cancelamentos registrados no bytecode; aceitação final em execução não é afirmada.

## 4. Parâmetros e fórmulas exatos

`charges=1`, `costPerCharge=2000` (offsets 349-368); recarga cheia `2000`. Sem `every` em qualquer ramo: gravação é gratuita e por tick elegível; resgate consome a carga única. `N/A` para AOE: teleporte é da própria entidade para um `GlobalPos` já existente.

Fórmula de recarga: `getSourceCost(tile) = tile.stack.getDamageValue() * costPerCharge` (`CharmChargingRecipe` offsets 73-84), com `getDamage = uses - charges`. Essa grandeza (Source gasta no Imbuement Chamber) é **distinta** do custo em cargas descrito na seção 2: o débito de carga usa o `int` retornado pela `BiFunction`, a recarga usa `costPerCharge` por ponto de dano exibido. O codec de serialização usa a chave `costPerDamage` com default `10` (`Serializer` offsets 42-52); é o mesmo campo interno `costPerCharge`, não uma segunda grandeza. JSONs de apparatus têm `sourceCost: 0` serializado, portanto nenhum custo de criação é inventado.

## 5. Grafo técnico e consumidores

`inventoryTick`/`curioTick` → `tick` → `$8`/`$9` → `ItemStack.set(DataComponents.LODESTONE_TRACKER, ...)`; e `LivingDamageEvent.Pre` → `handleDamage` → `$16`/`$18`/`$17` → `CharmRegistry.processCharmEvent` → `TeleportUtil.teleport` → `CharmData.use(1)`.

Consumidores comuns: `PlayerInvUtil.findItem` (mão principal → mão secundária → primeiro Curios → inventário normal), `CharmRegistry.isEnabled`, `CharmData.use/set/write` e `CooldownManager.shouldRun` de `common/util`. Arquivos: `Charm.java`, `CharmRegistry.java`, `CharmData.java`, `CharmChargingRecipe.java`, `CharmChargingProvider.java` e os JSONs de receita do JAR.

## 6. Autoria, estado e persistência

Destino e dimensão vêm do componente de lodestone do item vanilla; `Entity.getRotationVector()` preserva a orientação. A entidade é a mesma; sem dano próprio, sem mob invocado. Estado persistente: componente de lodestone (comportamento vanilla) mais `CHARM_DATA.charges`; validação de destino, chunks carregados e proteção não foi auditada (`NÃO VERIFICADO`).

## 7. Interoperabilidade e design de perks

Callsites observáveis: `isRedstoneConductor`, `DataComponents.LODESTONE_TRACKER`, `GlobalPos` e `TeleportUtil.teleport`. São fronteiras provider-owned, não hooks homologados. Um perk não deve substituir o destino, duplicar o custo único nem transformar a anulação sem alvo em teleporte inventado. `mutating_hook=NOT_VERIFIED`.

Potencial conceitual de alterar esses parâmetros **não** equivale a hook confirmado. `mutation = NO_MUTATION` (fail-closed); `runtime_dispatch = NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura: `iconst_0` em `$9`, `iconst_1` em `$18`, chamada a `TeleportUtil.teleport` em `$17` confirmadas. Aceitação do teleporte em servidor, `getLevel` nulo e fronteira de proteção `NÃO VERIFICADOS`.

Auditoria SHA-exata (2026-11-29): [dossiê de contratos nível 2](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md), `javap -p -c -s`/`-v` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` (JDK 21) e leitura read-only dos JSONs do ZIP. Nenhuma config efetiva, QA físico, multiplayer, hook mutador, implementação na main ou universo integral do provider foi verificado.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e não homologa mutação, execução real, config do pack, universo integral do provider nem implementação na main.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:void_protection_charm` = `VOID_PROTECTION` no enum de 12 constantes e nos JSONs do JAR SHA-exato. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §1-2 |
| Comportamento | Gatilho, condição e efeito tentado com operandos literais. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §5 |
| Parâmetros e escala | 1 cargas, custo 2000 por falta, limites e janelas documentados. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §2, §4-6 |
| Alvo, área, duração | registra um destino de lodestone enquanto o portador está apoiado em bloco conductor e, ao cair no void, anula o dano e tenta teleportar para esse destino | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Custo de evento e custo Source de recarga separados; criativo não debita. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §4, §6 |
| Integração e autoridade | Provider-owned; sem duplicação de efeito/custo; nenhum hook homologado. | Esta ficha, seção 7 |
| Grau de validação | Bytecode e JSON SHA-exatos; runtime/QA/config pendentes. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §7 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
