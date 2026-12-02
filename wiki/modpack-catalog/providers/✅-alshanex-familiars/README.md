# Alshanex's Familiars 4.0.3 — exact artifact catalog (baseline histórica)

> **Gate de versão vigente — 01/12/2026.** Este dossiê e as fichas de 4.0.3 são evidência histórica SHA-exata, não prova do stack atualmente declarado. A [modlist do RPG Skill Tree, commit `79e0af048234188e026ccd88a82bcbbc71cf0a5e`](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/79e0af048234188e026ccd88a82bcbbc71cf0a5e/PROJECT-INSTRUCTIONS/modlist/modlist.md) registra a atualização declarada pelo usuário em 22/11/2026. A cópia local nova e seus hashes não foram inspecionados.
>
> | Artefato | Baseline auditada | Versão declarada vigente / distribuição oficial |
> |---|---|---|
> | Alshanex | 4.0.3, CF 8675568, SHA-1 `e5051c2385a426d05bf203ba8081a23d891f6686` | [5.1, CF 9681347](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347) — `alshanex_familiars-1.21.1_v5.1.jar` |
> | Iron's Spells | 3.16.3, CF 8680204, SHA-1 `017fd8140c477f9ae602cf95594f1c23bef1d6e3` | [3.16.4, CF 9702219](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219) — `irons_spellbooks-1.21.1-3.16.4.jar` |
> | FamiliarsLib | distribuição 1.7.1, metadata 1.21.1-1.7 | [2.1, CF 9681334](https://www.curseforge.com/minecraft/mc-mods/familiarslib/files/9681334) — `familiarslib-1.21.1-2.1.jar` |
>
> **Estado:** 12/18 contratos estáticos no recorte histórico 4.0.3 (11 rituais e End Mayhem, após #1314); universo 5.1 e cobertura estática vigente **NÃO VERIFICADOS**. Não transferir automaticamente os 18 IDs/12 certificados, nem invalidar os certificados históricos. Os números do [índice](INDEX.md) ainda são recorte de fichas observadas e não um denominador para 5.1. Os dossiês da modlist registram mudanças de armazenamento/limites de familiars e alterações de UI/configuração; isso justifica reconciliação causal, mas não comprova alteração de cada magia.
>
> **Próximo passo:** obter os três JARs de distribuição exatos e hashes locais correspondentes (ou snapshot físico atualizado); inventariar registries, receitas, ações e consumidores relevantes em 5.1, reconciliar IDs adicionados/removidos/migrados com o recorte 4.0.3 e comparar somente classes/recursos causalmente relevantes antes de reaproveitar evidência. Fire Fist é a primeira ficha de spell não certificada no recorte histórico; não investir em fechar 4.0.3 como se fosse vigente. Se faltar identidade física, manter a prova publisher distinta. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Nenhum novo objeto ou certificado é contado por este gate.

## Status

`EXACT PHYSICAL 4.0.3 / EXACT PUBLISHER FILE 8675568 / EXACT JAR HASH-MATCHED / 7/7 PROVIDER SPELL REGISTRATIONS / 11/11 PACKAGED RITUAL_RECIPE IDENTITIES / SOUND OWNERSHIP MIGRATED TO TUNES / 18 COUNTED SEMANTIC MAGICS / RUNTIME QA + ADAPTER SEAM PENDING`

## Installed authority — snapshot histórico 4.0.3

- provider: **Alshanex's Familiars**
- mod id: `alshanex_familiars`
- installed JAR: `alshanex_familiars-1.21.1_v4.0.3.jar`
- runtime version: `1.21.1_v4.0.3`
- Minecraft / loader: NeoForge 1.21.1
- physical SHA-1: `e5051c2385a426d05bf203ba8081a23d891f6686`
- CurseForge project / exact file: `1171602 / 8675568`
- exact file published: `2026-08-18`, Release
- declared license: **All Rights Reserved**
- required ecosystem: Iron's Spells 'n Spellbooks + FamiliarsLib infrastructure

The physical modlist remains authority for installed identity. Phase 2BD independently materialized Curse Maven File ID `8675568` in an isolated GitHub Actions audit and verified byte identity against the physical SHA-1 before inspecting factual archive/registry metadata. See [`EXACT-4.0.3-ARTIFACT-AUDIT.md`](EXACT-4.0.3-ARTIFACT-AUDIT.md).

## Exact provider-owned spell inventory — 7

The exact JAR contains one `DeferredRegister<AbstractSpell>` surface in `PetSpellRegistry`. Its static initializer assigns seven spell fields through seven `registerSpell` calls with no conditional branch in that initializer. Class literals and the provider's own translation keys converge on these seven current IDs:

| Registry field | Provider class | Exact spell ID | Catalog |
|---|---|---|---|
| `SUMMON_SHADOW` | `ShadowSummonSpell` | `alshanex_familiars:summon_shadows` | [Summon Shadows](spells/summon-shadows.md) |
| `ICE_AGE` | `IceAgeSpell` | `alshanex_familiars:ice_age` | [Ice Age](spells/ice-age.md) |
| `ICE_CHAMBER` | `IceChamberSpell` | `alshanex_familiars:ice_chamber` | [Ice Chamber](spells/ice-chamber.md) |
| `MEGIDO` | `MegidoSpell` | `alshanex_familiars:megido` | [Megido](spells/megido.md) |
| `HIKEN` | `HikenSpell` | `alshanex_familiars:fire_fist` | [Fire Fist](spells/fire-fist.md) |
| `MAYHEM` | `EndMayhemSpell` | `alshanex_familiars:end_mayhem` | [End Mayhem](spells/end-mayhem.md) |
| `FAMILIAR_SWAP` | `SwitcherooSpell` | `alshanex_familiars:switcheroo` | [Switcheroo](spells/switcheroo.md) |

The current identity inventory contains seven spells. End Mayhem has an individual static contract with exact host settings, target selection, seven projectile variants, and Dragon Warrior dispatch. [End Mayhem audit](EXACT-4.0.3-END-MAYHEM.md) Mana, cooldown, level scaling, damage formula, exact targeting details and acquisition remain provider-owned and are `NÃO VERIFICADO` in the individual pages unless supported by separate current evidence.

## Exact packaged ritual inventory — 11

The exact JAR packages eleven JSON resources whose type is precisely `alshanex_familiars:ritual_recipe`. They are discrete provider ritual identities under the semantic-magic ledger, not ordinary crafting recipes:

| Ritual recipe ID | Result ID | Catalog |
|---|---|---|
| `archmage_shard` | `alshanex_familiars:archmage_shard` | [Archmage Shard](rituals/archmage-shard.md) |
| `druid_shard` | `alshanex_familiars:druid_shard` | [Druid Shard](rituals/druid-shard.md) |
| `frostling_shard` | `alshanex_familiars:frostling_shard` | [Frostling Shard](rituals/frostling-shard.md) |
| `hunter_shard` | `alshanex_familiars:hunter_shard` | [Hunter Shard](rituals/hunter-shard.md) |
| `lightning_mage_shard` | `alshanex_familiars:lightning_mage_shard` | [Lightning Mage Shard](rituals/lightning-mage-shard.md) |
| `magic_power_tier_2` | `alshanex_familiars:magic_power_tier_2` | [Magic Power Tier 2](rituals/magic-power-tier-2.md) |
| `magic_power_tier_3` | `alshanex_familiars:magic_power_tier_3` | [Magic Power Tier 3](rituals/magic-power-tier-3.md) |
| `magic_resist_tier_2` | `alshanex_familiars:magic_resist_tier_2` | [Magic Resist Tier 2](rituals/magic-resist-tier-2.md) |
| `magic_resist_tier_3` | `alshanex_familiars:magic_resist_tier_3` | [Magic Resist Tier 3](rituals/magic-resist-tier-3.md) |
| `summoner_shard` | `alshanex_familiars:summoner_shard` | [Summoner Shard](rituals/summoner-shard.md) |
| `truth_mirror` | `alshanex_familiars:truth_mirror` | [Truth Mirror](rituals/truth-mirror.md) |

The eleven packaged ritual recipes have individual static technical contracts. Each card covers the exact ingredients, altar geometry, 100 valid increments, and Automator transfer rules. Druid and both tier 3 upgrades retain a required catalyst. The seven spells remain separate in the provider index. [Ritual audit](EXACT-4.0.3-REMAINING-RITUALS.md) · [Provider index](INDEX.md)

## Semantic-magic result

Under [`../../meta/SEMANTIC-MAGIC-COVERAGE.md`](../../meta/SEMANTIC-MAGIC-COVERAGE.md):

- provider-owned standalone spells: **7**;
- provider-owned custom ritual identities: **11**;
- Alshanex semantic contribution: **18**;
- evidence state: `COUNTED_EXACT` for current identity/count inventory.

Familiar AI abilities, passives, lifecycle actions and casts of external Iron's spells remain excluded. They do not mint duplicate spell identities.

## 4.0 ownership migration — Sound remains Tunes-owned

The version-specific 4.0 release moved Sound-school content out of Alshanex's Familiars and into Tunes n' Tomes. Generic/stale Bard/Sound prose is therefore historical context only. The current pack contains Tunes n' Tomes `1.1.0-HOTFIX`; its 16 counted Melodic spells remain owned and counted there exactly once.

## Authority and integration boundary

- **FamiliarsLib** owns its familiar framework/lifecycle surfaces.
- **Alshanex's Familiars** owns these seven provider spell identities, eleven provider ritual identities, familiar content and provider-local progression/items.
- **Tunes n' Tomes** owns the migrated Sound/Melodic spell content.
- **Iron's Spells** owns the generic spellcasting substrate and any external Iron's spells selected/cast by familiars.
- **Black Arcana** owns its own casting, spell domains, hazards, rituals, persistence, costs, cooldowns, targeting, Corruption, Strain, Arcane Danger, Backlash and `WorldEffectPolicy`.

No Black Arcana runtime adapter is created by this catalog closure. Stage 07.07 familiar ownership remains fail-closed until a stable provider-native ownership/lifecycle seam is verified and server-side revalidation is designed against the exact provider stack.

## Remaining gates outside catalog identity/count closure

1. dedicated runtime QA for Alshanex 4.0.3 + FamiliarsLib 1.7.1 + Tunes n' Tomes 1.1.0-HOTFIX + Iron's 3.16.3;
2. exact numerical spell mechanics where required for later capability deduplication;
3. exact ritual ingredient/condition/settlement details where required for integration or balance;
4. stable provider-native ownership/lifecycle seam before any Black Arcana familiar adapter.

These do not reopen the exact current **7-spell + 11-ritual identity inventory**.

## Provenance / clean-room

Alshanex's Familiars is All Rights Reserved. Phase 2BD used the exact binary only for read-only factual interoperability/catalog evidence: cryptographic identity, archive/resource paths, structured ritual type/result IDs, class/member signatures, filtered spell-ID literals and a narrow count/branch check of the registry static initializer. No spell implementation body, source code, assets, models, sounds or upstream prose are copied/adapted into Black Arcana.

## Sources

- physical modlist: current Black Arcana `modlist.txt`, SHA-1 `7aaece7acbfb07ba4d0c66029042f36c50d046f0`
- exact 4.0.3 file: `https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/8675568`
- 4.0 migration release: `https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/7920260`
- publisher Wiki: `https://wiki.pixeldreamstudios.net/mods/alshanex-familiars`
- Phase 2BD isolated exact-artifact audit: GitHub Actions run `34649305941`, job `103427464735`, text-only evidence artifact `10283338450`

## Divergência de documentação pública e superfícies de datapack (2026-10-28)

A documentação atual do fornecedor foi comparada **sem promoção de versão** com o inventário do JAR 4.0.3: [diferenças de receitas `*_shard` versus ovos e lista de spells](PUBLISHER-WIKI-VERSION-DRIFT-20261028.md) e [tags/rituais, roster de familiares, station rerolls e gates de perks](PUBLISHER-WIKI-DATAPACK-FAMILIARS-20261028.md). Esses documentos são condicionais; **7/7 spells + 11/11 rituais** do artefato seguem contados, porém custos, targeting, output efetivo, hooks e QA física continuam não verificados. Não confundir Wiki sem pin com prova binária da versão instalada.

## ABI e esquema do JAR 4.0.3 (29/10/2026)

A [auditoria read-only de ABI e esquemas](EXACT-4.0.3-RITUAL-SCHEMA-SPELL-ABI-20261029.md) confirma no JAR exato (`SHA-1 e5051c2385a426d05bf203ba8081a23d891f6686`) os métodos declarados das **sete classes de spells** e a estrutura dos **onze rituais**, todos com **quatro entradas** explícitas. `druid_shard`, `magic_power_tier_3` e `magic_resist_tier_3` possuem **um** `consume=false` cada; nenhum outro ritual possui esse valor. Os resultados dos 11 JSONs continuam sendo os IDs próprios do catálogo 4.0.3, não ovos da wiki sem pin. As 18 fichas individuais incorporam os fatos exatos.

Evidência: [GitHub Actions run 40933045252](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40933045252) — job `123656242857` SUCCESS, artifact textual `12922838095` (7 assinaturas de classe e 11 schemas). Quantidade semântica `7+11=18` **inalterada**; os métodos declarados não certificam hooks mutadores e nenhum teste físico do modpack foi executado.

## Constantes de Megido — JAR exato 4.0.3 (29/10/2026)

O [relatório de dois getters](EXACT-4.0.3-MEGIDO-RANGE-RADIUS-LITERALS-20261029.md) demonstrou que `MegidoSpell.getRange()` retorna literalmente **15.0F** e `getRadius()` retorna **10.0F** no JAR instalado hash-matched (run `40935905518`). Esses valores são contratos locais dos métodos, **não** range/AOE de gameplay certificado, e não promovem hook mutador nem QA física. [Ficha individual](spells/megido.md). Inventário semântico segue 18.

## Callsites exatos de Megido no JAR 4.0.3 (29/10/2026)

O [relatório de consumidores na própria classe](EXACT-4.0.3-MEGIDO-GETTER-CALLSITES-20261029.md) confirmou, no mesmo JAR de SHA-1 físico, que `MegidoSpell.onCast` chama **`getRange()` e `getRadius()` uma vez cada**, e `getUniqueInfo` também chama cada um uma vez (dois callsites por getter na classe). Valores previamente provados: `15.0F` e `10.0F`; fluxo/geometry após cada chamada não comprovado. Run `40938851308`, artifact `12925712688`. Zero novos hooks, zero promoção de perks, QA física pendente, total de identidades 18 inalterado.

## Megido — primeiro uso e chamadas de fórmula no JAR (29/10/2026)

A [auditoria limitada de `onCast`](EXACT-4.0.3-MEGIDO-ONCAST-FIRST-USE-20261029.md) confirma uma invocação direta de `getDamage(int, LivingEntity)` e de `getMaxConnections(int, LivingEntity)`, além das chamadas já catalogadas de `getRange` e `getRadius`. `getRadius` sofre conversão numérica imediatamente após a chamada; o consumidor de `getRange` continua indeterminado neste nível de inspeção. Run `40941276448` sucesso, sete testes sintéticos, artifact `12927531288`. **Não** certifica dano final, range/AOE efetivo ou perks. Total de 18 identidades inalterado.

## Megido — retorno máximo de conexões e dependência de dano (29/10/2026)

A [auditoria de parâmetros numéricos no JAR exato](EXACT-4.0.3-MEGIDO-DAMAGE-CONNECTIONS-20261029.md) demonstrou `getMaxConnections(int, LivingEntity) = 2147483647` (`Integer.MAX_VALUE`), **valor retornado**, não saltos efetivos. `getDamage` chama `getSpellPower` sem aritmética local, mas **delegação/igualdade formal não certificada**. O [run 40949235333](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40949235333) concluiu com sucesso (11 testes sintéticos). Perks de chain/damage e QA física continuam bloqueados; inventário de 18 ações semânticas intacto.

## Megido: targeting e cross-provider entity calls (29/10/2026)

A [auditoria hash-matched de `onCast`](EXACT-4.0.3-MEGIDO-ONCAST-TARGET-ENTITY-ABI-20261029.md) verificou referências a `TargetEntityCastData.getTarget` (Iron's), `MegidoEntity` (Alshanex), `BallLightning` (Iron's), uma chamada `setDamage(float)` em cada classe e **duas** chamadas `Level.addFreshEntity`. São callsites, **não dois spawns garantidos**. CI [40952180943](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40952180943) SUCCESS, 8 testes. Sem hook mutador, sem QA física, 18 identidades mantidas.

## Megido — auditoria cross-provider de entidades físicas (29/10/2026)

O [relatório de `MegidoEntity` e `BallLightning`](EXACT-4.0.3-MEGIDO-DUAL-ENTITY-LIFECYCLE-20261029.md) validou **ambos os JARs por SHA-1 exato** (Alshanex 4.0.3 + Iron's 3.16.3), verificando callsites de `getClosestEntity`, `Stream.filter`, `doHurt`, `canHitVictim`, `handleHitDetection`, `onHitEntity`, `applyDamage` e `discard`. A auditoria de ABI teve **6 testes sintéticos PASS** ([run 40973406416](https://github.com/Gustavaopere/Black-Arcana/actions/runs/40973406416)), mas **não** comprova target count, hits ou spawns efetivos. `COMPLETE_PERK_READY=0`, hooks não certificados e QA física pendente; o inventário permanece 18.
