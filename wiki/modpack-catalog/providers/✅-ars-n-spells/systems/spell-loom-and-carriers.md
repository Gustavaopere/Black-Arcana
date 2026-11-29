# Spell Loom and Carriers

## Evidence boundary

Physical provider: Ars 'n' Spells `3.3.4`.

The original implementation audit is pinned to the NeoForge 1.21.1 `3.3.0` source line at `a9930223c96806e5d748ea69d02f9a32cab62de9`. Public 3.3.3 source at `41fac17065c381104b17fdaab307d89ba21b49ab` materially revises Spell Loom/carrier workflows. Exact 3.3.4 carrier bytecode parity is still `NÃO VERIFICADO`; only the publisher-declared 3.3.4 carrier/payment/protocol delta is treated as release-exact.

## Provider role

The Spell Loom/carrier subsystem is how Ars 'n' Spells turns an arbitrary Ars spell graph into provider-owned serialized carrier state that can cross into supported Iron's workflows.

The provider—not Black Arcana—owns:

- reading supported source spell data;
- deciding whether a target is blank/eligible;
- deciding whether a source is reusable or disposable;
- serializing the cross-spell payload;
- exporting Ars payloads onto supported carrier scrolls;
- allocating/removing native-wheel proxy slots when an Iron's spellbook is involved;
- preserving native/unrelated item state while cleaning ANS-owned state;
- validating provider-defined blacklists and malformed/stale payloads.

## 3.3.0 NeoForge hardening relevant to dedup

The source-release baseline records several correctness fixes:

- preview must not mutate the input;
- reusable books/foci used as sources are returned rather than consumed;
- a filled scroll is not treated as a blank target;
- transcription produces the intended output count and preserves the remainder of stacked blank targets;
- player-triggered cleanup removes all ANS-owned cross-cast state atomically while preserving genuine native spells/unrelated components;
- carrier-aware billing distinguishes reusable books from consumable scrolls.

These behaviors matter because a second serializer/settler in Black Arcana could reintroduce item loss, duplicate spell entries or double payment even if its UI looked equivalent.

## Black Arcana boundary

Black Arcana must not invent a parallel universal spellbook format over these same Ars↔Iron's carriers. It may have its own canonical loadout/casting representation for Black Arcana spells, but external Ars spell graphs stored by Ars 'n' Spells remain provider-owned.

If a future Black Arcana feature needs to reference a provider-bound Ars spell, the safe design is an opaque/provider-native identity or verified adapter—not copying the serialized implementation format into Black Arcana persistence.
## Current release delta

Public 3.3.3 replaces the earlier Loom implementation with the current workstation/carrier architecture and protocol 6. Exact 3.3.4 release evidence then states that carrier revisions cover every native item component, protocol advances to 7, and payment/cast ownership is consolidated. Black Arcana must not maintain a parallel carrier revision, inscription or payment system and must fail closed on unverified 3.3.4 internal hooks.

## Contrato técnico estático — certificação 3.4.3 (artefato SHA-exato)

Artefato: `ars_n_spells-3.4.3.jar`, SHA-1 `540b166576e47c5995e52b1389471846eecf881d`, SHA-256 `872c33575f3be24846c5a8f731f0bb79bcbdd39be4a43dce93e32953bb1192c4`. Evidência agregada: [EXACT-BINARY-3.4.3.md](../EXACT-BINARY-3.4.3.md). As seções 3.3.4/3.3.3 acima são histórico superado e não sustentam esta certificação.
1. **Identidade e proveniência:** raiz `com.otectus.arsnspells.inscription.LoomInscription` e `contract.InscriptionPlan`; provider `ars_n_spells` 3.4.3 SHA-exato. Blocos `block.SpellLoomBlockEntity` e `glyph.GlyphPressBlockEntity` são estações distintas; a Press tem ficha própria.

2. **Ativação, causalidade e condições:** `LoomInscription.plan(IItemHandler)` e `planConversion(...)` constroem um plano imutável antes de qualquer mutação; `apply(...)` só executa após aceitação. `allow_spell_school_override` habilita `planSchoolChange`/`applySchoolChange`. `LoomFeedback` publica o resultado (`Outcome`).

3. **Efeitos primários e secundários:** inscreve/converte portadores (scroll, livro, placa) com NBT de magia e escola, preservando integridade via `util.ArsSpellIntegrity`. Um plano rejeitado não consome insumos; um plano aceito produz um portador, não vários casts.

4. **Parâmetros e fórmulas exatos:** `contract.InscriptionSourceKind`, `CarrierPolicy`, `RoundingRule` e `InscriptionPlanner` definem classificação e limites. `inscribed_ars_default_cooldown_ticks` tem default declarado no `AnsConfig`; `InscribedCooldownPresets` fornece perfis. Não há dano ou AOE nesta raiz.

5. **Grafo técnico e consumidores:** `LoomInscription` → `InscriptionPlanner`/`InscriptionPlan` → `InscriptionOutcome` → `SpellLoomBlockEntity`/`SpellLoomMenu` → `spell.ModDataComponents`/`IronsScrollFactory`. `network.LoomRequestHandler` valida pedidos de cliente; `CarrierReconciler` reconcilia portadores nativos.

6. **Autoria, estado e persistência:** o inventário da loom e o NBT do portador são a fonte de estado; `network.LoomInventoryRevision` detecta revisões. Persistência de blocos e sincronização de GUI não foram verificadas além da fronteira de contrato (`NÃO VERIFICADO`).

7. **Interoperabilidade e design de perks:** plano imutável e `LoomFeedback.Outcome` são pontos de leitura. Black Arcana não deve duplicar inscrição, ignorar `CarrierPolicy` ou criar portador paralelo. `NO_MUTATION`/fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.otectus.arsnspells.inscription.LoomInscription` (métodos `plan`, `planConversion`, `apply*`, `applySchoolChange` confirmados); `...contract.InscriptionPlan`; `AnsConfig` 3.4.3. Config efetiva e QA de loom real `NOT_TESTED`.

**Estados separados:** ✅ contrato estático 3.4.3 no JAR exato; ⚠️ config efetiva da instalação `NÃO VERIFICADO`; ⚠️ hook mutador `NOT_VERIFIED` / `NO_MUTATION` / fail-closed; ⚠️ QA físico `NOT_TESTED`; ⛔ implementação/adapter na `main` não reivindicada. Autoauditoria não é revisão independente.
