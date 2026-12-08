# Evidence — 8.9.0: overlays de gemas e gates de geração

Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte release 7dd7cec26830074f1745529eb8f1f533092733d0; JAR previamente identificado SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist publicada ainda declara 8.8.0 (SHA-1 1e4837fcaf24fe73dba1082656736d872690b303). Sem nova prova binária ou instalação atual reconciliada.

## Fontes e reprodução

No checkout oficial Apotheosis em `7dd7cec26830074f1745529eb8f1f533092733d0`, usar `git rev-parse HEAD:<path>` e `git show HEAD:<path>` para comparar os blobs abaixo (base src/main/java/dev/shadowsoffire/apotheosis/):

| Caminho relativo | Git blob SHA-1 |
|---|---|
| socket/gem/ExtraGemBonusRegistry.java | 33bf35c9d944eb659bc8cc6d8ce466aa94bdb873 |
| socket/gem/Gem.java | f547648e25f5ee2bdbde09c14fe1b75d774e20cd |
| socket/gem/GemRegistry.java | 64304aef0441df2cd00265103249d42a2ca79c73 |
| socket/gem/GemInstance.java | 00b33e48e98d35b37e45968592ac8f51e05f7232 |
| socket/gem/bonus/GemBonus.java | 3712fd447479cadb4de46fbe9c8053c8ddfd03da |
| tiers/Constraints.java | 22d0486896e56713f42a827d6bf2fb55a3b87edf |
| tiers/GenContext.java | a0c86979a54a3ecc34ce4d36b02b2049f618e103 |
| tiers/TieredDynamicRegistry.java | f5f9cbd8f0400c819de8dec3816c44030baa6983 |
| compat/GameStagesCompat.java | 57d4163754f9738b220daed734e50892f934283a |
| Apotheosis.java | 5019054fee83fa44e2dcd602f283bddadecb1cca |

Placebo fonte pinada `c3646b6bfd8473bdf2318dbdf5a8cdbf24d811b2`, src/main/java/dev/shadowsoffire/placebo/reload/DynamicRegistry.java blob 6d9223e2aa645b651716c15438ca49cb062fbb2c: flags synced/subtypes, apply, beginReload, onReload, registerToBus e reload integrado/dedicado. Árvore Git recursiva da release consultada sem truncamento; nenhuma entrada de caminho extra_gem_bonuses. Isso não prova ausência no pack.

Dossiê publicado de modlist: `PROJECT-INSTRUCTIONS/modlist/Adventure and RPG + Armor, Tools, and Weapons + Magic + Mobs/✅-apotheosis v8.8.0.md`, blob ea82780c430d257ca4f9e331d5ddd4e491516f2c, identifica versão 8.8.0 e dependências à época da exportação. Não altera a modlist nem resolve conflito com inspeção física anterior de 8.9.0.

## Escopo e verificação

Dois contratos compartilhados independentes: overlay de bônus por categoria, e gate de geração que recebe contexto nativo. Não contabilizar registros externos não identificados, callbacks ou novos casts. Exemplos dedutivos: overlay de categoria já ocupada é rejeitado antes de append; overlay em categoria livre fica elegível quando supports(purity), mantendo unique; stages ["x"] com ctx.stages vazio rejeita, stages vazio passa se os demais filtros passam. Não foram executados testes no jogo, datapacks ou nova leitura do JAR. A fonte permite reproduzir as deduções. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED`.

Recorte anterior 253 + dois mecanismos documentados = 255; dez fichas Twilight permanecem condicionais/parciais, gateways externos não promovidos. Não é universo integral fechado.

## Complemento de comparação com a versão declarada 8.8.0

Na fonte oficial e825cd9dcb9a6fff5e163659812ff32390e343a6, os blobs ExtraGemBonusRegistry, Gem, GemRegistry, Constraints, GenContext, TieredDynamicRegistry e GameStagesCompat são idênticos aos da tabela 8.9.0 acima. Comparação direta dos blobs Git nesta sessão. Isso confirma a igualdade desses corpos na fonte, não identidade de binário ou de dependências/loader; não promover automaticamente os certificados históricos. Modlist permanece 8.8.0. NO_MUTATION.
