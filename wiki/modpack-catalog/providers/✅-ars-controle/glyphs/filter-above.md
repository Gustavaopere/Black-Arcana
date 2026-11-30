# Filter: Above

State: `SOURCE-PINNED 1.6.15 / RUNTIME QA PENDING`

- Registry id: `ars_controle:glyph_filter_above`
- Kind: Filter
- Tier: I
- Base mana: 0
- Scribe XP: 27
- Recipe: `ars_nouveau:allow_scroll` + `minecraft:feather`

## Behavior

The filter snapshots its comparison Y from `caster position Y - 1`, cast to integer, then permits block/entity resolution only when the target's integer Y compares as greater than that stored value.

This is provider spell-grammar filtering, not a Black Arcana targeting authorization. A target rejected or admitted by this glyph does not bypass Black Arcana's own server-side target rules for Black Arcana spells.

## Engenharia para perks — execução pinada à release 1.6.16

- **Source exato 1.6.16:** [FilterYLevel.java](https://github.com/Vonr/Ars-Controle/blob/14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0/src/main/java/dev/qther/ars_controle/spell/filter/FilterYLevel.java), `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`. Registrado no JAR físico 1.6.16; *identidade binária* comprovada separadamente, execução ainda sem teste de equivalência de método a bytecode.
- **Predicado:** `FilterYLevel.ABOVE` tem `comparison=+1`; `shouldResolveOnBlock` compara `Integer.compare(targetBlockY,this.y)==+1`; entidades usam `(int)entity.position().y`. Em `onResolveEntity/Block` define `y=(int)(spellContext.getCaster().getPosition().y-1)` antes de `super`.
- **Geometria:** Above é **qualquer** Y inteiro maior que o limiar configurado, não `+1 bloco` exato; conversão `(int)` de valor negativo trunca em direção a zero. Tipo index 15, Tier I, 0 mana da ficha anterior.
- **Risco:** `y` é campo de instância static singleton compartilhada pela registry; não provar simultaneidade/corrupção sem ensaio e rastreio do host. Nenhum perk de mobilidade muda esse filtro sem hook real.
- **Estado:** ✅ localização do source e IDs físicos; ⚠️ interleaving de contextos, config instalada, erros de validação e Survival/host QA em aberto; ⛔ hooks/adapters RPG não implementados ou testados. O Ars controla gramática, mana e retomadas.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 1.6.16); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_controle-1.21.1-1.6.16.jar`, SHA-1 `795567371450debec83fe634fd0114c295f7da5a` (313828 bytes); host `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`.
- Source fixado: `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`.
- Identidade binária: [9 spell parts registrados no JAR](../EXACT-BINARY-GLYPHS-1.6.16.md) e [matriz de parâmetros](../PERK-ENGINEERING-MATRIX-1.6.16.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_controle:glyph_filter_above` (`FilterYLevel.ABOVE`), filtro Tier I; ID prefixado verificado no JAR. | [ID binário](../EXACT-BINARY-GLYPHS-1.6.16.md) |
| Comportamento | `Integer.compare(targetY, (int)(casterY-1)) == +1`; `y` é atualizado em `onResolve*` antes de delegar ao filtro abstrato. | esta ficha |
| Parâmetros e escala | `comparison=+1`, `typeIndex=15`; Y inteiro do alvo vs. posição do caster menos 1, com truncamento `(int)`. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Alvo, área, duração | Gate de gramática para bloco/entidade; sem área própria nem duração; não é +1 bloco exato. | esta ficha |
| Custos e aprendizagem | Mana base 0, Scribe XP 27; receita `allow_scroll` + `feather`; custo efetivo NÃO VERIFICADO. | esta ficha |
| Integração e autoridade | Admissão pelo filtro não autoriza target de spell da Black Arcana; campo `y` de singleton exige QA de reentrância; NO_MUTATION. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Grau de validação | Source pinado + ID binário + javap 21 comparando e campo; config, interleaving e QA físico pendentes. | [revalidação de source](../SOURCE-1.6.16-REVALIDATION.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).
