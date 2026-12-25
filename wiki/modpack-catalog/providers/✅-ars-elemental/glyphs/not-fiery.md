# Ars Elemental 0.7.12.1 — Not Fiery (filter)

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Registro e custo inicial](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) · [Reprodução](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). `registerGlyphs` @180, `FieryFilter.NOT_INSTANCE`, mana padrão 0, tier ONE. `data/ars_elemental/recipe/glyph_not_fiery_filter.json` · `ars_nouveau:glyph`. Inscrição com `exp=27` e `ars_nouveau:deny_scroll` + `minecraft:blaze_powder`.

## Contrato vigente 0.7.12.1

1. **Identidade e proveniência:** filtro de categoria invertida; ID `ars_elemental:glyph_not_fiery_filter`; classe `alexthw.ars_elemental.common.glyphs.filters.FieryFilter` com campo `NOT_INSTANCE`; mod id `ars_elemental`; JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`; Minecraft 1.21.1 / NeoForge / Java 21. A recipe `glyph_\u0001_filter` de `ElementalAbstractFilter` e o namespace `ArsElemental.prefix` provam a forma do ID; a string da instância é `not_fiery`.
2. **Ativação, causalidade e condições:** registrado em `registerGlyphs()` por `getstatic FieryFilter.NOT_INSTANCE` + `register(AbstractSpellPart)`; não é root cast. Durante resolução, `ElementalAbstractFilter.onResolve` chama `SpellContext.setCanceled(true)` quando `shouldAffect` é falso. O campo `inverted` é alternado por `ElementalAbstractFilter.inverted()` e o resultado de `shouldAffect` é `inverted XOR super.shouldAffect(...)`.
3. **Efeitos primários e secundários:** nenhum dano, cura, movimento, mundo ou entidade é produzido pelo filtro. O efeito observável é a continuação ou negação da parte restante do feitiço no contexto Ars; solicitação de resolução não equivale a efeito aceito.
4. **Parâmetros e fórmulas exatos:** `getTypeIndex()` retorna `15`; `shouldResolveOnBlock` retorna `false`; predicado de entidade em `FieryFilter.shouldResolveOnEntity` offsets 0–48: LivingEntity cujo EntityType pertence a `alexthw/ars_elemental/registry/ModRegistry.FIERY` **ou** cujo `LivingEntity.fireImmune()` é verdadeiro; caso contrário falso. Inicializador estático offsets 0–31 cria as duas instâncias com strings literais. `AbstractFilter.getDefaultManaCost` retorna 0 e `AbstractSpellPart.defaultTier` retorna ONE no host 5.14.0.
5. **Grafo técnico e consumidores:** produtor `ArsNouveauRegistry.registerGlyphs`; consumidor `ElementalAbstractFilter.shouldAffect` → `AbstractFilter.shouldAffect` → `shouldResolveOnEntity` da subclasse → `SpellContext.setCanceled`; tags consumidas conforme item 4. Nenhum handler de Black Arcana é criado.
6. **Autoria, estado e persistência:** autor do provedor Alexthw; owner/caster é o contexto de casting Ars. Nenhum NBT, sincronização própria, reload ou persistência é declarado pela classe; `N/A` com justificativa de filtro stateless.
7. **Interoperabilidade e design de perks:** pontos observáveis são a tag consumida, o booleano `inverted` e o callsite de `setCanceled`. São alvos candidatos para documentação, **não hooks homologados**; qualquer mutação depende de boundary provider-native e QA de nível 3. `NO_MUTATION`/fail-closed permanecem.
8. **Validação e pendências:** comandos em [dossiê](../EXACT-STATIC-CONTRACTS-0.7.12.1.md) reproduzem hash, manifesto, `javap -p -s -c` e `-v`. Config implantada, recipes efetivas, Survival/client/server, C2S replay e QA física: `NÃO VERIFICADO`; o escopo está delimitado no dossiê.

---

## Evidência anterior preservada para comparação, sem vigência

### Ars Elemental 0.7.10.1 — Not Fiery (filter)

**✅ Revalidação binária exata (2026-10-13):** `ars_elemental:glyph_not_fiery_filter` é ID de registro estático provado no JAR 0.7.10.1 (SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`) por [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682). `COUNTED_EXACT` para identidade; já contado, **+0**. Afirmações antigas de ID não verificado / `COUNTED_SOURCE_PINNED` abaixo são checkpoints superados. Mana/config/Survival ⚠️. [Dossiê](../EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md).


