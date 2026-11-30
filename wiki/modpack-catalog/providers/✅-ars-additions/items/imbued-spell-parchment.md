# Imbued Spell Parchment — `ars_additions:imbued_spell_parchment`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classe: `com.github.jarva.arsadditions.common.item.ImbuedSpellParchment` (estende `SpellParchment`)
- Suporte: `ImbueSpellScrollRecipe`, `CasterTomeRegistryMixin`, `@SubscribeEvent` `calcSpellCost`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

O construtor usa `AddonItemRegistry.defaultItemProperties()` e instala `DataComponentRegistry.SPELL_CASTER` com um `SpellCaster` novo (`ImbuedSpellParchment` offsets 3-15). `fromCasterTome(CasterTomeData)` produz a stack via `CasterTomeData.makeTome(item, spell, flavorText)` (offsets 16-27). É uma identidade própria, distinta do `SpellParchment` vanilla e do Codex Entry. Evidência: [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §5; dumps `javap-...ImbuedSpellParchment.txt`, `javap -v ...ImbuedSpellParchment.txt`, `javap-...ImbueSpellScrollRecipe.txt`, `javap -v ...CasterTomeRegistryMixin.txt`.

## 2. Ativação, causalidade e condições

`use` chama `Player.startUsingItem(hand)` e retorna `InteractionResultHolder.consume(stack)` (offsets 49-61); `getUseAnimation` retorna `UseAnim.BOW`. `onUseTick` (offsets 69-98) só age quando o contador restante é `<= 1`; nesse tick chama `AbstractCaster.castSpell(level, entity, MAIN_HAND, Component.translatable("ars_nouveau.invalid_spell"))` e consome um item somente se `InteractionResult.consumesAction()`.

`ImbueSpellScrollRecipe.matches` (offsets 16-55) exige: item do reagent implementa `ItemCasterProvider`; `getPedestalItems().isEmpty()`; item é `ItemsRegistry.SPELL_PARCHMENT`; `AbstractCaster.getSpell().isValid()`. `assemble` (offsets 57-77) copia `SPELL_CASTER` do reagent para a nova stack. `getResultItem` retorna `ItemStack.EMPTY`.

`calcSpellCost` (offsets 100-113) verifica `SpellContext.getCasterTool().getItem() instanceof ImbuedSpellParchment` e grava `currentCost = 0`. `javap -v` confirma `@SubscribeEvent` no método e `@EventBusSubscriber(bus=GAME)` na classe (offsets 430-439). Registro efetivo do listener em runtime não é verificado além da anotação.

## 3. Efeitos primários e secundários

O efeito primário é o **cast da spell Ars armazenada**, não um novo tipo de spell. Aplicação de custo zero ocorre somente no evento `SpellCostCalcEvent` quando a ferramenta é este item; a preparação Source é paga no imbuement. `CasterTomeRegistryMixin.addImbuedParchmentLoot` adiciona stacks derivadas de `CasterTomeData` ao loot básico no `RETURN` de `reloadTomeData` (anotação `@Inject` em `javap -v` offsets 229-237). Mixins observados não são automaticamente autorizados para mutação externa.

Não há summon, dano próprio ou alteração de blocos no bytecode da classe. `consume(1, ...)` é uma tentativa condicionada ao resultado do cast; aceitação em execução não é afirmada.

## 4. Parâmetros e fórmulas exatas

- Duração de uso: `-Math.floorDiv(-spell.getCost(), 100) * 10` ticks, equivalente a `ceil(custo/100) × 10` ticks (`getUseDuration` offsets 29-47). `100` e `10` são literais; custo `0` produz duração `0`.
- Custo de imbuement: `spell.getCost() * 10` Source (`getSourceCost` offsets 42-47 do método); fallback `10000` quando o item não é `ItemCasterProvider` (offsets 28-31 do método), caso já rejeitado por `matches`.
- Custo de cast: `currentCost = 0` no evento, somente para este item.
- JSON `data/ars_additions/recipe/imbue_spell_scroll/imbue_scroll.json`: `{"type":"ars_additions:imbue_scroll","id":"ars_additions:imbue_scroll"}`.
- N/A para AOE/duração de efeito: a duração acima é de uso do item, não da spell.

## 5. Grafo técnico e consumidores

`imbue_scroll.json`/`ImbuementTile` → `ImbueSpellScrollRecipe.matches/assemble/getSourceCost` → `SPELL_CASTER` → `ImbuedSpellParchment.use/onUseTick` → `AbstractCaster.castSpell` → `SpellCostCalcEvent` → `calcSpellCost` (`currentCost=0`). Segundo produtor: `CasterTomeRegistryMixin.reloadTomeData` → `addImbuedParchmentLoot` → `fromCasterTome`. Anotações `@EventBusSubscriber`/`@Inject` são evidência de registro estático, não de QA.

## 6. Autoria, estado e persistência

Owner é o imbuement do provider; o cast é executado pelo Ars Nouveau com o `SPELL_CASTER` da stack. Estado: componente `SPELL_CASTER`; nenhum contador de carga, cooldown ou ledger próprio. Projeto/mudança de mundo: N/A. O evento de custo zero é do Ars Nouveau e não transfere autoridade para Black Arcana.

## 7. Interoperabilidade e design de perks

Pontos observáveis: `ceil(custo/100) × 10` ticks, `custo × 10` Source no imbuement, fallback `10000`, evento `currentCost=0`, mixin de loot. Um perk não deve tratar o custo zero como cast gratuito do Black Arcana, nem cobrar segunda transação de mana/cooldown ou reinterpretar o pagamento de imbuement como progressão. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou `ineg`/`Math.floorDiv`/`bipush 100`/`bipush 10`/`imul` em `getUseDuration`, `sipush 10000` e `bipush 10`/`imul` em `getSourceCost`, `iconst_0`/`putfield currentCost` em `calcSpellCost`, e as anotações `@SubscribeEvent`/`@EventBusSubscriber`/`@Inject(RETURN)`. Execução do evento, registro do mixin em jogo e sincronização em multiplayer: `NÃO VERIFICADOS`. `provider_universe_closed=false`; a cadeia para na fronteira do cast Ars.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md), `javap -p -s -c`/`-v` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only do JSON. Sem QA física, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:imbued_spell_parchment`, `SPELL_CASTER` e classe própria. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §5 |
| Comportamento | `startUsingItem`, `castSpell` no último tick, consumo condicional, custo zero via evento. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §5 |
| Parâmetros e escala | `ceil(custo/100) × 10` ticks, `custo × 10` Source, fallback `10000`. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §5 |
| Alvo, área, duração | Cast da spell armazenada; N/A para AOE; duração de uso documentada. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Source no imbuement; custo de cast zero para este item; sem XP/Mastery. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §5 |
| Integração e autoridade | Ars-owned; nenhuma apropriação de cast/custo pelo Black Arcana; hook não homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/anotações/JSON SHA-exatos; runtime/QA pendentes. | [dossiê](../EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md) §1, §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
