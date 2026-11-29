# Filter: XOR

State: `SOURCE-PINNED 1.6.15 / RUNTIME QA PENDING`

- Registry id: `ars_controle:glyph_filter_xor`
- Kind: adaptive binary Filter
- Tier: I
- Base mana: 0
- Scribe XP: 27
- Recipe: `minecraft:comparator` + `minecraft:redstone_torch`

## Behavior

Evaluates the next two valid filters and resolves only when their boolean results differ. Nested Y-level and Random filters receive provider-specific preparation before evaluation.

Malformed nested structure fails closed rather than treating missing filters as true.

## Engenharia para perks — execução pinada à release 1.6.16

- **Source exato 1.6.16:** [FilterBinary.java](https://github.com/Vonr/Ars-Controle/blob/14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0/src/main/java/dev/qther/ars_controle/spell/filter/FilterBinary.java), `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`. Registrado no JAR físico 1.6.16; *identidade binária* comprovada separadamente, execução ainda sem teste de equivalência de método a bytecode.
- **Operação:** `FilterBinary.XOR` resolve só quando `a.get()!=b.get()`. O operador avalia os dois `Supplier<Boolean>` quando a estrutura está válida; apenas o resultado passa ao gate do Ars.
- **Parsing:** `getFilters()` localiza o primeiro filho no cursor e o segundo após seus augments; programa `setCurrentIndex(idx+skip+1)`, erro de estrutura/avaliação retorna false. Validador proíbe `IAdaptiveFilter` como filho para impedir compositions recursivas.
- **Risco:** fonte mutável estática `res` e `FilterRandom.chance`; a preparação de Random no **segundo filho** usa `getAugments(idx,caster)` (índice primeiro), ponto de QA. Nenhum callback RPG para 'um resultado booleano' provado como crédito separado de Mastery.
- **Estado:** ✅ localização do source e IDs físicos; ⚠️ interleaving de contextos, config instalada, erros de validação e Survival/host QA em aberto; ⛔ hooks/adapters RPG não implementados ou testados. O Ars controla gramática, mana e retomadas.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 1.6.16); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_controle-1.21.1-1.6.16.jar`, SHA-1 `795567371450debec83fe634fd0114c295f7da5a` (313828 bytes); host `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`.
- Source fixado: `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`.
- Identidade binária: [9 spell parts registrados no JAR](../EXACT-BINARY-GLYPHS-1.6.16.md) e [matriz de parâmetros](../PERK-ENGINEERING-MATRIX-1.6.16.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_controle:glyph_filter_xor` (`FilterBinary.XOR`), implementa `IAdaptiveFilter`; ID prefixado verificado no JAR. | [ID binário](../EXACT-BINARY-GLYPHS-1.6.16.md) |
| Comportamento | Passa quando `a.get() != b.get()`; ambos os suppliers avaliados em estrutura válida; cursor `idx+skip+1`; falha fechada. | esta ficha |
| Parâmetros e escala | Dois filhos não adaptativos; `typeIndex=15`; prepara `y`/`chance` dos filhos; campo `res` de singleton. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Alvo, área, duração | Gate de gramática; sem alvo próprio; uma diferença booleana não é crédito de Mastery. | esta ficha |
| Custos e aprendizagem | Mana base 0, Scribe XP 27; receita `comparator` + `redstone_torch`; sem cobrança dupla. | esta ficha |
| Integração e autoridade | Validador proíbe filhos adaptativos; segundo filho Random usa augments do índice primeiro; NO_MUTATION. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Grau de validação | Source pinado + ID binário + javap 21; reentrância, divergência de índice e QA pendentes. | [revalidação de source](../SOURCE-1.6.16-REVALIDATION.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).
