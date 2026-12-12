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

## Reconciliação semântica aritmética — 10/12/2026

A partir de data-sha256.txt do ZIP publisher e das 803 linhas únicas do INDEX na revisão 454d12c4134f9b91580a859477b90f292edfe5b8: 282 affixes -> 141 raízes (135 fichas affix e seis técnicas específicas); 204 invaders -> 131 raízes normalizando o segmento /ancient/ (73 pares, 58 singletons); 397 loot entries -> 351 próprias (340 fichas loot e 11 Curios) + uma regra agregada para 46 overrides Twilight; 37 extras de gema -> 22 fichas de bônus host agregando 33 entradas, 4 extras absorvidos nas quatro fichas gem; 53 gear sets, 75 receitas, 28 rarity overrides -> 14 pares, 2 data maps -> seis regras spawn e uma exclusão. 25 arquivos auxiliares (7 curios, 7 tags próprias e 11 tags curios) não são objetos independentes. Quatro raízes de código (projectile velocity e três stats de encantamento). Soma 141+131+351+1+22+4+53+75+14+7+4 = 803. Isto reconcilia contagens, não prova sozinho a bijeção de todos os IDs nem encerra o escopo aplicável; variantes condicionais e consumidores pendentes continuam separados.

Entrypoint fonte pinada ApothicCompats.java blob 736b4ab011805ee49d91a72fb6771f1c5949b646: inicializa registries/categorias, eventos, configuração STARTUP e datagen. Config.java e54580808f1e34ba4d7c7bb1a9fe47e3868ad4f4: Curios.enableCustomCurios default true; Comp.java 41d7471af647f5e33704a6ba24e64b88cb914961 condiciona 11 registros de item a Curios e config; ModCurioItem.java 0ef004da88fa2e0b4a5d9fa36b1c2869f0d9d20a stack 1, equip from use true. ModLootCategories.java 8b0f3e5206997465c2c25341ff8aad9eb3e6573b: quatro categorias de armas dependentes do mod e 14 categorias Curios, predicado tag OR ICurio, prioridade 1000; componentes das cadeias de afixos/loot, não novas habilidades por nome de categoria. AffixEvents.java 0c619f4eb4fca13a85655598d99eb70c73f7d48e e AttributeEvents.java ad1970803d9e142f093478995460864a7718c760 conectam eventos já tratados. Inventário compilado e fonte correspondem em nomes de classes relevantes; não afirmar igualdade byte a byte do código compilado.

## Fechamento do universo — 11/12/2026 UTC

94 classfiles (81 top-level e 13 internas), dos quais 62 top-level datagen e 19 fora de data; 81 fontes Java na árvore pinada. A [prova de aplicabilidade](EVIDENCE-APPLICABILITY-0.2.4.2.md) fecha o mapeamento de classes e recursos, 803 fichas, 310 aplicáveis certificadas e 493 condicionais preservadas, sem adicionar casts próprios. Ver reconciliação de caminhos no PR #1366. SHA-1 e SHA-256 publisher e comparação 1107/1107 reutilizados. Não equivale a QA física ou paridade dos corpos.
