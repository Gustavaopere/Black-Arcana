# School, Progression and Equipment Bridge

## Evidence boundary

Physical provider: Ars 'n' Spells `3.3.4`.

Detailed implementation facts on this page remain pinned to the audited NeoForge 1.21.1 `3.3.0` source baseline at `a9930223c96806e5d748ea69d02f9a32cab62de9`. Public source reaches 3.3.3; exact 3.3.4 internal parity remains `NÃO VERIFICADO`.

## School resolution authority

The 3.3.0 NeoForge baseline centralizes Ars-glyph school classification in the provider's `SchoolResolver` so school-sensitive subsystems do not independently guess different results.

The audited resolution chain is provider-owned and follows this priority:

1. explicit provider/datapack glyph mapping;
2. declared Ars `spellSchools` metadata;
3. a small registry-path heuristic only as fallback.

A glyph may declare multiple schools. The provider exposes both a deterministic single-school choice for systems that need one credited track and a multi-school result for scaling use cases.

This classification feeds provider concepts such as affinity, progression, scaling, cooldown categorization and UI. Black Arcana must not replace it with registry-name substring guesses.

## Addon-aware resolution

The 3.3.0 release line explicitly adds/validates school-resolution behavior for installed Ars-addon families including Ars Elemental and Ars Zero. Control-flow/forms/filters that do not define the payload school are intended to remain generic rather than stealing school attribution from the actual effect.

The physical pack contains Ars Elemental `0.7.10.1` and Ars Zero `2.0.2`, matching the optional test profiles declared by the NeoForge source baseline.

This does not authorize Black Arcana to hard-code provider addon glyph ids. School ownership remains an Ars 'n' Spells/provider metadata decision.

## Progression / affinity / cooldown bridge

The provider source line maintains cross-system state and event handling for affinity, progression and cooldown behavior on Ars/Iron's casts. The 3.3.0 hardening specifically protects the delegated `ars_cross_*` path from being counted again as if the zero-cost proxy itself were a normal Iron's school spell.

Semantic rule for Black Arcana:

- delegated Ars payload = one real cast;
- Iron's proxy identity = transport;
- provider affinity/progression/cooldown attribution = provider-owned once;
- Black Arcana must not award a second external progression/mastery event merely because both proxy and delegated payload were observable.

RPG Skill Tree remains authority only for its own progression contracts. Similarity between Ars 'n' Spells affinity/progression and RPG Mastery does not create an automatic bridge.

## Equipment cross-feed

At the NeoForge baseline, `EquipmentIntegration` cross-feeds host mana bonuses according to the active mana mode rather than treating every equipment source identically:

- `ISS_PRIMARY` / `HYBRID`: provider can push Ars-derived mana bonuses toward the active Iron's-side shared-pool attributes;
- `ARS_PRIMARY`: the reverse direction is handled through the Ars-side calculation path and the Iron's-targeting bridge clears its own mirrored modifiers;
- `SEPARATE` / `DISABLED`: provider clears shared-pool cross-feed because the pools are independent.

The 1.21.1 source reads Ars 5.x player attributes/perk-derived totals rather than reproducing the removed 1.20.1 per-item mana API path.

## Resonance and shared scaling

Ars 'n' Spells also owns its resonance/scaling contribution to the cross-system bridge. Exact 3.3.4 formulas or signatures are not restated here unless proven on the installed artifact; the important dedup contract is that Black Arcana must not independently mirror the same provider scaling into both host engines.

## Black Arcana boundary

Black Arcana may consume a verified provider result where a real adapter exists, but must not:

- infer provider school from registry-name heuristics when Ars 'n' Spells already resolves it;
- mirror provider affinity/progression/cooldown state as a second authoritative ledger;
- treat an `ars_cross_*` proxy as a separate progression event;
- duplicate equipment bonus cross-feed;
- convert provider affinity/progression automatically into Black Arcana Corruption, Strain, Arcane Danger or RPG Mastery.

If an exact 3.3.4 school/progression/equipment hook is required and has not been verified, the integration fails closed.

## Contrato técnico estático — certificação 3.4.5 (artefato SHA-exato)

