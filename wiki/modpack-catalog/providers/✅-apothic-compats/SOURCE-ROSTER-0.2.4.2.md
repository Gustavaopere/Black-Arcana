# Inventário de recursos — fonte 0.2.4.2

Árvore recursiva não truncada em 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; 1107 arquivos data. 282 affixes (141 regulares e 141 ancient), 4 gems, 204 invaders, 397 entradas affix loot em dois namespaces, 53 gear sets, 37 extra gem bonuses. Contagem de recursos, NÃO universo semântico. Variantes ancient e condições deverão ser verificadas; distinguir objetos e componentes. Reprodução: git ls-tree -r 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4 -- src/generated/resources/data src/main/resources/data; API https://api.github.com/repos/ianm1647/apothic-compats/git/trees/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4?recursive=1.

| Família | Arquivos |
|---|---:|
| ancientreforging/rarity_override | 14 |
| apotheosis/affix_loot_entries | 46 |
| apotheosis/data_maps | 2 |
| apothic_compats/affix_loot_entries | 351 |
| apothic_compats/affixes | 282 |
| apothic_compats/apothic_invaders | 204 |
| apothic_compats/curios | 7 |
| apothic_compats/extra_gem_bonuses | 37 |
| apothic_compats/gear_sets | 53 |
| apothic_compats/gems | 4 |
| apothic_compats/rarity_override | 14 |
| apothic_compats/recipe | 75 |
| apothic_compats/tags | 7 |
| curios/tags | 11 |

## Inventário do artefato publisher — 10/12/2026

[Run 48635007187, artefato 16452016617](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16452016617), ZIP SHA-256 132109b69ea318bd257267880a5217428ebc9b115c7c2719be4cb8a94e0e5dbc recalculado. JAR oficial CF 8483936, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75 coincide com modlist; SHA-256 a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930. neoforge.mods.toml comprova modId/version/license, required neoforge [21,), minecraft [1.21.1,1.22), placebo [9.6.1,), apotheosis [8.0.1,). source-comparison.json: jar_data_count=source_data_count=1107; source_duplicate_conflicts, jar_only, source_only, semantic_equal_different_bytes, changed todos vazios. Logo igualdade byte a byte dos recursos data/ (não identidade binária de todo código compilado com source). Inventário inclui três mixins, runtime affix/event/loot/curio e classes datagen; ainda reconciliar classes/semântica e fechamento aplicável. Sem execução física. Reproduzir job exact_addon_inventory com archive source pinado e SHA-1 gate; verificar data-sha256.txt. Não substituir a contagem de fichas pela de recursos.
