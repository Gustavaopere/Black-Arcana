# Spellbook Binding

Registry identity at the official NeoForge 1.21.1 source baseline: `ars_n_spells:spellbook_binding`.

## Evidence status

- Physical provider: Ars 'n' Spells `3.3.4`.
- Implementation evidence: official NeoForge `3.3.0` source pin `a9930223c96806e5d748ea69d02f9a32cab62de9`.
- **✅ 3.3.4 JAR static registry ID:** `ars_n_spells:spellbook_binding`, class `com.otectus.arsnspells.rituals.SpellbookBindingRitual`, gate `IRONS_GATED`; [dossier](../EXACT-BINARY-RITUALS-3.3.4.md), [audit #38336011675](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38336011675). Functional semantics/Survival remain ⚠️.

This ritual is registered by the 3.3.0 NeoForge baseline only when Iron's Spellbooks is loaded. The current physical pack contains Iron's `1.21.1-3.16.3`.

## Semantics

The baseline binds one valid exported Ars carrier scroll into one Iron's spellbook so the serialized Ars spell can appear through Iron's native spell-selection flow.

Validation precedes mutation and includes:

- provider configuration kill switch for Ars spells in Iron's spellbooks;
- exactly one recognized carrier scroll;
- exactly one Iron's spellbook;
- no unrelated item in the ritual area;
- readable/castable Ars payload;
- duplicate rejection;
- provider-defined capacity/proxy-slot availability;
- rollback/failure handling if the native container refuses the entry.

Only after a successful provider append does the ritual consume one scroll. A failed duplicate/full/native-container operation does not become a successful binding.

Baseline search radius: **3 blocks** around the brazier.

The source baseline has a fixed native-wheel proxy pool of **8** slots. A configuration value cannot turn those transport slots into more than the provider's actual proxy capacity.

This is a one-shot `AnsRitual` at the source baseline, using the default **60 server-tick** lifecycle.

## Deduplication boundary

Black Arcana must not allocate `ars_cross_*` ids, rewrite Iron's spellbook containers, bypass the provider kill switch, or create a second native-wheel binding route.

The successful bound spell is still one Ars spell executed through provider routing. It must not be processed once as the proxy and again as the serialized Ars payload.

## Engenharia para perks — métodos source 3.3.3 (não 3.3.4)

- **Source 3.3.3 real:** [`SpellbookBindingRitual.java`](https://github.com/otectus/ars-n-spells/blob/41fac17065c381104b17fdaab307d89ba21b49ab/src/main/java/com/otectus/arsnspells/rituals/SpellbookBindingRitual.java), commit `41fac17065c381104b17fdaab307d89ba21b49ab`; [`AnsRitual.java`](https://github.com/otectus/ars-n-spells/blob/41fac17065c381104b17fdaab307d89ba21b49ab/src/main/java/com/otectus/arsnspells/rituals/AnsRitual.java) para o lifecycle e [`AnsConfig.java`](https://github.com/otectus/ars-n-spells/blob/41fac17065c381104b17fdaab307d89ba21b49ab/src/main/java/com/otectus/arsnspells/config/AnsConfig.java) para defaults. O JAR físico 3.3.4 já teve **identidade/gate** verificados, porém seus métodos não são declarados equivalentes a este source.
- **Gates:** `AnsConfig.ALLOW_ARS_SPELLS_IN_IRONS_SPELLBOOKS.get()` é validado **antes** de classificar itens; se false, retorna DISABLED sem gasto. Consulta AABB.inflate(3); `SpellbookBindingInputs.classify` exige exatamente uma entidade carrier scroll e uma entidade Iron's spellbook, sem itens extras.
- **Delegação:** `IronsSpellbookBinder.bind(credited,scrollStack,bookStack,Caller.RITUAL)` é a autoridade de validação/modificação; retorno `BindResult` tem `ADDED`, `DUPLICATE`, `BOOK_FULL`, `DISABLED`, `NO_BOOK`, `UNCASTABLE`, `NOT_A_CARRIER`, `INVALID_CARRIER`, `FAILED`. Somente `ADDED` prossegue.
- **Settlement e attribution:** em sucesso atualiza stack do livro e faz `scrollStack.shrink(1)`, descartando a entidade de scroll apenas se vazia. `credited` usa `recipient()` do `AnsRitual`; conceder advancement `bind_spell` ocorre só quando `credited` é `ServerPlayer`. O pool `ars_cross_*` de oito slots continua limite da native wheel, não permissivo de uma config=64.
- **Perks:** observar `BindResult.ADDED` via adapter real seria distinto de observar fim do timer de 60 ticks. Não reescrever Iron's spell container, consumir scroll duplicado ou creditar Mastery a qualquer player por proximidade.
- **Estados separados:** ✅ identidade física 3.3.4, ✅ métodos localizados **na linha 3.3.3**, ⚠️ método exato 3.3.4/config instalada/teste Survival/CI ainda não demonstrados; ⛔ adapter RPG de custo/progressão/perk não implementado. Fonte somente para interoperabilidade, clean-room sem replicar implementação.

## Contrato técnico estático — certificação 3.4.3 (artefato SHA-exato)

Artefato: `ars_n_spells-3.4.3.jar`, SHA-1 `540b166576e47c5995e52b1389471846eecf881d`, SHA-256 `872c33575f3be24846c5a8f731f0bb79bcbdd39be4a43dce93e32953bb1192c4`. Evidência agregada: [EXACT-BINARY-3.4.3.md](../EXACT-BINARY-3.4.3.md). As seções 3.3.4/3.3.3 acima são histórico superado e não sustentam esta certificação.
1. **Identidade e proveniência:** `ars_n_spells:spellbook_binding`; classe `com.otectus.arsnspells.rituals.SpellbookBindingRitual`; registrada em `RitualRegistryHandler` offsets 44–47, condicionada a `irons_spellbooks`. Tablet por `recipe/apparatus/spellbook_binding.json`: reagent `novice_spell_book`, pedestais tag `irons_spell_books`, `irons_spellbooks:scroll`, `source_gem_block`, `c:logs/archwood`, custo 2500 Source.

2. **Ativação, causalidade e condições:** `AnsRitual` one-shot, 60 ticks, servidor. `onEnd()` primeiro lê `AnsConfig.ALLOW_ARS_SPELLS_IN_IRONS_SPELLBOOKS` (offset 26); se falso, emite `error.disabled` e retorna. Depois usa `AABB.inflate(3.0d)` (offset 60) e `SpellbookBindingInputs.classify()`. Ramos: `empty_range`, `no_scroll`, `multiple_scrolls`, `no_book`, `multiple_books`, `unexpected_items`, `duplicate`, `book_full`, `disabled`.

3. **Efeitos primários e secundários:** acrescenta a magia ao spellbook nativo de Iron's via `IronsSpellbookBinder` com `Caller.RITUAL` (offset 417), tornando-a uma entrada própria na roda nativa. Falhas duplicadas/livro cheio não acrescentam entrada. Nenhum efeito de combate é aplicado neste ritual.

4. **Parâmetros e fórmulas exatos:** `AABB.inflate(3.0d)`; exatamente 1 scroll e 1 livro (`iconst_1`/`if_icmp`). `AnsConfig.MAX_ARS_CROSS_SPELLS_PER_IRONS_SPELLBOOK` lido em offset 397: default `-1` (sem cap declarado), faixa `-1..64`, com limite runtime de 8 slots de proxy (`ArsCrossProxyRegistry.POOL_SIZE = 8`). `allow_ars_spells_in_irons_spellbooks` default `true` (javap 2113–2116 e 2137–2142).

5. **Grafo técnico e consumidores:** `SpellbookBindingRitual.onEnd()` → config gate → `SpellbookBindingInputs.classify()` → `IronsSpellbookBinder` (`Caller.RITUAL`) → `BindResult` switch → `RitualFeedback.error(...)`/`success`. `IronsBookBindingUtil.effectiveProxyCeiling(int)` aplica o teto de 8.

6. **Autoria, estado e persistência:** iniciador via UUID de `AnsRitual`; o estado resultante vive no spellbook nativo (NBT de Iron's) e no pool de proxies. Persistência detalhada e sincronização não foram verificadas (`NÃO VERIFICADO`).

7. **Interoperabilidade e design de perks:** o gate `allow_...` e o teto de proxy são parâmetros legítimos de leitura; qualquer perk futura deve respeitar a autoridade de Iron's sobre o spellbook. Não registrar magia em segundo inventário nem burlar `book_full`/`duplicate`. `NO_MUTATION`/fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.otectus.arsnspells.rituals.SpellbookBindingRitual` (offsets e switch de `BindResult` conferidos); `...spell.IronsSpellbookBinder`, `...spell.IronsBookBindingUtil.effectiveProxyCeiling`; `AnsConfig` 3.4.3. Config efetiva e QA em spellbook real `NOT_TESTED`.

**Estados separados:** ✅ contrato estático 3.4.3 no JAR exato; ⚠️ config efetiva da instalação `NÃO VERIFICADO`; ⚠️ hook mutador `NOT_VERIFIED` / `NO_MUTATION` / fail-closed; ⚠️ QA físico `NOT_TESTED`; ⛔ implementação/adapter na `main` não reivindicada. Autoauditoria não é revisão independente.
