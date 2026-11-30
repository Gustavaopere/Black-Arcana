# Filter: OR

State: `SOURCE-PINNED 1.6.15 / RUNTIME QA PENDING`

- Registry id: `ars_controle:glyph_filter_or`
- Kind: adaptive binary Filter
- Tier: I
- Base mana: 0
- Scribe XP: 27
- Recipe: `minecraft:comparator` + `minecraft:redstone`

## Behavior

Consumes/interprets the next two valid filters in the spell grammar and resolves when either one is true. It accounts for augments attached to the first nested filter when locating the second filter and advances the spell context past the consumed nested filter sequence.

Malformed or failing nested-filter evaluation fails closed and can emit a provider error to the casting player.

## Engenharia para perks — execução pinada à release 1.6.16

- **Source exato 1.6.16:** [FilterBinary.java](https://github.com/Vonr/Ars-Controle/blob/14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0/src/main/java/dev/qther/ars_controle/spell/filter/FilterBinary.java), `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`. Registrado no JAR físico 1.6.16; *identidade binária* comprovada separadamente, execução ainda sem teste de equivalência de método a bytecode.
- **Operação:** `FilterBinary.OR` combina duas `Supplier<Boolean>` com `a.get() || b.get()`, preservando short-circuit lógico; os dois filtros são encontrados via `getFilters()` a partir de `spellContext.getCurrentIndex`, pulando augments do primeiro.
- **Estado/cursor:** se `res==null`, client ou child inválido falha; após obter filtros válidos, `setCurrentIndex(idx+skip+1)` antes de avaliar. Prepara Y/Random dos filhos; erro gera mensagem sem spam e retorno false. `BinaryFilterValidator` exige dois filtros não-adaptativos, permitindo augments do primeiro.
- **Divergência para QA:** quando segundo filho é `FilterRandom`, código usa `spell.getAugments(idx,caster)` em vez do índice do segundo; não assumir chance correta com augments distintos. O campo `res` pertence ao singleton `FilterBinary` e requer teste de interleaving. **Perks:** OR não é duplicação de cast por cada operand.
- **Estado:** ✅ localização do source e IDs físicos; ⚠️ interleaving de contextos, config instalada, erros de validação e Survival/host QA em aberto; ⛔ hooks/adapters RPG não implementados ou testados. O Ars controla gramática, mana e retomadas.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 1.6.16); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_controle-1.21.1-1.6.16.jar`, SHA-1 `795567371450debec83fe634fd0114c295f7da5a` (313828 bytes); host `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`.
- Source fixado: `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`.
- Identidade binária: [9 spell parts registrados no JAR](../EXACT-BINARY-GLYPHS-1.6.16.md) e [matriz de parâmetros](../PERK-ENGINEERING-MATRIX-1.6.16.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_controle:glyph_filter_or` (`FilterBinary.OR`), implementa `IAdaptiveFilter`; ID prefixado verificado no JAR. | [ID binário](../EXACT-BINARY-GLYPHS-1.6.16.md) |
| Comportamento | Combina dois `Supplier<Boolean>` com `a.get() || b.get()` (short-circuit); cursor `idx+skip+1`; falha fechada em estrutura inválida. | esta ficha |
| Parâmetros e escala | Dois filhos não adaptativos; `typeIndex=15`; prepara `y`/`chance` dos filhos; campo `res` de singleton. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Alvo, área, duração | Gate de gramática; sem alvo próprio; OR não duplica cast por operando. | esta ficha |
| Custos e aprendizagem | Mana base 0, Scribe XP 27; receita `comparator` + `redstone`; sem cobrança dupla de mana/cooldown. | esta ficha |
| Integração e autoridade | `BinaryFilterValidator` exige dois filtros; divergência documentada `getAugments(idx)` no segundo filho Random; NO_MUTATION. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Grau de validação | Source pinado + ID binário + javap 21 (`op`, `res`, `IAdaptiveFilter`); divergência e QA físico pendentes. | [revalidação de source](../SOURCE-1.6.16-REVALIDATION.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).
