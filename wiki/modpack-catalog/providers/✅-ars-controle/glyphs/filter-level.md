# Filter: Level

State: `SOURCE-PINNED 1.6.15 / RUNTIME QA PENDING`

- Registry id: `ars_controle:glyph_filter_level`
- Kind: Filter
- Tier: I
- Base mana: 0
- Scribe XP: 27
- Recipe: `ars_nouveau:allow_scroll` + `minecraft:short_grass`

## Behavior

The filter snapshots its comparison Y from `caster position Y - 1`, cast to integer, then permits resolution only when the target's integer Y is equal to that stored value.

This is discrete integer-Y comparison rather than an arbitrary vertical tolerance band.

## Engenharia para perks — execução pinada à release 1.6.16

- **Source exato 1.6.16:** [FilterYLevel.java](https://github.com/Vonr/Ars-Controle/blob/14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0/src/main/java/dev/qther/ars_controle/spell/filter/FilterYLevel.java), `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`. Registrado no JAR físico 1.6.16; *identidade binária* comprovada separadamente, execução ainda sem teste de equivalência de método a bytecode.
- **Predicado:** `FilterYLevel.LEVEL`, `comparison=0`; passes se `Integer.compare(targetY,(int)(casterPosition.y-1))==0`; em `onResolveBlock/Entity`, a classe atualiza `y` antes de deferir ao AbstractFilter.
- **Causalidade:** casterPosition usa `spellContext.getCaster().getPosition()`; são coordenadas da entidade/contexto do caster, não necessariamente a altura de olhos de um player real. Entidades usam cast int da coordenada Y.
- **Perks:** não substituir o limiar por um range arbitrário de tolerância; com filtro `NOT` ou composto, predicado pode ser consumido dentro de parser e cursor avançar.
- **Estado:** ✅ localização do source e IDs físicos; ⚠️ interleaving de contextos, config instalada, erros de validação e Survival/host QA em aberto; ⛔ hooks/adapters RPG não implementados ou testados. O Ars controla gramática, mana e retomadas.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 1.6.16); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_controle-1.21.1-1.6.16.jar`, SHA-1 `795567371450debec83fe634fd0114c295f7da5a` (313828 bytes); host `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`.
- Source fixado: `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`.
- Identidade binária: [9 spell parts registrados no JAR](../EXACT-BINARY-GLYPHS-1.6.16.md) e [matriz de parâmetros](../PERK-ENGINEERING-MATRIX-1.6.16.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_controle:glyph_filter_level` (`FilterYLevel.LEVEL`), filtro Tier I; ID prefixado verificado no JAR. | [ID binário](../EXACT-BINARY-GLYPHS-1.6.16.md) |
| Comportamento | `Integer.compare(targetY, (int)(casterY-1)) == 0`; `onResolve*` atualiza `y` antes de deferir ao `AbstractFilter`. | esta ficha |
| Parâmetros e escala | `comparison=0`, `typeIndex=15`; banda de tolerância não existe: igualdade inteira. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Alvo, área, duração | Gate de gramática para bloco/entidade; `casterPosition` é a entidade/contexto, não necessariamente olho de player. | esta ficha |
| Custos e aprendizagem | Mana base 0, Scribe XP 27; receita `allow_scroll` + `short_grass`; custo efetivo NÃO VERIFICADO. | esta ficha |
| Integração e autoridade | Não substituir limiar por range de tolerância; campo `y` de singleton exige QA; NO_MUTATION. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Grau de validação | Source pinado + ID binário + javap 21; config, interleaving e QA físico pendentes. | [revalidação de source](../SOURCE-1.6.16-REVALIDATION.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).