Estado: **✅ `COUNTED_SOURCE_PINNED` — filtro individualizado** · **⚠️ QA/config pendentes**.

## Identidade source-pinned

- Nome editorial: **Not Fiery**, modo **invertido**.
- **Registry ID source-pinned:** `ars_elemental:glyph_not_fiery_filter`.
- Predicate da dupla: provider `FIERY` tag or `LivingEntity.fireImmune()`.
- Source defaults herdados de `AbstractFilter`: Tier I, mana 0, nenhum augment compatível. `ElementalAbstractFilter` define type index 15 e o tratamento de matching/inverted.
- Provider: `ars_elemental`; JAR físico `ars_elemental-1.21.1-0.7.10.1.jar`, SHA-1 `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`.
- Source pin `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d` e Ars Nouveau API base `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`. **A equivalência byte-a-byte entre o source pin e o JAR físico não está provada.**
- Classificação: `COUNTED_SOURCE_PINNED`, **já incluído na contribuição de 47 objetos** (39 partes de spell e oito rituais); **+0 novas identidades** com esta ficha.
- Config efetiva, receitas implantadas, custos modificados e resultados de gameplay em Survival: **⚠️ NÃO VERIFICADOS**. `MethodCarianPhalanx` está excluído (dev-only); `Nullify Defense` tem receita de aprendizado desativada por source default `frame_skip_recipe=false`.


## Boundary de targeting

Este filtro opera dentro do casting Ars. Não cria por si só root cast, lei/seal Order do Black Arcana, novo evento ofensivo ou segunda checagem independente de seleção. IDs e default source não substituem teste da configuração e do comportamento no pack real.

**Authority:** Ars Nouveau/Elemental controlam targeting, mana, aplicação de efeitos e execução. **⛔** Hook Black Arcana sem contrato provider-native segue fail-closed.

**Fontes:** [matriz](../GLYPHS.md) · [acquisition](../ACQUISITION.md) · [registries](../REGISTRIES.md). Clean-room factual, sem código ou assets upstream.

## Engenharia de perks — filtro real e negação

- **Classe exata:** [FieryFilter.java](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/filters/FieryFilter.java), e base [ElementalAbstractFilter.java](https://github.com/Alexthw46/Ars-Elemental/blob/fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d/src/main/java/alexthw/ars_elemental/common/glyphs/ElementalAbstractFilter.java). Source versionado 0.7.10.1.
- **Identidade e modo:** not-fiery; instância NOT invertida, construída por .inverted(); predicado shouldResolveOnEntity: LivingEntity com ModRegistry.FIERY OU living.fireImmune().
- **Cadeia de filtro:** ElementalAbstractFilter.shouldAffect devolve inverted != super.shouldAffect(hit,level,stats,context,resolver). O NOT troca o resultado, sem alterar tag/atributo da entidade.
- **Cancelamento:** ElementalAbstractFilter.onResolve chama spellContext.setCanceled(true) quando !shouldAffect. shouldResolveOnBlock da base retorna false; comportamento herdado de AbstractFilter em bloco ainda depende da implementação host e precisa de teste.
- **Semântica de perk:** typeIndex=15, sem dano/custo/XP próprios no filtro. Avaliação do predicado não é novo cast; listener de Mastery não pode premiar por target ou por cada filtro. Tags instaladas podem divergir do source; adapter RPG de mutação/targeting permanece ⛔ sem contrato e QA.

---
