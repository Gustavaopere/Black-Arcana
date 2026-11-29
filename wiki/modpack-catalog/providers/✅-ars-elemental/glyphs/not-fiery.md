# Ars Elemental 0.7.11.3 — Not Fiery (filter)

**✅ Contrato técnico estático certificado no artefato físico vigente:** `ars_elemental:glyph_not_fiery_filter` no JAR `ars_elemental-1.21.1-0.7.11.3.jar` (SHA-1 `7757f06e39eb976172e813ff4899411636b4943b`; 2,383,221 bytes). Registro incondicional em `ArsNouveauRegistry.registerGlyphs()` offsets 162–231; dupla normal/invertida com `ars_elemental:glyph_fiery_filter`. [Dossiê SHA-exato](../EXACT-STATIC-CONTRACTS-0.7.11.3.md).

Estado: **✅ contrato estático SHA-exato** · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`. Novo certificado **+1** no ledger canônico; não homologa config efetiva, QA física nem universo integral do provider.

## Contrato vigente 0.7.11.3

1. **Identidade e proveniência:** filtro de categoria invertida; ID `ars_elemental:glyph_not_fiery_filter`; classe `alexthw.ars_elemental.common.glyphs.filters.FieryFilter` com campo `NOT_INSTANCE`; mod id `ars_elemental`; JAR `ars_elemental-1.21.1-0.7.11.3.jar`, SHA-256 `f2cae385ccf7f84b321537dad00c41d8c4a461b66ec240fa9c1b72c18f1adc7d`; Minecraft 1.21.1 / NeoForge / Java 21. A recipe `glyph_\u0001_filter` de `ElementalAbstractFilter` e o namespace `ArsElemental.prefix` provam a forma do ID; a string da instância é `not_fiery`.
2. **Ativação, causalidade e condições:** registrado em `registerGlyphs()` por `getstatic FieryFilter.NOT_INSTANCE` + `register(AbstractSpellPart)`; não é root cast. Durante resolução, `ElementalAbstractFilter.onResolve` chama `SpellContext.setCanceled(true)` quando `shouldAffect` é falso. O campo `inverted` é alternado por `ElementalAbstractFilter.inverted()` e o resultado de `shouldAffect` é `inverted XOR super.shouldAffect(...)`.
3. **Efeitos primários e secundários:** nenhum dano, cura, movimento, mundo ou entidade é produzido pelo filtro. O efeito observável é a continuação ou negação da parte restante do feitiço no contexto Ars; solicitação de resolução não equivale a efeito aceito.
4. **Parâmetros e fórmulas exatos:** `getTypeIndex()` retorna `15`; `shouldResolveOnBlock` retorna `false`; predicado de entidade em `FieryFilter.shouldResolveOnEntity` offsets 0–48: LivingEntity cujo EntityType pertence a `alexthw/ars_elemental/registry/ModRegistry.FIERY` **ou** cujo `LivingEntity.fireImmune()` é verdadeiro; caso contrário falso. Inicializador estático offsets 0–31 cria as duas instâncias com strings literais. Custos, tier e augments own são `N/A` nesta classe; herança de `AbstractFilter` não foi reauditada no JAR `ars_nouveau-1.21.1-5.13.5.jar` deste lote e permanece `NÃO VERIFICADO` para o artefato atual.
5. **Grafo técnico e consumidores:** produtor `ArsNouveauRegistry.registerGlyphs`; consumidor `ElementalAbstractFilter.shouldAffect` → `AbstractFilter.shouldAffect` → `shouldResolveOnEntity` da subclasse → `SpellContext.setCanceled`; tags consumidas conforme item 4. Nenhum handler de Black Arcana é criado.
6. **Autoria, estado e persistência:** autor do provedor Alexthw; owner/caster é o contexto de casting Ars. Nenhum NBT, sincronização própria, reload ou persistência é declarado pela classe; `N/A` com justificativa de filtro stateless.
7. **Interoperabilidade e design de perks:** pontos observáveis são a tag consumida, o booleano `inverted` e o callsite de `setCanceled`. São alvos candidatos para documentação, **não hooks homologados**; qualquer mutação depende de boundary provider-native e QA de nível 3. `NO_MUTATION`/fail-closed permanecem.
8. **Validação e pendências:** comandos em [dossiê](../EXACT-STATIC-CONTRACTS-0.7.11.3.md) reproduzem hash, manifesto, `javap -p -s -c` e `-v`. Config implantada, recipes efetivas, Survival/client/server, C2S replay e QA física: `NÃO VERIFICADO`; o universo integral do provider não foi fechado.

---

## Checkpoint histórico 0.7.10.1 (preservado; não certifica o artefato atual)
