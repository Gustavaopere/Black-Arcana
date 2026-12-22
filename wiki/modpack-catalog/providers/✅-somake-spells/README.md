# Somake Spells — current physical 1.0.9 / historical exact 1.0.8-fix audit

Status: `✅ CATALOGED / CURRENT PHYSICAL 1.0.9 / PHYSICAL SHA-1 = EXACT PUBLISHER FILE 8867079 / COMPLETE 83-ID OBJECT CATALOG / EXACT 83-ID REGISTRY / CURRENT MOD-COMPOSITION REGISTRATION OUTCOME 83/83 / SPELL-LOCK DEFAULT FALSE / DEPLOYED HOST+LOCK CONFIG + SURVIVAL REACHABILITY OPEN / CONDITIONAL +0 / FAIL-CLOSED`

> Folder-prefix rule (2026-09-29): **✅ means the current semantic/action denominator is fully cataloged and materialized.** Deployed config, reachability or runtime QA may still keep individual identities conditional or outside the strict numerator; those conditions remain documented here and do not make the folder structurally partial.

## Current installed identity — 1.0.9

Current sibling modlist authority rechecked at `Gustavaopere/neoforge-rpg-skilltree@de80b186357cad20ba5b81892a8682777e96e35a` preserves the 1.0.9 physical line and supersedes the former 1.0.8-fix physical-line claim:

- JAR: `somakespells-1.0.9-1.21.1.jar`
- Mod id: `somakespells`
- Runtime: `1.0.9`
- Minecraft / loader: `1.21.1` / NeoForge
- Physical SHA-1: `171841ac9f802be9309ecc166c1d972ac6d404c0` — captured by the hash-bearing physical modlist checkpoint dated 2026-09-16 and equal to exact CurseForge File `8867079`
- CurseForge Project ID: `1461634`
- Exact File ID: `8867079`
- File date/type: `2026-09-12`, Release
- Curse Maven: `curse.maven:somake-spells-irons-spells-addon-1461634:8867079`
- Publisher: TeenLe
- License: `All Rights Reserved`
- Exact public source revision: **not located**
- Provider class: `SPELL PROVIDER / CONTENT + PROGRESSION ADDON`
- Casting substrate: Iron's Spells 'n Spellbooks
> **⚠️ Installed binary drift (verification 22/12/2026):** the current physical installation contains `somakespells-1.1.0-1.21.1.jar` (SHA-1 `4ba6b4be915fcccacb928af2f742253362d57d9a`, 3420321 bytes), divergent from the documented 1.0.9 artifact above. The cataloged static contract remains scoped to 1.0.9; the installed 1.1.0 binary is `NOT VERIFIED` — no re-certification without re-audit; new-version behavior not inferred. The documented 1.0.9 physical pin equals exact CurseForge File `8867079`; the installed 1.1.0 is a newer publisher artifact.

The previous exact physical SHA-1 `b0ad94c1504709662bee2d08700375ccecbb5ec7`, File ID `8417850` and 67-registry audit apply to **1.0.8-fix only**. They remain historical checkpoint evidence and must not be presented as the current 1.0.9 registry.

See [`CURRENT-1.0.9-REVALIDATION-CHECKLIST.md`](CURRENT-1.0.9-REVALIDATION-CHECKLIST.md) and [`PHYSICAL-1.0.9-FINGERPRINT-CHECKPOINT.md`](PHYSICAL-1.0.9-FINGERPRINT-CHECKPOINT.md).

## Blood Cut 1.0.9 — evento de dano registrado no classfile (21/10/2026)

