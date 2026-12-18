# Publisher Artifact Universe Closure — Dreamless Spells 1.1.9

CATALOG_PUBLISHER_ARTIFACT_SCOPE_ONLY
version=1.1.9
artifact=dreamless_spells-1.1.9.jar
artifact_sha1=d51960bfb8af1aafa5d716ef9a48c3135f36b956
artifact_sha256=0BBA022B47C2A2C1FDA896FB3C68E34F23364EF987970E0A29C87EB3B8162F47
artifact_size_bytes=443506
installed_artifact_identity=CONSISTENT_1_1_9
physical_qa=NOT_TESTED
mutating_hook=NOT_VERIFIED

## Escopo

Este arquivo fecha o **escopo estático do catálogo do artefato publisher** do Dreamless
Spells 1.1.9. Não certifica: paridade de fonte, identidade do artefato instalado além de
`1.1.9`, hook mutador, runtime, QA física, config efetiva, aquisição survival de `Empty
Rune` nem o override runtime de Counterspell.

Dreamless é um addon de Iron's Spells `stikbug` (fonte oficial
`stikbug/Neoforge-Dreamless-Spells-N-Spellbooks`), orientado a equipamento, Curios e
ferramentas anti-mago. A sua **superfície mágica relevante** é exatamente: uma escola
própria **Empty**, três spells Empty, uma spell Ice e um mixin sobre o `Counterspell` do
Iron's. O resto do JAR (armaduras, curios, armas, blocos, worldgen, mob, receitas) é
superfície de suporte não mágica, excluída do denominador de objetos do catálogo e
documentada abaixo com evidência.

## Universo canônico (5 objetos mágicos independentes)

| # | Objeto | ID runtime / classe | Escola | Recorte estático certificado |
|---|---|---|---|---|
| 1 | Drained | `dreamless_spells:drained` / `spells/empty/DrainedSpell` | Empty | [empty/drained.md](empty/drained.md) ✅ |
| 2 | Dullard | `dreamless_spells:dullard` / `spells/empty/DullardSpell` | Empty | [empty/dullard.md](empty/dullard.md) ✅ |
| 3 | Mute / Doorway Effect | `dreamless_spells:doorway_effect` / `spells/empty/MuteSpell` | Empty | [empty/mute-doorway-effect.md](empty/mute-doorway-effect.md) ✅ |
| 4 | Jadeskin | `dreamless_spells:jadeskin` / `spells/ice/JadeskinSpell` | Ice | [ice/jadeskin.md](ice/jadeskin.md) ✅ |
| 5 | Counterspell Empty School (overlay) | `mixin/CounterspellSpellMixin` → `DSSSpells$Schools.EMPTY` | Empty | [overlays/counterspell-empty-school.md](overlays/counterspell-empty-school.md) ✅ (FAIL-CLOSED / QA-blocked) |

Prova exata de registro: `SpellRegistries` (bytecode) registra exatamente quatro
`AbstractSpell` — `JadeskinSpell`, `DrainedSpell`, `DullardSpell`, `MuteSpell` — cada
uma uma vez, sob `DeferredRegister.create(SpellRegistry.SPELL_REGISTRY_KEY,
"dreamless_spells")`. Não há quinta spell. O mixin é único em
`dreamless.mixins.json` (`CounterspellSpellMixin`).

## Fechamento semântico fundado (recursos / registries / evidência)

Inventário fechado do artefato 1.1.9: **616 membros** (não-diretório), **140 classes**,
**443506 bytes**, SHA-256 `0BBA022B…` (equivale ao SHA-1 físico `d51960bf…`). Todo membro
tem SHA-256 próprio e as categorias de exclusão levam rollup SHA-256 em
[PUBLISHER-1.1.9-CATALOG-MANIFEST.json](PUBLISHER-1.1.9-CATALOG-MANIFEST.json).

- **Registro de spells:** 4 (Drained, Dullard, Mute, Jadeskin) — `SpellRegistries`,
  bytecode, +0 identidades além das 4 já catalogadas.
