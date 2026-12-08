# Boss Dungeon 2

**✅ Contrato técnico estático — escopo da fonte pinada.**

## Identidade e proveniência

Provider apotheosis, `apotheosis:boss_dungeon_2` (Feature + configured/placed variants), Apotheosis 8.9.0 / MC 1.21.1 / NeoForge / Java 21. Fonte release `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; identidade física anterior SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada ainda 8.8.0. [Dossiê](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md).

## Ativação e parâmetros

`BossDungeonFeature2.place(FeaturePlaceContext<SuccessChanceFeatureConfig>)`. `SuccessChanceFeatureConfig.CODEC` admite float 0..1 obrigatório; `AdventureConfig.canGenerateIn` exige whitelist de dimensão (stock overworld), falha se rand.nextFloat() > success_chance. Configured feature stock success_chance=1; placed features de superfície/deep: count 6/8, altura uniforme de absolute 0 até below_top 0 / above_bottom 6 até absolute -1, in_square, filtro biome. `BlacklistModifier.modify` adiciona UNDERGROUND_STRUCTURES no phase ADD fora da lista (ver dossiê). Recursos usam campo legado forge:conditions module adventure; não presumir interpretação ativa por host. Raios X/Z 4; offsets Y -1..6; piso -1 e teto 3 totalmente sólidos, interior da camada 4 sólido (abs(x), abs(z) <4). Aberturas Y 0/1 em centros das quatro paredes: abs(z)=4 com x entre -1 e 1, ou abs(x)=4 com z entre -1 e 1; exige ao menos 3. Sem gate satisfeito retorna false.

## Efeitos, alvos e consumidores

Obtém template `apotheosis:boss_1` por StructureManager.get(...).get() e chama placeInWorld na origem deslocada (-4,-1,-4), settings novos, flag 4. Não tem fallback se template ausente e não testa retorno de placeInWorld. Duas posições de baú em cantos opostos do interior (x/z ±3, y=0) determinadas por dois booleans; substitui blocos e atribui SIMPLE_DUNGEON. Instala boss_spawner no centro; retorna true. Não é spawn direto. Hash do template fixado no dossiê; seu layout NBT interno não foi decodificado nesta sessão, escopo deste contrato é algoritmo de colocação, guardas e efeitos explícitos, sem afirmar detalhes decorativos internos.


## Interoperabilidade e validação

Não é conjuração do jogador; custos, mana, cooldown de perk, dano ou status próprios: não aplicáveis. Authority do servidor/provider e host; intervenção conceitual em parâmetros de geração/ativação, não API mutadora homologada. Não duplicar spawn nem loot. `NO_MUTATION`, fail-closed, `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova inspeção binária, confirmação de overrides ou execução. Reproduzir pelas classes e recursos fixados no [dossiê](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md).

## Versão declarada 8.8.0 — complemento de fonte

Algoritmo Feature e template NBT por blob iguais; não houve leitura nova do layout. A entidade não é criada neste callback. Ver [prova diferencial](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md#complemento-880--fronteira-causal-de-worldgen-e-spawner). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática de certificado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; não prova equivalência binária ou configuração instalada.
