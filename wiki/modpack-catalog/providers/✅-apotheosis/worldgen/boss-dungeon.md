# Boss Dungeon

**✅ Contrato técnico estático — escopo da fonte pinada.**

## Identidade e proveniência

Provider apotheosis, `apotheosis:boss_dungeon` (Feature + configured/placed variants), Apotheosis 8.9.0 / MC 1.21.1 / NeoForge / Java 21. Fonte release `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; identidade física anterior SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada ainda 8.8.0. [Dossiê](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md).

## Ativação e parâmetros

`BossDungeonFeature.place(FeaturePlaceContext<SuccessChanceFeatureConfig>)`. `SuccessChanceFeatureConfig.CODEC` admite float 0..1 obrigatório; `AdventureConfig.canGenerateIn` exige whitelist de dimensão (stock overworld), falha se rand.nextFloat() > success_chance. Configured feature stock success_chance=1; placed features de superfície/deep: count 6/8, altura uniforme de absolute 0 até below_top 0 / above_bottom 6 até absolute -1, in_square, filtro biome. `BlacklistModifier.modify` adiciona UNDERGROUND_STRUCTURES no phase ADD fora da lista (ver dossiê). Recursos usam campo legado forge:conditions module adventure; não presumir interpretação ativa por host. Sem jogador, efeito gerado no mundo. Raios X/Z independentes 3 + nextInt(3), 3–5; offsets Y -1..4. Requer todo piso e teto sólidos, conta aberturas 2x1 de ar na borda Y 0/1; aceita 1..5. Se falhar, retorna false antes da escrita.

## Efeitos, alvos e consumidores

Reescreve volume em cave air e três tipos de stone bricks, preserva chest onde o ramo o protege; paredes sem sólido abaixo podem virar ar. Loop de escrita y=3..-1 (não altera o teto y=4 no loop). Até dois baús, cada um com até 3 tentativas junto à parede interna, Y=0, posição air e exatamente um vizinho horizontal sólido; loot vanilla SIMPLE_DUNGEON. Instala `apotheosis:boss_spawner` na origem (veja [ficha](boss-spawner.md)), retorna true. Não invoca diretamente entidade e não garante dois baús nem sucesso por tentativa de geração.


## Interoperabilidade e validação

Não é conjuração do jogador; custos, mana, cooldown de perk, dano ou status próprios: não aplicáveis. Authority do servidor/provider e host; intervenção conceitual em parâmetros de geração/ativação, não API mutadora homologada. Não duplicar spawn nem loot. `NO_MUTATION`, fail-closed, `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova inspeção binária, confirmação de overrides ou execução. Reproduzir pelas classes e recursos fixados no [dossiê](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md).

## Versão declarada 8.8.0 — complemento de fonte

Algoritmo Feature e parâmetros de recursos iguais, incluindo blacklist/placements. A entidade não é criada neste callback. Ver [prova diferencial](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md#complemento-880--fronteira-causal-de-worldgen-e-spawner). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática de certificado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; não prova equivalência binária ou configuração instalada.
