# Filter: Random

State: `SOURCE-PINNED 1.6.15 / RUNTIME QA PENDING`

- Registry id: `ars_controle:glyph_filter_random`
- Kind: Filter
- Tier: I
- Base mana: 0
- Scribe XP: 27
- Recipe: `ars_nouveau:allow_scroll` + `ars_nouveau:glyph_randomize`

## Behavior

Base resolution probability is 50%.

For positive amplification `a`:

`chance = 1 - 0.5 / 2^a`

For dampening magnitude `d`:

`chance = 0.5 / 2^d`

The compatible augments are Amplify and Dampen, and Ars Controle overrides their mana contribution on this filter to 0.

The actual roll uses `ThreadLocalRandom.nextDouble() <= chance`. Randomness is provider-owned spell filtering; Black Arcana must not perform a second independent roll for the same Ars filter.

## Engenharia para perks — execução pinada à release 1.6.16

- **Source exato 1.6.16:** [FilterRandom.java](https://github.com/Vonr/Ars-Controle/blob/14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0/src/main/java/dev/qther/ars_controle/spell/filter/FilterRandom.java), `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`. Registrado no JAR físico 1.6.16; *identidade binária* comprovada separadamente, execução ainda sem teste de equivalência de método a bytecode.
- **Fórmula:** `BASE_CHANCE=0.5`; `calculateChance(amps)` devolve `1-0.5/2^amps` para `amps>0`, `0.5/2^(-amps)` para `amps<0`, `0.5` para zero. Roll efetivo `ThreadLocalRandom.current().nextDouble()<=chance`; base 50%.
- **Lifecycle:** `onResolveBlock/Entity` chama `this.chance=calculateChance(stats.getAmpMultiplier())` antes do `super`. `chance` é campo mutável na instância única. Quando usado como filho de NOT/OR/XOR/XNOR, a preparação de chance vem das respectivas funções de parser e pode usar stats/augments de outra posição.
- **Recursos:** Amplify e Dampen compatíveis e com override de custo augment=0. Probabilidade não é alteração de damage/mana, e não se deve fazer novo roll para conceder Mastery/perk RPG. Reentrância e aleatoriedade requerem teste dirigido antes de permitir gating externo.
- **Estado:** ✅ localização do source e IDs físicos; ⚠️ interleaving de contextos, config instalada, erros de validação e Survival/host QA em aberto; ⛔ hooks/adapters RPG não implementados ou testados. O Ars controla gramática, mana e retomadas.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 1.6.16); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_controle-1.21.1-1.6.16.jar`, SHA-1 `795567371450debec83fe634fd0114c295f7da5a` (313828 bytes); host `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`.
- Source fixado: `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`.
- Identidade binária: [9 spell parts registrados no JAR](../EXACT-BINARY-GLYPHS-1.6.16.md) e [matriz de parâmetros](../PERK-ENGINEERING-MATRIX-1.6.16.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_controle:glyph_filter_random` (`FilterRandom.INSTANCE`); ID prefixado verificado no JAR. | [ID binário](../EXACT-BINARY-GLYPHS-1.6.16.md) |
| Comportamento | `ThreadLocalRandom.current().nextDouble() <= chance`; `chance` calculado em `onResolve*` antes de `super`. | esta ficha |
| Parâmetros e escala | `BASE_CHANCE=0.5`; amplify `1-0.5/2^a`; dampen `0.5/2^d`; campo mutável `chance` no singleton. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Alvo, área, duração | Gate de gramática probabilístico; sem alvo/área próprios; RNG é provider-owned. | esta ficha |
| Custos e aprendizagem | Mana base 0, Scribe XP 27; receita `allow_scroll` + `glyph_randomize`; Amplify/Dampen com custo override 0. | esta ficha |
| Integração e autoridade | Não fazer segundo roll para Mastery/perk RPG; como filho de NOT/OR/XOR/XNOR a chance pode vir de outra posição; NO_MUTATION. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Grau de validação | Source pinado + ID binário + javap 21 (`0.5d`, `chance`, descritivo); reentrância e QA pendentes. | [revalidação de source](../SOURCE-1.6.16-REVALIDATION.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).