Artefato: `ars_n_spells-3.4.5.jar`, SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`, SHA-256 `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`. Evidência agregada: [EXACT-BINARY-3.4.5.md](../EXACT-BINARY-3.4.5.md). As seções 3.3.4/3.3.3 acima são histórico superado e não sustentam esta certificação.
1. **Identidade e proveniência:** raiz `com.otectus.arsnspells.affinity.AffinityCalculator` e `com.otectus.arsnspells.equipment.EquipmentIntegration`; provider `ars_n_spells` 3.4.5 SHA-exato. Inclui `progression.SpellSchool`, `data.AffinityData`, `data.ProgressionData` e `ans_glyph_schools/ars_zero.json`.

2. **Ativação, causalidade e condições:** `enable_affinity_system` default `true` (javap 971–974); `enable_progression_system` default `true` (javap 964–967); `enable_cross_mod_progression` e `enable_cross_mod_combat_stats` são lidos pelo `AnsConfig`. `allow_spell_school_override` controla escolha explícita de escola. `AffinityDecayHandler` aplica decaimento se habilitado.

3. **Efeitos primários e secundários:** `AffinityCalculator.getDamageBonus(String,int)` e `getPenalty(String,int)` existem como fórmulas de afinidade no JAR 3.4.5, mas a varredura de referências do bytecode 3.4.5 não encontrou chamador de produção externo além da própria classe (uso de runtime não comprovado; diagnóstico/comandos não os invocam). O caminho de produção comprovado para multiplicador de afinidade em dano é `AffinityBonuses.getAttributeMultiplier(Player,String)` (consumido por `SpellScalingUtil`, owner de scaling: `cross-mod-damage-scaling.md`). `EquipmentIntegration` agrega atributos e contribuições de poção de equipamento; `CrossModSpell` transporta a escola escolhida. Não concede XP do RPG Skill Tree diretamente.

4. **Parâmetros e fórmulas exatos:** `progression_bonus_per_cast` default `0.001`, faixa `0.0..0.1` (bytecode `defineInRange`, offsets 1202–1215); `progression_bonus_cap` default `0.25`, faixa `0.0..2.0` (offsets 1246–1259); `spell_power_cap` default `3.0`, faixa `1.0..10.0` (offsets 1756–1769); `enable_irons_power_for_ars_damage` e `enable_ars_damage_for_irons_damage` são toggles lidos no `AnsConfig`. O datapack `ars_zero.json` fixa 5 mapeamentos de escola (1 `eldritch`, 4 `generic`).

5. **Grafo técnico e consumidores:** `AffinityData`/`ProgressionData` (`AttachmentTypes`) ← `events.AffinityHandler`/`IronsAffinityHandler`/`AffinityDecayHandler`/`AffinitySyncOnLoginHandler`/`ProgressionHandler`/`IronsProgressionHandler`/`CapabilityResyncHandler`/`SchoolMappingSyncHandler`; `EquipmentIntegration` ← `events.EquipmentHandler` (cross-feed de atributos conforme modo). `SpellScalingUtil` consome `AffinityBonuses`/`IronsSchoolAttributes` para cálculo de poder (owner: `cross-mod-damage-scaling.md`), não `AffinityCalculator.getDamageBonus/getPenalty`. Desconto por curio é raiz separada (`curio-spell-discount.md`), não consumidor de `EquipmentIntegration`.

6. **Autoria, estado e persistência:** afinidade e progressão são dados de jogador em attachments (`AttachmentTypes`); `AffinitySyncOnLoginHandler` e `SchoolMappingSyncHandler` sincronizam ao login/reload. NBT detalhado e persistência entre dimensões não foram verificados (`NÃO VERIFICADO`).

7. **Interoperabilidade e design de perks:** escola/nível/bônus são parâmetros de leitura; futuras perks do RPG Skill Tree devem consultar boundary real, não duplicar acúmulo de afinidade nem conceder XP na raiz do runtime mágico. `NO_MUTATION`/fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.otectus.arsnspells.affinity.AffinityCalculator` (`getDamageBonus`, `getPenalty` confirmados); `...equipment.EquipmentIntegration`; leitura direta do JSON `ans_glyph_schools/ars_zero.json`; `AnsConfig` 3.4.5. Valores efetivos em jogo e QA `NOT_TESTED`.

**Estados separados:** ✅ contrato estático 3.4.5 no JAR exato; ⚠️ config efetiva da instalação `NÃO VERIFICADO`; ⚠️ hook mutador `NOT_VERIFIED` / `NO_MUTATION` / fail-closed; ⚠️ QA físico `NOT_TESTED`; ⛔ implementação/adapter na `main` não reivindicada. Autoauditoria não é revisão independente.
