# Emberward — FIRE_RESISTANCE Charm

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`
- Registry ID: `ars_additions:fire_resistance_charm`
- Enum / tipo: `CharmRegistry$CharmType.FIRE_RESISTANCE` / `Charm` (`ArsNouveauCurio`)
- Capacidade: 1000 cargas; custo de recarga: 5 Source por carga faltante; recarga completa a partir de zero: 5000
- Pedestais do apparatus: magma_cream, lava_bucket, flint_and_steel
- Descrição funcional própria: anula dano classificado como fogo e debita cargas proporcionais ao dano original, com janela de 20 ticks por entidade

## 1. Identidade e proveniência

O nome exibido e o ID são declarações do próprio enum (`getSerializedName()` aplica minúsculas e o sufixo `_charm`); os JSONs `apparatus/{base}.json` e `imbuement_charging/{base}.json` confirmam o ID registrado. A identidade é uma das 12 raízes do JAR citado; callbacks, sobrecargas de Curios e mixins são consumidores da **mesma** raiz (`+0` novas identidades). Texto de descrição oficial: "getDescription" do enum; a frase acima é interpretação documental, não texto do mod.

## 2. Ativação, causalidade e condições

`Charm.handleDamage` consulta `FIRE_RESISTANCE` no `LivingDamageEvent.Pre`. O filtro `$12` (offsets 564-572) exige `DamageSource.is(DamageTypeTags.IS_FIRE)`. `processCharmEvent` localiza o charm e só executa a `BiFunction` quando há stack elegível com cargas.

Em criativo, `processCharmEvent` retorna após aplicar a `BiFunction` e **não** debita cargas (CharmRegistry offsets 129-139). Guardas de cliente/servidor além do `ServerLevel` explícito em cada lambda não foram verificadas (`NÃO VERIFICADO`).

## 3. Efeitos primários e secundários

`$13` (offsets 548-562) chama `setNewDamage(0.0f)` — anulação **tentada** no evento, não dano curado — e retorna `CharmRegistry.every(FIRE_RESISTANCE, 20, entity, (int) originalDamage)`. Nenhum efeito de status, projeto, entidade ou alteração de mundo é criado.

Nenhum summon, projétil, dano próprio ou alteração de blocos foi encontrado nesta cadeia. `addEffect`, `setNewDamage`, `setCanceled` e `every` são tentativas/cancelamentos registrados no bytecode; aceitação final em execução não é afirmada.

## 4. Parâmetros e fórmulas exatos

`charges=1000`, `costPerCharge=5` no enum (inicializador estático offsets 209-232). O custo por evento é `originalDamage` convertido com `f2i` (truncamento para zero em frações; `5.9f → 5`) e limitado a uma cobrança por 20 ticks via `CharmCooldownKey(FIRE_RESISTANCE, UUID)` + `CooldownManager.shouldRun(gameTime,20)`. Alcance/AOE: `N/A` — o gatilho é o próprio evento de dano da entidade, sem geometria.

Fórmula de recarga: `getSourceCost(tile) = tile.stack.getDamageValue() * costPerCharge` (`CharmChargingRecipe` offsets 73-84), com `getDamage = uses - charges`. Essa grandeza (Source gasta no Imbuement Chamber) é **distinta** do custo em cargas descrito na seção 2: o débito de carga usa o `int` retornado pela `BiFunction`, a recarga usa `costPerCharge` por ponto de dano exibido. O codec de serialização usa a chave `costPerDamage` com default `10` (`Serializer` offsets 42-52); é o mesmo campo interno `costPerCharge`, não uma segunda grandeza. JSONs de apparatus têm `sourceCost: 0` serializado, portanto nenhum custo de criação é inventado.

## 5. Grafo técnico e consumidores

`Charm.handleDamage` (310-321) → lambdas `$12`/`$13` → `CharmRegistry.processCharmEvent` (101-146) → `getCharm` → `PlayerInvUtil.findItem` → `every` (148-169) → `CooldownManager.shouldRun` → `CharmData.use`/`set`/`write`. `getDamage(stack)=uses-charges` (Charm 91-102).

Consumidores comuns: `PlayerInvUtil.findItem` (mão principal → mão secundária → primeiro Curios → inventário normal), `CharmRegistry.isEnabled`, `CharmData.use/set/write` e `CooldownManager.shouldRun` de `common/util`. Arquivos: `Charm.java`, `CharmRegistry.java`, `CharmData.java`, `CharmChargingRecipe.java`, `CharmChargingProvider.java` e os JSONs de receita do JAR.

## 6. Autoria, estado e persistência

Owner/target é a entidade recebedora do dano; o dano continua atribuído ao `DamageSource` original do evento. Estado persistente: apenas o componente `CHARM_DATA.charges` no stack; `getDamage` é projeção derivada e `setDamage` é vazio (Charm 137-140). Sem NBT próprio, sincronização extra, reload ou lifecycle de entidade. `N/A` para atribuição de dano própria: o charm não cria fonte de dano.

## 7. Interoperabilidade e design de perks

Pontos observáveis: a tag `IS_FIRE`, a janela `every(...,20,...)`, `originalDamage` e o componente `CHARM_DATA`. São callsites provider-owned; nenhum é hook mutador homologado. Um perk não deve zerar o mesmo dano novamente, converter o truncamento em penalidade extra nem contornar o cooldown. `mutating_hook=NOT_VERIFIED`.

Potencial conceitual de alterar esses parâmetros **não** equivale a hook confirmado. `mutation = NO_MUTATION` (fail-closed); `runtime_dispatch = NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura: `f2i` em `$13` e `bipush 20` confirmados; `getSourceCost` da recarga usa `stack.getDamageValue()*5`, grandeza distinta do custo de evento. Não foi verificado dano aceito em servidor, ordem relativa a outros listeners ou saldo Source efetivo.

Auditoria SHA-exata (2026-11-29): [dossiê de contratos nível 2](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md), `javap -p -c -s`/`-v` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` (JDK 21) e leitura read-only dos JSONs do ZIP. Nenhuma config efetiva, QA físico, multiplayer, hook mutador, implementação na main ou universo integral do provider foi verificado.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e não homologa mutação, execução real, config do pack, universo integral do provider nem implementação na main.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:fire_resistance_charm` = `FIRE_RESISTANCE` no enum de 12 constantes e nos JSONs do JAR SHA-exato. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §1-2 |
| Comportamento | Gatilho, condição e efeito tentado com operandos literais. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §5 |
| Parâmetros e escala | 1000 cargas, custo 5 por falta, limites e janelas documentados. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §2, §4-6 |
| Alvo, área, duração | anula dano classificado como fogo e debita cargas proporcionais ao dano original, com janela de 20 ticks por entidade | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Custo de evento e custo Source de recarga separados; criativo não debita. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §4, §6 |
| Integração e autoridade | Provider-owned; sem duplicação de efeito/custo; nenhum hook homologado. | Esta ficha, seção 7 |
| Grau de validação | Bytecode e JSON SHA-exatos; runtime/QA/config pendentes. | [dossiê](../EXACT-21.3.0-CHARM-BYTECODE-CONTRACTS.md) §7 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
