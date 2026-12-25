# Ars Elemental 0.7.12.1 — glifos verificados no JAR publicado

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Origem, hashes por classe, reprodução e escopo](ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). Os 40 registros de `ArsNouveauRegistry.registerGlyphs` se dividem em 12 filtros (seis pares), três formas e 25 efeitos incluindo dois propagadores. `FMLLoader.isProduction` @240 termina em dois retornos, depois do último registro. Conferir a coluna de offset para o `getstatic` de cada instância. O `register` vem três bytes depois.

`getDefaultManaCost` e `defaultTier` são lidos da própria classe ou de `AbstractFilter` (0 mana) e `AbstractSpellPart` (ONE) de Ars Nouveau 5.14.0. O custo final depende da montagem, configuração e eventos. Os IDs vêm de `glyph_` + literal, com `_filter` nos filtros. As 39 saídas em `data/ars_elemental/recipe/glyph_*.json` coincidem. Carian Phalanx tem registro sem receita equivalente no artefato.

| ID e ficha | Campo | PC | Mana | Tier | Classe vs 0.7.11.3 |
|---|---|---:|---:|---|---|
| [`glyph_aerial_filter`](glyphs/aerial.md) | `AerialFilter.INSTANCE` | 186 | 0 | ONE | idêntica |
| [`glyph_aquatic_filter`](glyphs/aquatic.md) | `AquaticFilter.INSTANCE` | 162 | 0 | ONE | idêntica |
| [`glyph_arc_projectile`](glyphs/arc-projectile.md) | `MethodArcProjectile.INSTANCE` | 138 | 10 | TWO | idêntica |
| [`glyph_bubble_shield`](glyphs/bubble-shield.md) | `EffectBubbleShield.INSTANCE` | 6 | 400 | TWO | idêntica |
| [`glyph_carian_phalanx`](glyphs/carian-phalanx.md) | `MethodCarianPhalanx.INSTANCE` | 144 | 175 | THREE | revalidada |
| [`glyph_cauterize`](glyphs/cauterize.md) | `EffectCauterize.INSTANCE` | 72 | 80 | THREE | idêntica |
| [`glyph_cavitate`](glyphs/cavitate.md) | `EffectCavitate.INSTANCE` | 108 | 80 | THREE | idêntica |
| [`glyph_charm`](glyphs/charm.md) | `EffectCharm.INSTANCE` | 18 | 30 | TWO | idêntica |
| [`glyph_conflagrate`](glyphs/conflagrate.md) | `EffectConflagrate.INSTANCE` | 66 | 80 | THREE | idêntica |
| [`glyph_conjure_terrain`](glyphs/conjure-terrain.md) | `EffectConjureTerrain.INSTANCE` | 12 | 20 | ONE | idêntica |
| [`glyph_geyser`](glyphs/create-geyser.md) | `EffectGeyser.INSTANCE` | 90 | 40 | TWO | idêntica |
| [`glyph_discharge`](glyphs/discharge.md) | `EffectDischarge.INSTANCE` | 54 | 40 | TWO | idêntica |
| [`glyph_envenom`](glyphs/envenom.md) | `EffectEnvenom.INSTANCE` | 42 | 20 | TWO | idêntica |
| [`glyph_fiery_filter`](glyphs/fiery.md) | `FieryFilter.INSTANCE` | 174 | 0 | ONE | idêntica |
| [`glyph_homing_projectile`](glyphs/homing-projectile.md) | `MethodHomingProjectile.INSTANCE` | 132 | 75 | THREE | revalidada |
| [`glyph_insect_filter`](glyphs/insect.md) | `InsectFilter.INSTANCE` | 198 | 0 | ONE | idêntica |
| [`glyph_life_link`](glyphs/life-link.md) | `EffectLifeLink.INSTANCE` | 30 | 30 | THREE | idêntica |
| [`glyph_mist`](glyphs/mist-cloud.md) | `EffectMist.INSTANCE` | 96 | 40 | TWO | idêntica |
| [`glyph_not_aerial_filter`](glyphs/not-aerial.md) | `AerialFilter.NOT_INSTANCE` | 192 | 0 | ONE | idêntica |
| [`glyph_not_aquatic_filter`](glyphs/not-aquatic.md) | `AquaticFilter.NOT_INSTANCE` | 168 | 0 | ONE | idêntica |
| [`glyph_not_fiery_filter`](glyphs/not-fiery.md) | `FieryFilter.NOT_INSTANCE` | 180 | 0 | ONE | idêntica |
| [`glyph_not_insect_filter`](glyphs/not-insect.md) | `InsectFilter.NOT_INSTANCE` | 204 | 0 | ONE | idêntica |
| [`glyph_not_summon_filter`](glyphs/not-summon.md) | `SummonFilter.NOT_INSTANCE` | 228 | 0 | ONE | idêntica |
| [`glyph_not_undead_filter`](glyphs/not-undead.md) | `UndeadFilter.NOT_INSTANCE` | 216 | 0 | ONE | idêntica |
| [`glyph_nullify_defense`](glyphs/nullify-defense.md) | `EffectNullify.INSTANCE` | 234 | 1000 | THREE | idêntica |
| [`glyph_oxidize`](glyphs/oxidize.md) | `EffectOxidize.INSTANCE` | 114 | 80 | THREE | idêntica |
| [`glyph_phantom_grasp`](glyphs/phantom-grasp.md) | `EffectPhantom.INSTANCE` | 24 | 50 | TWO | idêntica |
| [`glyph_poison_spores`](glyphs/poison-spores.md) | `EffectSpores.INSTANCE` | 36 | 30 | TWO | idêntica |
| [`glyph_propagator_arc`](glyphs/propagate-arc.md) | `PropagatorArc.INSTANCE` | 156 | 150 | TWO | idêntica |
| [`glyph_propagator_homing`](glyphs/propagate-homing.md) | `PropagatorHoming.INSTANCE` | 150 | 400 | THREE | revalidada |
| [`glyph_rage`](glyphs/rage.md) | `EffectRage.INSTANCE` | 78 | 100 | THREE | idêntica |
| [`glyph_slip_feet`](glyphs/sliding.md) | `EffectSlipper.INSTANCE` | 102 | 20 | TWO | idêntica |
| [`glyph_spark`](glyphs/spark.md) | `EffectSpark.INSTANCE` | 60 | 15 | ONE | idêntica |
| [`glyph_spike`](glyphs/spike.md) | `EffectSpike.INSTANCE` | 48 | 30 | TWO | idêntica |
| [`glyph_summon_bee`](glyphs/summon-bee.md) | `EffectSummonBee.INSTANCE` | 120 | 100 | TWO | idêntica |
| [`glyph_summon_slime`](glyphs/summon-slime.md) | `EffectSummonSlime.INSTANCE` | 126 | 100 | TWO | idêntica |
| [`glyph_summon_filter`](glyphs/summon.md) | `SummonFilter.INSTANCE` | 222 | 0 | ONE | idêntica |
| [`glyph_undead_filter`](glyphs/undead.md) | `UndeadFilter.INSTANCE` | 210 | 0 | ONE | idêntica |
| [`glyph_water_jet`](glyphs/water-jet.md) | `EffectWaterJet.INSTANCE` | 84 | 80 | THREE | idêntica |
| [`glyph_watery_grave`](glyphs/watery-grave.md) | `EffectWaterGrave.INSTANCE` | 0 | 25 | TWO | idêntica |

Os arquivos `MethodHomingProjectile`, `PropagatorHoming` e `MethodCarianPhalanx` mudaram. As três fichas registram os predicados específicos e os offsets atuais. A revisão mantém os outros 37 contratos por igualdade binária da classe do glifo e separa o histórico anterior dos dados vigentes.
