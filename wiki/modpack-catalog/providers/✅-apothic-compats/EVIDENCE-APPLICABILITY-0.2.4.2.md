# Evidência de aplicabilidade — Apothic Compats 0.2.4.2

Estado: PARTIÇÃO DOCUMENTAL PROVISÓRIA; universo integral não certificado. Não alterar provider/ledger de certificação até provar integralmente o recorte aplicável.

- Fonte addon ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; artefato declarado CF 8483936, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75.
- Modlist declarada [revisão fixa](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md), blob 5886f09c5e89dc556f402de26edd017e20c705be. Foram examinadas as 567 linhas numeradas da tabela vigente (001–587 com lacunas) e as inclusões sem ordinal declaradas; o preâmbulo ainda menciona 571 linhas, portanto não confundir contagem textual antiga com a tabela observada. Não é dump de mods carregados nem prova de ausência em JAR-in-JAR.
- Ausentes da composição documental por título/nome de JAR: ae2, aether, allthemodium, ancientreforging, deep_aether, eternal_starlight, friendsandfoes, mekanismtools, the_bumblezone, twilightforest, undergarden. A menção de Applied Energistics 2 nas categorias de Sophisticated JEI Index não é instalação do AE2. Born in Chaos (#084), Alex's Caves Continued (#019), Alex's Mobs Continued (#021), Mowzie's Mobs (#411), Malum (#389), Cataclysm (#368), Deeper and Darker (#215), Ars Nouveau (#047), Curios (#211) e Create são mantidos no recorte potencialmente aplicável. Não equiparar versões de ports a código original.
- Método: conferir o diff completo de cada uma das 583 fichas não certificadas no PR #1366 (HEAD 82920bc701e5fde67541d7a851ecaecd7779f75b), contagem de linhas de hunk integral, condições positivas mod_loaded, uma condição por JSON de fonte pinada; no caso das regras dimensionais, usar matriz de data maps; override Twilight usa comparação dos 46 pares e gate comum. Só classificar como candidato excluído se **todas** as variantes da ficha tiverem ao menos um gate positivo ausente. Não excluir regular por ausência apenas de Ancient. Sem hipótese sobre configs, integração física ou compatibilidade.
- Contabilidade: 803 fichas preservadas; 220 certificadas estáticas; 493 candidatas a OPTIONAL_DEPENDENCY_ABSENT, sem certificação; 90 não certificadas conservadoramente retidas. 310 fichas no recorte potencial (220 + 90), 71,0% desse recorte provisório. A barra oficial permanece 220/803 (27,4%); não promover recorte a denominador definitivo antes do fechamento integral de recursos/classes/gates e validação de CI. Nenhum hook mutador/QA físico, NO_MUTATION.

## Candidatas condicionadas

As razões são restritas à composição declarada e não afirmam indisponibilidade absoluta em execução. A coluna de estado é candidata ao esquema final, não entrada publicada no ledger de provider.

| Ficha | Estado candidato | Razão |
|---|---|---|
| `affix-armor-mob-effect-inebriation.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-attribute-agile.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-attribute-elven.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-attribute-streamlined.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-attribute-windswept.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-enchantment-prosperous.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-mob-effect-acidic.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-mob-effect-blighted.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-mob-effect-deathbound.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-mob-effect-ensnaring.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-mob-effect-fleeting.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-mob-effect-grievous.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-mob-effect-ivy-laced.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-dart-shooter-mob-effect-shulkers.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `affix-melee-mob-effect-anti-virulence.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `affix-melee-mob-effect-beenergized.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, the_bumblezone. |
| `affix-melee-mob-effect-brittle.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `affix-melee-mob-effect-crystallized.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, eternal_starlight. |
| `affix-melee-mob-effect-featherweight.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `affix-melee-mob-effect-frosted.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, twilightforest. |
| `affix-melee-mob-effect-hidden.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, the_bumblezone. |
| `affix-melee-mob-effect-hive-protected.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, the_bumblezone. |
| `affix-melee-mob-effect-paralyzed.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, the_bumblezone. |
| `affix-melee-mob-effect-virulence.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `affix-ranged-mob-effect-gooey.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `affix-ranged-mob-effect-virulence.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `gear-set-ascent-ae2-certus.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `gear-set-ascent-ae2-fluix.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `gear-set-ascent-aether-zanite.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-ascent-eternal-starlight-aethersent.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-ascent-eternal-starlight-malarite.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-ascent-mekanism-bronze.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `gear-set-ascent-mekanism-osmium.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `gear-set-ascent-ranged-eternal-starlight-aethersent.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-ascent-undergarden-froststeel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `gear-set-frontier-ae2-quartz.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `gear-set-frontier-aether-holystone.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-frontier-aether-skyroot.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-frontier-eternal-starlight-amaramber.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-frontier-mekanism-lapis.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `gear-set-frontier-ranged-aether-skyroot.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-frontier-the-bumblezone-bee.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `gear-set-frontier-undergarden-ancient.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `gear-set-frontier-undergarden-cloggrum.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `gear-set-pinnacle-aether-boss-crate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-pinnacle-aether-neptune.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-pinnacle-aether-obsidian.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-pinnacle-aether-phoenix.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-pinnacle-aether-valkyrie.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-pinnacle-allthemodium-allthemodium.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `gear-set-pinnacle-allthemodium-unobtainium.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `gear-set-pinnacle-allthemodium-vibranium.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `gear-set-pinnacle-deep-aether-stormforged.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `gear-set-pinnacle-deep-aether-stratus.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `gear-set-pinnacle-eternal-starlight-flowglaze.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-pinnacle-eternal-starlight-starfire.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-pinnacle-eternal-starlight-starlit-diamond.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-pinnacle-mekanism-refined-glowstone.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `gear-set-pinnacle-mekanism-refined-obsidian.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `gear-set-pinnacle-ranged-aether-phoenix.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-pinnacle-ranged-deep-aether-stormforged.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `gear-set-pinnacle-ranged-eternal-starlight-flowglaze.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-pinnacle-ranged-eternal-starlight-starfire.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-summit-aether-gravitite.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `gear-set-summit-deep-aether-skyjade.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `gear-set-summit-eternal-starlight-deepsilver.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-summit-eternal-starlight-glacite.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-summit-eternal-starlight-petal.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-summit-eternal-starlight-thermal.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-summit-mekanism-steel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `gear-set-summit-ranged-eternal-starlight-petal.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `gear-set-summit-undergarden-forgotten.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `gear-set-summit-undergarden-utherium.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `invader-aether-aerwhale.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `invader-aether-cockatrice.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `invader-aether-fire-minion.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `invader-aether-sentry.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `invader-aether-valkyrie.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `invader-aether-zephyr.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether, ancientreforging. |
| `invader-alexscaves-forsaken.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging. |
| `invader-alexscaves-tremorzilla.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging. |
| `invader-allthemodium-blaze.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-enderman.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-evoker.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-husk.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-phantom.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-piglin-brute.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-piglin.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-skeleton.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-vindicator.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-witch.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-wither-skeleton.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-zoglin.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-zombie.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-allthemodium-zombified-piglin.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium, ancientreforging. |
| `invader-born-in-chaos-v1-krampus.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging. |
| `invader-eternal-starlight-astral-golem.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, eternal_starlight. |
| `invader-eternal-starlight-boarwarf.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `invader-eternal-starlight-creteor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, eternal_starlight. |
| `invader-eternal-starlight-freeze.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `invader-eternal-starlight-lonestar-skeleton.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, eternal_starlight. |
| `invader-eternal-starlight-nightfall-spider.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `invader-eternal-starlight-tangled.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, eternal_starlight. |
| `invader-eternal-starlight-thirst-walker.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, eternal_starlight. |
| `invader-friendsandfoes-iceologer.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, friendsandfoes. |
| `invader-friendsandfoes-illusioner.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, friendsandfoes. |
| `invader-friendsandfoes-wildfire.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, friendsandfoes. |
| `invader-spawn-rule-aether.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `invader-spawn-rule-allthemodium.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `invader-spawn-rule-eternal-starlight.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `invader-spawn-rule-the-bumblezone.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `invader-spawn-rule-undergarden.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `invader-the-bumblezone-bee.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `invader-the-bumblezone-beehemoth.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, the_bumblezone. |
| `invader-twilightforest-carminite-golem.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, twilightforest. |
| `invader-twilightforest-goblin-knight.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, twilightforest. |
| `invader-twilightforest-helmet-crab.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, twilightforest. |
| `invader-twilightforest-skeleton-druid.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, twilightforest. |
| `invader-undergarden-brute.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `invader-undergarden-dweller.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `invader-undergarden-forgotten-guardian.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `invader-undergarden-forgotten.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `invader-undergarden-nargoyle.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `invader-undergarden-rotbeast.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `invader-undergarden-rotwalker.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ancientreforging, undergarden. |
| `invader-undergarden-sploogie.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `invader-undergarden-stoneborn.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-ae2-certus-quartz-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-certus-quartz-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-certus-quartz-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-certus-quartz-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-fluix-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-fluix-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-fluix-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-fluix-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-nether-quartz-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-nether-quartz-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-nether-quartz-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-ae2-nether-quartz-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `loot-entry-apothic-compats-aether-candy-cane-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-enchanted-dart-shooter.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-flaming-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-golden-dart-shooter.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-gravitite-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-gravitite-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-gravitite-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-gravitite-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-gravitite-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-gravitite-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-gravitite-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-gravitite-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-holy-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-holystone-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-holystone-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-holystone-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-holystone-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-lightning-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-neptune-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-neptune-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-neptune-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-neptune-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-obsidian-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-obsidian-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-obsidian-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-obsidian-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-phoenix-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-phoenix-bow.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-phoenix-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-phoenix-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-phoenix-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-poison-dart-shooter.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-sentry-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-skyroot-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-skyroot-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-skyroot-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-skyroot-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-valkyrie-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-valkyrie-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-valkyrie-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-valkyrie-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-valkyrie-hoe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-valkyrie-lance.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-valkyrie-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-valkyrie-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-valkyrie-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-vampire-blade.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-zanite-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-zanite-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-zanite-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-zanite-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-zanite-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-zanite-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-zanite-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-aether-zanite-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-hoe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-mace.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-allthemodium-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-hoe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-mace.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-unobtainium-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-hoe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-mace.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-allthemodium-vibranium-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `loot-entry-apothic-compats-deep-aether-skyjade-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-skyjade-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-skyjade-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-skyjade-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-skyjade-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-skyjade-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-skyjade-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-storm-bow.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-storm-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stormforged-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stormforged-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stormforged-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stormforged-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stratus-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stratus-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stratus-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stratus-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stratus-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stratus-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stratus-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-deep-aether-stratus-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `loot-entry-apothic-compats-eternal-starlight-aethersent-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-aethersent-bottoms.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-aethersent-cape.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-aethersent-hood.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-air-sac-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-air-sac-mask.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-alchemist-mask.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-alchemist-robe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-amaramber-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-amaramber-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-amaramber-mask.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-amaramber-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-amaramber-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-amaramber-sickle.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-amaramber-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-candlash.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-crescent-spear.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-crystal-crossbow.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-deepsilver-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-deepsilver-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-deepsilver-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-deepsilver-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-deepsilver-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-deepsilver-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-deepsilver-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-deepsilver-sickle.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-deepsilver-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-flowglaze-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-flowglaze-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-flowglaze-scythe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-flowglaze-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-flowglaze-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-scythe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-shield.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-glacite-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-gravity-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-malarite-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-malarite-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-malarite-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-malarite-sickle.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-malarite-spear.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-malarite-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-mechanical-crossbow.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-moonring-bow.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-moonring-greatsword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-petal-scythe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-rage-of-stars.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-shattered-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starfall-longbow.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starfire-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starfire-hammer.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starfire-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starfire-scythe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starfire-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starfire-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starlit-diamond-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starlit-diamond-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starlit-diamond-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-starlit-diamond-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-hammer.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-scythe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-eternal-starlight-thermal-springstone-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `loot-entry-apothic-compats-mekanismtools-bronze-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-bronze-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-bronze-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-bronze-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-bronze-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-bronze-paxel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-bronze-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-bronze-shield.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-bronze-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-bronze-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-paxel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-shield.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-lapis-lazuli-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-hoe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-paxel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-shield.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-osmium-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-paxel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-shield.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-glowstone-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-hoe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-paxel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-shield.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-refined-obsidian-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-paxel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-shield.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-mekanismtools-steel-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-1.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-2.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-trans-1.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-bumble-bee-chestplate-trans-2.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-carpenter-bee-boots-1.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-carpenter-bee-boots-2.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-honey-bee-leggings-1.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-honey-bee-leggings-2.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-honey-crystal-shield.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-stinger-spear.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-stingless-bee-helmet-1.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-the-bumblezone-stingless-bee-helmet-2.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: the_bumblezone. |
| `loot-entry-apothic-compats-undergarden-ancient-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-ancient-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-ancient-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-cloggrum-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-cloggrum-battleaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-cloggrum-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-cloggrum-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-cloggrum-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-cloggrum-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-cloggrum-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-cloggrum-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-cloggrum-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-forgotten-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-forgotten-battleaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-forgotten-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-forgotten-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-forgotten-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-froststeel-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-froststeel-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-froststeel-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-froststeel-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-froststeel-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-froststeel-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-froststeel-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-froststeel-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-utherium-axe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-utherium-boots.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-utherium-chestplate.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-utherium-helmet.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-utherium-hoe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-utherium-leggings.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-utherium-pickaxe.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-utherium-shovel.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-apothic-compats-undergarden-utherium-sword.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `loot-entry-twilight-dimension-override.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-ae2-certus-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `salvaging-ae2-fluix-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `salvaging-ae2-quartz-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: ae2. |
| `salvaging-aether-gravitite-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `salvaging-aether-gravitite-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `salvaging-aether-holystone-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `salvaging-aether-skyroot-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `salvaging-aether-zanite-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `salvaging-aether-zanite-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: aether. |
| `salvaging-allthemodium-allthemodium-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `salvaging-allthemodium-allthemodium-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `salvaging-allthemodium-unobtainium-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `salvaging-allthemodium-unobtainium-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `salvaging-allthemodium-vibranium-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `salvaging-allthemodium-vibranium-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: allthemodium. |
| `salvaging-deep-aether-skyjade-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `salvaging-deep-aether-skyjade-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `salvaging-deep-aether-stratus-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `salvaging-deep-aether-stratus-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: deep_aether. |
| `salvaging-eternal-starlight-aethersent-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-aethersent-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-amaramber-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-amaramber-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-deepsilver-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-deepsilver-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-flowglaze-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-glacite-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-glacite-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-malarite-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-starfire-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-starlit-diamond-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-starlit-diamond-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-thermal-springstone-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-eternal-starlight-thermal-springstone-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: eternal_starlight. |
| `salvaging-mekanismtools-bronze-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-bronze-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-lapis-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-lapis-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-osmium-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-osmium-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-refined-glowstone-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-refined-glowstone-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-refined-obsidian-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-refined-obsidian-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-steel-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-mekanismtools-steel-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: mekanismtools. |
| `salvaging-twilightforest-alpha-yeti-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-twilightforest-arctic-fur-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-twilightforest-fiery-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-twilightforest-fiery-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-twilightforest-ironwood-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-twilightforest-ironwood-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-twilightforest-knightmetal-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-twilightforest-knightmetal-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-twilightforest-steeleaf-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-twilightforest-steeleaf-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: twilightforest. |
| `salvaging-undergarden-cloggrum-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `salvaging-undergarden-cloggrum-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `salvaging-undergarden-forgotten-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `salvaging-undergarden-froststeel-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `salvaging-undergarden-froststeel-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `salvaging-undergarden-utherium-armor.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |
| `salvaging-undergarden-utherium-tools.md` | OPTIONAL_DEPENDENCY_ABSENT | Cada recurso exige ao menos um mod opcional não listado na composição declarada: undergarden. |

## Fichas não certificadas retidas no recorte potencial

- [affix-armor-attribute-abjured.md](affix-armor-attribute-abjured.md)
- [affix-armor-attribute-adept.md](affix-armor-attribute-adept.md)
- [affix-armor-attribute-malevolent.md](affix-armor-attribute-malevolent.md)
- [affix-armor-attribute-scythe-proficiency.md](affix-armor-attribute-scythe-proficiency.md)
- [affix-armor-attribute-ward-capacity.md](affix-armor-attribute-ward-capacity.md)
- [affix-armor-attribute-ward-integrity.md](affix-armor-attribute-ward-integrity.md)
- [affix-curios-attribute-abjured.md](affix-curios-attribute-abjured.md)
- [affix-curios-attribute-adept.md](affix-curios-attribute-adept.md)
- [affix-curios-attribute-mystic.md](affix-curios-attribute-mystic.md)
- [affix-curios-attribute-scythe-proficiency.md](affix-curios-attribute-scythe-proficiency.md)
- [affix-curios-attribute-vandalous.md](affix-curios-attribute-vandalous.md)
- [affix-potato-cannon-enchantment-reclaimed.md](affix-potato-cannon-enchantment-reclaimed.md)
- [affix-scythe-attribute-vandalous.md](affix-scythe-attribute-vandalous.md)
- [affix-staff-melee-attribute-magekilling.md](affix-staff-melee-attribute-magekilling.md)
- [affix-staff-melee-attribute-mystic.md](affix-staff-melee-attribute-mystic.md)
- [affix-staff-melee-attribute-vandalous.md](affix-staff-melee-attribute-vandalous.md)
- [affix-staff-melee-attribute-wizarding.md](affix-staff-melee-attribute-wizarding.md)
- [candle-holder-arcana.md](candle-holder-arcana.md)
- [double-skull-quanta.md](double-skull-quanta.md)
- [extra-gem-apotheosis-core-ballast.md](extra-gem-apotheosis-core-ballast.md)
- [extra-gem-apotheosis-core-lightning.md](extra-gem-apotheosis-core-lightning.md)
- [extra-gem-apotheosis-core-lunar.md](extra-gem-apotheosis-core-lunar.md)
- [extra-gem-apotheosis-core-splendor.md](extra-gem-apotheosis-core-splendor.md)
- [extra-gem-apotheosis-overworld-earth.md](extra-gem-apotheosis-overworld-earth.md)
- [extra-gem-apotheosis-overworld-royalty.md](extra-gem-apotheosis-overworld-royalty.md)
- [extra-gem-apotheosis-the-end-mageslayer.md](extra-gem-apotheosis-the-end-mageslayer.md)
- [extra-gem-apotheosis-the-nether-inferno.md](extra-gem-apotheosis-the-nether-inferno.md)
- [extra-gem-apotheosis-the-nether-molten-breach.md](extra-gem-apotheosis-the-nether-molten-breach.md)
- [gem-malum-etheric.md](gem-malum-etheric.md)
- [gem-malum-soul-stained.md](gem-malum-soul-stained.md)
- [gem-malum-thief.md](gem-malum-thief.md)
- [invader-alexscaves-brainiac.md](invader-alexscaves-brainiac.md)
- [invader-alexscaves-caniac.md](invader-alexscaves-caniac.md)
- [invader-alexscaves-corrodent.md](invader-alexscaves-corrodent.md)
- [invader-alexscaves-deep-one-knight.md](invader-alexscaves-deep-one-knight.md)
- [invader-alexscaves-deep-one-mage.md](invader-alexscaves-deep-one-mage.md)
- [invader-alexscaves-deep-one.md](invader-alexscaves-deep-one.md)
- [invader-alexscaves-ferrouslime.md](invader-alexscaves-ferrouslime.md)
- [invader-alexscaves-gammaroach.md](invader-alexscaves-gammaroach.md)
- [invader-alexscaves-gossamer.md](invader-alexscaves-gossamer.md)
- [invader-alexscaves-grottoceratops.md](invader-alexscaves-grottoceratops.md)
- [invader-alexscaves-gummy-bear.md](invader-alexscaves-gummy-bear.md)
- [invader-alexscaves-licowitch.md](invader-alexscaves-licowitch.md)
- [invader-alexscaves-magnetron.md](invader-alexscaves-magnetron.md)
- [invader-alexscaves-teletor.md](invader-alexscaves-teletor.md)
- [invader-alexscaves-tremorsaurus.md](invader-alexscaves-tremorsaurus.md)
- [invader-alexscaves-underzealot.md](invader-alexscaves-underzealot.md)
- [invader-alexscaves-vallumraptor.md](invader-alexscaves-vallumraptor.md)
- [invader-alexscaves-watcher.md](invader-alexscaves-watcher.md)
- [invader-alexsmobs-bunfungus.md](invader-alexsmobs-bunfungus.md)
- [invader-alexsmobs-cosmaw.md](invader-alexsmobs-cosmaw.md)
- [invader-alexsmobs-crimson-mosquito.md](invader-alexsmobs-crimson-mosquito.md)
- [invader-alexsmobs-dropbear.md](invader-alexsmobs-dropbear.md)
- [invader-alexsmobs-enderiophage.md](invader-alexsmobs-enderiophage.md)
- [invader-alexsmobs-froststalker.md](invader-alexsmobs-froststalker.md)
- [invader-alexsmobs-gorilla.md](invader-alexsmobs-gorilla.md)
- [invader-alexsmobs-grizzly-bear.md](invader-alexsmobs-grizzly-bear.md)
- [invader-alexsmobs-guster.md](invader-alexsmobs-guster.md)
- [invader-alexsmobs-murmur.md](invader-alexsmobs-murmur.md)
- [invader-alexsmobs-rocky-roller.md](invader-alexsmobs-rocky-roller.md)
- [invader-alexsmobs-skreecher.md](invader-alexsmobs-skreecher.md)
- [invader-alexsmobs-straddler.md](invader-alexsmobs-straddler.md)
- [invader-alexsmobs-tarantula-hawk.md](invader-alexsmobs-tarantula-hawk.md)
- [invader-alexsmobs-warped-mosco.md](invader-alexsmobs-warped-mosco.md)
- [invader-born-in-chaos-v1-bloody-gladfly.md](invader-born-in-chaos-v1-bloody-gladfly.md)
- [invader-born-in-chaos-v1-bone-imp.md](invader-born-in-chaos-v1-bone-imp.md)
- [invader-born-in-chaos-v1-bonescaller.md](invader-born-in-chaos-v1-bonescaller.md)
- [invader-born-in-chaos-v1-dark-vortex.md](invader-born-in-chaos-v1-dark-vortex.md)
- [invader-born-in-chaos-v1-dire-hound-leader.md](invader-born-in-chaos-v1-dire-hound-leader.md)
- [invader-born-in-chaos-v1-door-knight.md](invader-born-in-chaos-v1-door-knight.md)
- [invader-born-in-chaos-v1-dread-hound.md](invader-born-in-chaos-v1-dread-hound.md)
- [invader-born-in-chaos-v1-fallen-chaos-knight.md](invader-born-in-chaos-v1-fallen-chaos-knight.md)
- [invader-born-in-chaos-v1-krampus-henchman.md](invader-born-in-chaos-v1-krampus-henchman.md)
- [invader-born-in-chaos-v1-lifestealer.md](invader-born-in-chaos-v1-lifestealer.md)
- [invader-born-in-chaos-v1-missionary.md](invader-born-in-chaos-v1-missionary.md)
- [invader-born-in-chaos-v1-mother-spider.md](invader-born-in-chaos-v1-mother-spider.md)
- [invader-born-in-chaos-v1-pumpkin-spirit.md](invader-born-in-chaos-v1-pumpkin-spirit.md)
- [invader-born-in-chaos-v1-sir-pumpkinhead.md](invader-born-in-chaos-v1-sir-pumpkinhead.md)
- [invader-born-in-chaos-v1-skeleton-thrasher.md](invader-born-in-chaos-v1-skeleton-thrasher.md)
- [invader-born-in-chaos-v1-supreme-bonescaller.md](invader-born-in-chaos-v1-supreme-bonescaller.md)
- [invader-born-in-chaos-v1-zombie-bruiser.md](invader-born-in-chaos-v1-zombie-bruiser.md)
- [invader-born-in-chaos-v1-zombie-clown.md](invader-born-in-chaos-v1-zombie-clown.md)
- [invader-born-in-chaos-v1-zombie-lumberjack.md](invader-born-in-chaos-v1-zombie-lumberjack.md)
- [invader-cataclysm-ministrosity.md](invader-cataclysm-ministrosity.md)
- [invader-cataclysm-modern-remnant.md](invader-cataclysm-modern-remnant.md)
- [invader-mowziesmobs-naga.md](invader-mowziesmobs-naga.md)
- [invader-mowziesmobs-umvuthana-crane.md](invader-mowziesmobs-umvuthana-crane.md)
- [invader-mowziesmobs-umvuthana-raptor.md](invader-mowziesmobs-umvuthana-raptor.md)
- [invader-mowziesmobs-umvuthana.md](invader-mowziesmobs-umvuthana.md)
- [skull-candle-stats.md](skull-candle-stats.md)

## Próximos critérios de fechamento

Certificar as cadeias técnicas das fichas retidas; reconciliar classes e inventário total da versão, incluindo efeitos e categorias transversais; manter todas as fichas condicionadas e sua evidência. Só após todos os aplicáveis certificados e prova de partição integral publicar applicable_scope e executar gates existentes, sem alteração de schema/validador. Ausência física e QA permanecem não verificadas.
