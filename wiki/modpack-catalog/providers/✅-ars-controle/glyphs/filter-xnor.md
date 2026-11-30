# Filter: XNOR

State: `SOURCE-PINNED 1.6.15 / RUNTIME QA PENDING`

- Registry id: `ars_controle:glyph_filter_xnor`
- Kind: adaptive binary Filter
- Tier: I
- Base mana: 0
- Scribe XP: 27
- Recipe: `minecraft:comparator` + `minecraft:redstone` + `minecraft:redstone_torch`

## Behavior

Evaluates the next two valid filters and resolves when both boolean results are equal: both true or both false.

Like the other adaptive binary filters, it consumes nested filter grammar and fails closed when the expected filter structure cannot be resolved.

## Engenharia para perks — execução pinada à release 1.6.16

- **Source exato 1.6.16:** [FilterBinary.java](https://github.com/Vonr/Ars-Controle/blob/14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0/src/main/java/dev/qther/ars_controle/spell/filter/FilterBinary.java), `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`. Registrado no JAR físico 1.6.16; *identidade binária* comprovada separadamente, execução ainda sem teste de equivalência de método a bytecode.
- **Operação:** `FilterBinary.XNOR` usa `a.get()==b.get()` e só passa quando os dois resultados são iguais; isso inclui ambos falsos. Diferente de OR/AND, não exige que qualquer condição seja verdadeira.
- **Parser/custo:** consulta dois `IFilter` não adaptativos, incluindo augments do primeiro no salto de cursor, e retorna false em client/ausência/exception; `BinaryFilterValidator` valida estrutura. Propriedade `res` compartilhada no singleton requer QA de reentrância.
- **Perks:** uma checagem XNOR verdadeira com dois falsos não significa dois acertos ou alvos admitidos; status 'both false' é semântica original do provider e não dá ao RPG permissão de ignorar os filtros de segurança da Black Arcana.
- **Estado:** ✅ localização do source e IDs físicos; ⚠️ interleaving de contextos, config instalada, erros de validação e Survival/host QA em aberto; ⛔ hooks/adapters RPG não implementados ou testados. O Ars controla gramática, mana e retomadas.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 1.6.16); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_controle-1.21.1-1.6.16.jar`, SHA-1 `795567371450debec83fe634fd0114c295f7da5a` (313828 bytes); host `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`.
- Source fixado: `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`.
- Identidade binária: [9 spell parts registrados no JAR](../EXACT-BINARY-GLYPHS-1.6.16.md) e [matriz de parâmetros](../PERK-ENGINEERING-MATRIX-1.6.16.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_controle:glyph_filter_xnor` (`FilterBinary.XNOR`), implementa `IAdaptiveFilter`; ID prefixado verificado no JAR. | [ID binário](../EXACT-BINARY-GLYPHS-1.6.16.md) |
| Comportamento | Passa quando `a.get() == b.get()`, inclusive ambos falsos; cursor `idx+skip+1`; falha fechada em client/ausência/exceção. | esta ficha |
| Parâmetros e escala | Dois filhos não adaptativos; `typeIndex=15`; campo `res` de singleton com risco de reentrância. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Alvo, área, duração | Gate de gramática; `both false` não significa dois acertos nem dois alvos admitidos. | esta ficha |
| Custos e aprendizagem | Mana base 0, Scribe XP 27; receita `comparator` + `redstone` + `redstone_torch`; sem cobrança dupla. | esta ficha |
| Integração e autoridade | Não usar igualdade booleana para ignorar filtros de segurança da Black Arcana; NO_MUTATION. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Grau de validação | Source pinado + ID binário + javap 21; reentrância e QA físico pendentes. | [revalidação de source](../SOURCE-1.6.16-REVALIDATION.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).