[Auditoria Java21 #39550061369](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39550061369) identifica **EventBusSubscriber** na classe BloodCutEffect e **SubscribeEvent** em onLivingDamage(LivingDamageEvent.Post). O método tem 103 instruções, cinco desvios e chama simbolicamente DamageSources.applyDamage. A fórmula getDamageModifier e condições contra recursão não foram certificadas; o runtime real ainda requer QA. A evidência integral está em [EXACT-BINARY-BLOOD-CUT-EVENT-1.0.9.md](EXACT-BINARY-BLOOD-CUT-EVENT-1.0.9.md) e na [ficha individual](registry-1.0.9/blood-cut.md). Nenhum novo spell, perk mutadora ou adapter foi integrado.

## Historical Phase 2BF exact-artifact reconciliation — 1.0.8-fix

Phase 2AI correctly stopped at the publisher evidence ceiling. Phase 2BF supersedes only that technical ceiling by materializing the exact CurseForge/Curse Maven File ID `8417850` and requiring SHA-1 equality with the physical modlist: `b0ad94c1504709662bee2d08700375ccecbb5ec7`.

For the historical 1.0.8-fix artifact, clean-room inspection closed that artifact's spell registry at **67 provider registrations**: 67 `DeferredHolder<AbstractSpell, ...>` fields, 67 unique `DeferredRegister.register(String, Supplier)` spell IDs and 67 standalone provider `*Spell` classes. Six registrations are optional-provider gated: three by `ModList.isLoaded("mowziesmobs")` and three by `MagicFromTheEastCompat.isLoaded()`, whose exact implementation tests `ModList.isLoaded("iss_magicfromtheeast")`. At that historical checkpoint, both mod IDs were physically present, so all **67/67 registry identities were active under the then-current optional-provider set**. This statement does not prove the 1.0.9 registry.

That historical audit closed 1.0.8-fix registry identity, not 1.0.9 registry identity and not semantic reachability. Somake registers `enableSpellLockSystem` as a `COMMON` config in `somakespells/general/common.toml`; its code default is `false`, and `PlayerSpellMastery.getUnlockedLevel()` returns `100` while disabled. When enabled, the provider's `/somake` command surface is permission-level 2 and the pre-cast path can reject unlearned spell levels. The deployed pack's actual COMMON config value is not present in the repository or supplied project files, and complete object-level survival acquisition/reachability is not yet proven. Under the canonical ledger rule, the 67 identities therefore remain `CONDITIONAL` and contribute **+0** to the strict semantic sum.

See [`EXACT-1.0.8-FIX-ARTIFACT-AUDIT.md`](EXACT-1.0.8-FIX-ARTIFACT-AUDIT.md) and [`../../meta/PHASE2BF-SOMAKE-1.0.8-FIX-EXACT-CHECKPOINT.md`](../../meta/PHASE2BF-SOMAKE-1.0.8-FIX-EXACT-CHECKPOINT.md).

## Current public scope

The current publisher page describes Somake as adding **over 50 spells** with emphasis on Lightning, Fire, Aqua and Symmetry, plus Blood/Ender content and elemental `charges`, including addon element integrations.

It also documents a Somake **Aqua School** for 1.21.1, equipment/armor, evolving Grimoires, tier-book progression / Upgrade Forge from the release lineage and a Soul Fire / Infernal Fire ritual progression using Cataclysm's Altar of Ignis.

`50+` is a publisher scale statement, **not** a verified current registry count. The changelog history itself names more Blood content than the current page's simplified `1 Blood` summary would suggest, so school totals are not inferred from marketing prose.

## Historical exact 1.0.8-fix

File ID `8417850` is the historical 1.0.8-fix artifact. It repairs **Symmetry** and **Spirit Elemental Charges**, which were not applying their buffs.

This proves those charge surfaces for the 1.0.8-fix artifact only. It does not establish their current 1.0.9 registry state, internal IDs, formulas, stack rules, persistence or API.

## Catalog files

- [PUBLIC-NAMED-SPELLS.md](PUBLIC-NAMED-SPELLS.md) — spell names explicitly demonstrated by publisher changelogs, with current-line vs historical states;
- [PUBLIC-CHANGELOG-AUDIT.md](PUBLIC-CHANGELOG-AUDIT.md) — release-by-release 1.0.x evidence;
- [PROGRESSION-EQUIPMENT.md](PROGRESSION-EQUIPMENT.md) — books, Grimoires, Upgrade Forge, ritual path and equipment;
- [TECHNICAL-AUDIT.md](TECHNICAL-AUDIT.md) — exact artifact/provenance/dependency/QA boundary;
- [CURRENT-1.0.9-REVALIDATION-CHECKLIST.md](CURRENT-1.0.9-REVALIDATION-CHECKLIST.md) — authoritative current-line closure gates for 1.0.9;
- [EXACT-1.0.9-RESOURCE-AUDIT.md](EXACT-1.0.9-RESOURCE-AUDIT.md) — exact publisher-release hash/metadata/resource evidence for 1.0.9;
- [EXACT-1.0.9-REGISTRY-AUDIT.md](EXACT-1.0.9-REGISTRY-AUDIT.md) — exact hash-matched physical/release registry closure: 83 declared IDs, +17/-1 delta, current optional-registration topology and host override facts;
- [EXACT-1.0.9-REGISTRATION-GATE-MAP.md](EXACT-1.0.9-REGISTRATION-GATE-MAP.md) — exact 67 unconditional + 16 optional-provider-gated mapping and current-pack 83/83 registration outcome;
- [SPELL-CATALOG-1.0.9.md](SPELL-CATALOG-1.0.9.md) — current 83-ID registry inventory; active by current mod composition but not yet strict-counted;
- [MAGIC-CARDS-1.0.9.md](MAGIC-CARDS-1.0.9.md) — 83 current exact registry identities materialized as individual cards under `registry-1.0.9/`; registration admitted 83/83 by current composition, strict count still conditional;
- [EXACT-1.0.8-FIX-ARTIFACT-AUDIT.md](EXACT-1.0.8-FIX-ARTIFACT-AUDIT.md) — historical 1.0.8-fix hash-matched registry/gate/config facts;
- [INTEGRATION-RULES.md](INTEGRATION-RULES.md) — Black Arcana authority and fail-closed rules;
- [AQUA-TRAVELOPTICS-CURRENT-COEXISTENCE-CHECKPOINT.md](AQUA-TRAVELOPTICS-CURRENT-COEXISTENCE-CHECKPOINT.md) — current dual-installed Somake↔Traveloptics Aqua authority boundary.

School directories already present in this provider tree remain organizational placeholders until exact current membership can be proven. Historical changelog school labels do not justify manufacturing a complete school-first registry.

## Publisher compatibility — 1.21.1

Current description:

- L_Ender's Cataclysm — required;
- Apothic Attributes — required;
- Magic From the East — optional;
- Born in Chaos — optional;
- Geomancy Plus — optional;
- Tunes 'n Tomes — optional.

The 1.0.8 changelog explicitly says Magic From the East and Born in Chaos are **no longer mandatory**, which prevails over stale/generic relation metadata.

### Latest explicit provider-stack physical checkpoint

The following presence list originated from the earlier complete provider-stack physical checkpoint used by this dossier. Current sibling authority `neoforge-rpg-skilltree@de80b186357cad20ba5b81892a8682777e96e35a` now confirms both Somake row #513 and Traveloptics row #550, while also preserving the three exact Somake registration-gate providers — Mowzie's Mobs, ISS: Magic From The East and Legendary Monsters.

Present at that checkpoint:

- Iron's Spells 'n Spellbooks `1.21.1-3.16.3`;
- L_Ender's Cataclysm `3.33`;
- Apothic Attributes `2.10.1`;
- Magic From the East / `iss_magicfromtheeast` `1.1.5`;
- Born in Chaos `1.7.6`;
- GTBC's Geomancy Plus `1.1.0-1.21.1`;
- Tunes 'n Tomes `1.1.0-HOTFIX`;
- Mowzie's Mobs `1.8.2`;
- T.O Magic n' Extras / `traveloptics` `4.4.0.1-1.21.1`.

Not located at that checkpoint:

- Better Combat.

Exact 1.0.9 clean-room registration-gate audit now closes the current predicate topology rather than carrying forward 1.0.8 assumptions. `ModSpells` caches exactly three registration booleans: `MOWZIE_LOADED` from `ModList.isLoaded("mowziesmobs")`, `ISS_LOADED` from `MagicFromTheEastCompat.isLoaded()`, and `LEGENDARY_MONSTERS_LOADED` from `LegendaryMonstersCompat.isLoaded()`. The exact ID mapping is preserved in [`EXACT-1.0.9-REGISTRATION-GATE-MAP.md`](EXACT-1.0.9-REGISTRATION-GATE-MAP.md).

The current pack contains all three required providers — Mowzie's Mobs, ISS: Magic From The East and Legendary Monsters — so the current mod-composition registration outcome is **83/83 declared Somake spell IDs active by registration predicate**. This closes registration composition only. It does not establish effective Iron's `enabled` / `allow_crafting`, deployed Somake spell-lock state or survival acquisition.

## Aqua authority / current T.O Magic coexistence

Somake states that Aqua was created to cover the absence of Aqua/T.O Magic on 1.21.1 and that its Aqua content would migrate if T.O Magic officially updated.

Current physical authority confirms `traveloptics-4.4.0.1-1.21.1.jar` is still installed at SHA-1 `7b74816e89cc15dd0b5a31d9ea1e456024e8fae4`; the T.O Magic publisher labels that 1.21.1 build **`DEPRECATED DONT USE Alpha-4.4.0.1-1.21.1`**.

The exact publisher File `6342780` Traveloptics registry contains 33 active spell IDs and **no Aqua spell registration**. Its Aqua focus tag and residual localization are not active-registry proof. The current physical Traveloptics bytes are nevertheless `OTHER_VERIFIED`, so their exact-current registry delta remains unmaterialized. Duplicate Somake↔T.O Aqua behavior is therefore a **current conditional coexistence question, not a proven collision and not a resolved non-issue**. See [`AQUA-TRAVELOPTICS-CURRENT-COEXISTENCE-CHECKPOINT.md`](AQUA-TRAVELOPTICS-CURRENT-COEXISTENCE-CHECKPOINT.md).

## Publicly named current-line spell evidence

The exact 1.0.9 File `8867079` changelog explicitly publishes **16 spell names** in its **New Spells** section: ten Spirit/Evocation, one Holy, one Sound, one Aqua and three Blood. These names and publisher-level semantics are materialized separately in [`CURRENT-1.0.9-PUBLIC-NAMED-SPELLS.md`](CURRENT-1.0.9-PUBLIC-NAMED-SPELLS.md).

That ledger remains naming/semantic provenance only. Registry identity is now closed separately by the exact 1.0.9 structural audit at **83 declared IDs**; publisher names/localization still do not establish school mechanics, active deployed registration, host enablement or survival reachability.

## Authority / deduplication

Somake owns its provider-specific spell semantics, Aqua/Symmetry content it registers, Elemental Charges, tier-book/Grimoire/Upgrade Forge progression, Soul Fire/Infernal Fire ritual progression and item/equipment evolution.

Black Arcana must not create a parallel Somake charge ledger, duplicate provider ritual completion/rewards, write guessed Somake school/spell IDs, duplicate generic Water Control/damage-link/heal-link/blood-zone/fire-vortex mechanics without a material forbidden-magic delta, or transfer Somake runtime authority to RPG Skill Tree.

RPG Skill Tree may provide progression/mastery/perks only through a real contract. It does not own Somake casting/resources or Black Arcana magic runtime.

## Evidence ceiling

- current installed filename/runtime — `HIGH`, sibling modlist identifies `somakespells-1.0.9-1.21.1.jar` / runtime `1.0.9`;
- exact 1.0.9 publisher release identity/hash — `HIGH`, File `8867079` / SHA-1 `171841ac9f802be9309ecc166c1d972ac6d404c0`;
- current physical-pack byte equality to that release — `HIGH / HASH-MATCHED`: physical SHA-1 `171841ac9f802be9309ecc166c1d972ac6d404c0` equals exact File `8867079`; this closes artifact equality but not the assembled active subset, config or reachability;
- exact current 1.0.9 physical/release registry declaration — `HIGH / HASH-MATCHED`: 83 fields + 83 register calls + 83 unique IDs + 83 top-level spell classes;
- exact current 1.0.9 optional-registration mapping — `HIGH / EXACT-BINARY`: 67 unconditional IDs + 16 unique conditional IDs gated only by Mowzie's Mobs, ISS: Magic From The East and/or Legendary Monsters;
- current-pack registration outcome — `HIGH / COMPOSITION-CLOSED`: all three registration-gate providers are physically installed, therefore 83/83 declared IDs satisfy Somake's own registration predicates in the current pack;
- `enableSpellLockSystem` symbol + `somakespells/general/common.toml` path + code default — `CURRENT 1.0.9 REVALIDATED`; exact boolean default is `false`, while the effective deployed value remains open;
- deployed value of the relevant current COMMON config — `UNVERIFIED`;
- complete object-level survival acquisition/reachability — `UNVERIFIED / CONDITIONAL`;
- values/formulas/stable integration API/hooks/networking/persistence — `UNVERIFIED / FAIL-CLOSED` except for narrow facts explicitly recorded by the artifact audit;
- Somake Aqua focus/acquisition/reachability — `UNVERIFIED / CONDITIONAL`; Traveloptics is currently installed, while its publisher baseline has no active Aqua spell IDs and its exact-current `7b74816e...` registry delta remains unverified. Aqua coexistence/authority therefore stays `CURRENT CONDITIONAL / FAIL-CLOSED`.

The ARR artifact was inspected only to retain factual hash/metadata, resource/registry identities, class/member signatures and narrow control-flow/config predicates needed for catalog interoperability. No implementation body, source reconstruction, asset, model, sound or upstream prose is copied/adapted or treated as reusable material.


## Blood Cut 1.0.9 — CFG normal e fórmula derivada do bytecode (21/10/2026)

[Auditoria Java21 #39553030589](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39553030589), SHA1 físico/publicador validado e **41 testes sintéticos**: handler `onLivingDamage` possui 2 caminhos normais para a chamada a `applyDamage` e 3 caminhos de saída sem a chamada. O getter `getDamageModifier(int,LivingEntity)` retorna `((float)(a+1) * (e != null ? getEntityPowerMultiplier(e) : 1.0f)) * 0.1f` (duas multiplicações float; retorno estático, não dano real). [Prova de CFG e float](EXACT-BINARY-BLOOD-CUT-CFG-MODIFIER-1.0.9.md). Os gates de perks, evento vivo, config, Survival e deduplicação de Mastery seguem ⚠️/⛔.


## Blood Cut — literal de lifesteal (21/10/2026, PR #860)

A [auditoria Java 21 #39594615862](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39594615862) no Somake 1.0.9 físico validou 51 testes sintéticos e provou `ldc 0.15f` diretamente antes do setter `SpellDamageSource.setLifestealPercent(float)` no método `getDamageSource` de sete instruções. Esse valor é um **argumento de setter**, não prova de 15% de cura efetiva. [Dossiê SHA-exato](EXACT-BINARY-BLOOD-CUT-LIFESTEAL-1.0.9.md). Nenhum adapter/perk mutadora autorizado.

## Blood Cut 1.0.9 — prova causal de evento Post (21/10/2026)

A [auditoria física Java21 #39599959888](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39599959888) provou a entidade `LivingEntity` de `DamageSource.getEntity` como receptor do efeito `BLOOD_CUT`, fonte do amplificador e parâmetro de `getDamageModifier`. O retorno multiplica `event.getNewDamage()`, e fontes `SpellDamageSource` são excluídas antes desse cálculo. **73 testes sintéticos**; o resultado final de dano, nested events, perks mutadoras e gameplay continuam ⚠️/⛔. [Dossiê causal](EXACT-BINARY-BLOOD-CUT-CAUSAL-EVENT-1.0.9.md).

## Blood Cut 1.0.9 — receiver do applyDamage e sobrecargas (21/10/2026, PR #862)

A [prova exata Java 21 #39604864087](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39604864087), com 86 testes sintéticos, identifica o alvo `event.getEntity()`, float `local_3` e origem `BloodCutSpell.getDamageSource(local_1)` na chamada `DamageSources.applyDamage`. O método retorna booleano descartado. **A sobrecarga de 1 argumento da fonte usada nesse handler não é a mesma sobrecarga de 2 argumentos que contém `setLifestealPercent(0.15f)`.** Healing host e contrato de perk continuam condicionados/bloqueados. [Dossiê completo](EXACT-BINARY-BLOOD-CUT-APPLY-DAMAGE-1.0.9.md).

## Blood Cut — fonte secundária e lifesteal `0.15f` (21/10/2026)

[Auditoria Java 21 #39613550972](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39613550972): **97 testes sintéticos**, Somake 1.0.9 e Iron's API 3.16.3 hash-pinned. O método de um `Entity` herdado do Iron's chama virtualmente `getDamageSource(e,e)`, com o mesmo `Entity` nas duas posições. A override do Somake chama `super` e executa `setLifestealPercent(0.15f)`. **O vínculo compilado entre as sobrecargas está agora certificado**; cura efetiva e perks mutadoras continuam ⚠️/⛔. [Dossiê](EXACT-BINARY-BLOOD-CUT-IRONS-VIRTUAL-LIFESTEAL-1.0.9.md).

## Blood Cut — processamento de cura no Iron's (21/10/2026; PR #864)

[Java21 #39620547789](https://github.com/Gustavaopere/Black-Arcana/actions/runs/39620547789) aprova **107 testes sintéticos** e demonstra no runtime oficial Iron's 3.16.3 SHA-256 `13d644474ddba4f8478b4ce68294687fd509c994b3f344a224142b102dbe6f73` a chamada condicionada `LivingEntity.heal(getLifestealPercent() × event.getNewDamage())` na entidade de origem da fonte de dano, não na vítima. A conexão com `BloodCutSpell.setLifestealPercent(0.15f)` está atestada estaticamente. **Gameplay real, caps e política de perks continuam pendentes/bloqueados.** [Dossiê](EXACT-BINARY-BLOOD-CUT-IRONS-3163-POSTHIT-HEAL-1.0.9.md).
