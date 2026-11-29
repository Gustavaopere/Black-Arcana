# Filter: NOT

State: `SOURCE-PINNED 1.6.15 / RUNTIME QA PENDING`

- Registry id: `ars_controle:glyph_filter_not`
- Kind: adaptive unary Filter
- Tier: I
- Base mana: 0
- Scribe XP: 27
- Recipe: `ars_nouveau:allow_scroll` + `minecraft:redstone_torch`

## Behavior

Evaluates the next valid filter and negates its result. Augments belonging to that nested filter are accounted for when advancing the spell context.

Missing/non-filter nested parts fail closed. Nested Y-level/Random filters receive provider-specific setup before evaluation.

## Engenharia para perks — execução pinada à release 1.6.16

- **Source exato 1.6.16:** [FilterUnary.java](https://github.com/Vonr/Ars-Controle/blob/14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0/src/main/java/dev/qther/ars_controle/spell/filter/FilterUnary.java), `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`. Registrado no JAR físico 1.6.16; *identidade binária* comprovada separadamente, execução ainda sem teste de equivalência de método a bytecode.
- **Parser:** `FilterUnary.NOT` representa negação de um único `IFilter` que vem depois. `getFilter()` lê `spell.get(currentIndex)`, rejeita não-`IFilter` (retorna null) e considera `spell.getAugments(idx,caster).size()` para pular o filtro e seus augments ao atualizar o cursor.
- **Avaliação:** em bloco/entidade, quando `res==null`, client side ou child ausente, devolve false; caso contrário `spellContext.setCurrentIndex(idx+skip)` e aplica `!filter.shouldResolve...` em try/catch que devolve false em exceção. Prepara `FilterYLevel.y` e `FilterRandom.chance` do child antes de avaliar.
- **Gramática:** `UnaryFilterValidator` rejeita filho não-AbstractFilter e encadeamento de `IAdaptiveFilter` (inclusive outro NOT) no source. **Perks:** não tratar a negação como efeito próprio nem desativar validação para encadear filtros de composição sem segurança.
- **Estado:** ✅ localização do source e IDs físicos; ⚠️ interleaving de contextos, config instalada, erros de validação e Survival/host QA em aberto; ⛔ hooks/adapters RPG não implementados ou testados. O Ars controla gramática, mana e retomadas.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 1.6.16); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_controle-1.21.1-1.6.16.jar`, SHA-1 `795567371450debec83fe634fd0114c295f7da5a` (313828 bytes); host `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`.
- Source fixado: `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`.
- Identidade binária: [9 spell parts registrados no JAR](../EXACT-BINARY-GLYPHS-1.6.16.md) e [matriz de parâmetros](../PERK-ENGINEERING-MATRIX-1.6.16.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_controle:glyph_filter_not` (`FilterUnary.NOT`), implementa `IAdaptiveFilter`; ID prefixado verificado no JAR. | [ID binário](../EXACT-BINARY-GLYPHS-1.6.16.md) |
| Comportamento | Nega o próximo `IFilter`; avança cursor para `idx+skip` (skip inclui augments do filho); falha fechada se `res` nulo/cliente/filho ausente/exceção. | esta ficha |
| Parâmetros e escala | Um filho; `!shouldResolve`; `typeIndex=15`; prepara `y`/`chance` do filho Y/Random antes de avaliar. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Alvo, área, duração | Gate de gramática; sem alvo ou área próprios; estado `res` é campo de singleton. | esta ficha |
| Custos e aprendizagem | Mana base 0, Scribe XP 27; receita `allow_scroll` + `redstone_torch`; sem dobra de custo/cooldown. | esta ficha |
| Integração e autoridade | `UnaryFilterValidator` rejeita filho não-filtro e chaining adaptativo; não desativar validação nem creditar Mastery pela negação; NO_MUTATION. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Grau de validação | Source pinado + ID binário + javap 21 (`res`, `IAdaptiveFilter`); config, reentrância e QA pendentes. | [revalidação de source](../SOURCE-1.6.16-REVALIDATION.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).