- **Overlay mixin:** 1 (`CounterspellSpellMixin`) — único em `dreamless.mixins.json`.
- **Escola Empty:** `DSSSchoolRegistry.EMPTY` → `dreamless_spells:empty`
  (`SchoolType`), com `empty_spell_power` e `empty_spell_resist`
  (`DSSAttributeRegistry`) — registries de suporte dos 5 objetos; não são abilities
  lançáveis independentes.
- **Efeitos (`DSSEffects`):** `Drained`, `Dullard`, `Jadeskin`, `Mute` (`MuteEfftect`),
  `Emptied`. `Emptied` é o **gate de armadura** (set completo Empty Priest/Brawler/Hunter
  aplica por 200 ticks, amplifier 3) que habilita as 3 spells Empty; é consumido pelos
  objetos 1–3 e documentado em [empty/PROGRESSION.md](empty/PROGRESSION.md). Não é
  ability lançável e não entra no denominador.
- **Superfície de suporte excluída (evidência de registro/recursos):** armaduras
  (`DSSArmorItem`, `DSSArmorMaterials`; 6 sets: EmptyPriest/EmptyBrawler/EmptyHunter/
  MiningT1/Solar/Vortex + modelos `entity/armor`); ~50 Curios
  (`item/curios/*Curio`); armas (`EmptyBroadsword`, `MailboxHammer`, `EmptyCrossbow`);
  blocos (`DSSBlocks`: `tungsten_ore`, `jade_ore`, `tungsten_block`); worldgen
  (`worldgen/*`: 6 recursos de minério); mob `WulfrumDroneEntity` + summon
  (`DSSEntityRegistry`); damage type `empty_magic` (`DSSDamageTypes`); upgrade orb
  `empty_spell_power` (`DSSUpgradeOrbTypeRegistry` + `data/.../irons_spellbooks/
  upgrade_orb_type/empty_spell_power.json`); 91 receitas, 90 advancements, 3 loot tables,
  24 tag-modifiers. Nenhum destes registra uma spell/ability mágica independente; são
  itens/blocos/mob/suporte de progressão.

## Inclusões / exclusões

- **Incluídas:** os 5 objetos mágicos canônicos acima, fechados contra o artefato
  publisher SHA-exato 1.1.9.
- **Excluídas do fechamento:** o resto do universo do JAR (equipamento, curios, armas,
  blocos, worldgen, mob, receitas, loot, advancements, damage type, upgrade orb,
  atributos/escola de suporte) — não são objetos mágicos independentes com contrato
  estático observável; documentados por categoria e rollup SHA-256 no manifesto.
- **Excluídas por gap:** aquisição survival de `Empty Rune` (NÃO VERIFICADO /
  BLOQUEADOR de progressão), override runtime de Counterspell e QA física.
- Sem mutação, sem hook de runtime, sem implementação de gameplay.

## Limites

- `physical_qa=NOT_TESTED`
- `mutating_hook=NOT_VERIFIED`
- `installed_artifact_identity=CONSISTENT_1_1_9` (JAR local `1.1.9`, SHA-1 `d51960bf…`,
  consistente com o publisher; não é prova criptográfica de paridade de commit)
- Objeto 5 (Counterspell) permanece **FAIL-CLOSED / QA-blocked**: o override referencia
  `DSSSpells$Schools.EMPTY` (segundo `DeferredRegister` não registrado pelo entrypoint);
  está catalogado como contrato estático, **não** homologado como ponto mutador seguro.
- Paridade de runtime/parity de jogo em modpack não é afirmada.

## Divergências conhecidas preservadas (histórico)

As 9 divergências de 1.1.9 listadas em [TECHNICAL-AUDIT.md](TECHNICAL-AUDIT.md)
(capa de `MAX_TARGETS=5` de Drained, raio visual 3 vs. assentamento 2, fórmula de Dullard,
gate de Mute apenas `ServerPlayer`, segundo `DeferredRegister` do Counterspell,
persistence pós-desequipar de `Emptied`, aquisição de `Empty Rune`) permanecem como
histórico estático e não reabrem as 5 fichas já certificadas.
