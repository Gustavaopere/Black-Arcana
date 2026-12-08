# Item Frame Gems

**✅ Contrato técnico estático — escopo da fonte pinada.**

## Identidade e proveniência

Provider apotheosis, `apotheosis:item_frame_gems` (StructureProcessorType e processor_list), Apotheosis 8.9.0 / MC 1.21.1 / NeoForge / Java 21. Fonte release `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; identidade física anterior SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada ainda 8.8.0. [Dossiê](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md).

## Ativação e efeitos

`ItemFrameGemsProcessor.processEntity(LevelReader,BlockPos,StructureEntityInfo,StructureEntityInfo,StructurePlaceSettings,StructureTemplate)` lê NBT id da entidade processada. Só para ServerLevelAccessor e id minecraft:item_frame, chama writeEntityNBT; glow item frame não coincide. RNG de placement settings para blockPos. Busca player mais próximo com range -1 e boolean false delegados ao host; não impõe alcance positivo próprio. GenContext.forPlayerAtPos usa tier/luck/stages do jogador; se nenhum, standalone HAVEN, luck 0, stages vazio e biome/dimensão da posição.

## Parâmetros e consumidores

Codec purities Set opcional default vazio (todas); processor list stock chipped/flawed/normal/flawless/perfect, não cracked. `GemRegistry.getRandomItem` global filtra constraints e pesos; se não null, Purity.random com conjunto, Gem.toStack aplica mínimo de gema e escreve Item NBT por ItemStack.save(registryAccess). Se gem null não escreve Item; TileX/TileY/TileZ são atualizados em ambos os ramos. Não cria novo frame nem altera entidade em execução, apenas template NBT. Os quatro template pools tower_main, tower_leaf, tower_sand, tower_spruce referenciam item_frame_gems; structure set towers random_spread spacing 26, separation 18, salt 12121818, peso 1 por variante. Quantidade interna de frames e loot de templates NBT não decodificados; efeito por frame corresponde ao processador. Não confundir com loot global.


## Interoperabilidade e validação

Não é conjuração do jogador; custos, mana, cooldown de perk, dano ou status próprios: não aplicáveis. Authority do servidor/provider e host; intervenção conceitual em parâmetros de geração/ativação, não API mutadora homologada. Não duplicar spawn nem loot. `NO_MUTATION`, fail-closed, `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova inspeção binária, confirmação de overrides ou execução. Reproduzir pelas classes e recursos fixados no [dossiê](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md).

## Versão declarada 8.8.0 — complemento de fonte

O processor e seus recursos têm blobs iguais; não igualar o resultado de gemas porque dois perfis mudam entre releases. Ver [prova diferencial](../EVIDENCE-8.9.0-WORLDGEN-REWARDS.md#complemento-880--fronteira-causal-de-worldgen-e-spawner). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática de certificado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; não prova equivalência binária ou configuração instalada.
