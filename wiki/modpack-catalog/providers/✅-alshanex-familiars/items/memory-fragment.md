# Memory Fragment

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade

`alshanex_familiars:memory_fragment`, ItemRegistry.<clinit> @551; stack 16; UNCOMMON; binding direto @554 para construtor ()V. Superclasse `net/minecraft/world/item/Item`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md), identidade física instalada não verificada.

## Ativação e comportamento

use inicia uso, verifica ServerLevel @13–16 e procura estrutura pela tag AFStructureTags.MEMORY_FRAGMENT_LOCATED com posição do player, parâmetro de busca 100 e boolean false @27–37. Se não localizada, retorna consume(stack), sem consumo explícito. Se localizada, cria MemoryFragmentEntity em X/Z do player e Y=getY(0,5), signalTo(pos) @53–76, emite PROJECTILE_SHOOT, solicita addFreshEntity (retorno descartado), trigger USED_ENDER_EYE para ServerPlayer, som, consume(1,player), awardStat e swing. Duração de uso=0. Sem dano comprovado. A trajetória, sobrevivência/recuperação, tag de estruturas e aquisição permanecem pendentes. A ação de localização é distinta do uso como ingrediente do Familiar Spellbook.

## Localizadores e autoridade

- `net/alshanex/alshanex_familiars/item/MemoryFragment.<init>()V` — class SHA-256 `b08315a68cb4d6a739594eb7b5ee87772fc628a41c858a7b349f6c3b153d28f4`; code SHA-256 `38d058ebcbcead58844c28e3afb7e30ef74ca7b612fa21303084fd8a18d47310`; offsets 5, 8, 10, 13, 16, 19.
- `net/alshanex/alshanex_familiars/item/MemoryFragment.getUseDuration(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/entity/LivingEntity;)I` — class SHA-256 `b08315a68cb4d6a739594eb7b5ee87772fc628a41c858a7b349f6c3b153d28f4`; code SHA-256 `42ca1f85243342bd41983ab86f2235408fa46ded7466d4525196f66b9dbb5f3e`; offsets 0.
- `net/alshanex/alshanex_familiars/item/MemoryFragment.use(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder;` — class SHA-256 `b08315a68cb4d6a739594eb7b5ee87772fc628a41c858a7b349f6c3b153d28f4`; code SHA-256 `ce94e6d9cc472b7aea393b44ec092c1be4c88bcdf9f0f19a7393bf3ee66db598`; offsets 2, 9, 13, 16, 20, 27, 31, 34, 36, 37, 44, 53, 57, 60, 64, 67, 76, 80, 85, 89, 92, 98, 101, 103, 106, 110, 115, 122, 126, 129, 134, 136, 138, 146, 150, 154, 157, 160, 163, 166, 171, 173, 177, 181, 184, 189, 190, 195, 201.

[Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Não há hook homologado; NO_MUTATION; physical_qa=NOT_TESTED; provider_universe_closed=false. Manter parcial até fechar a cadeia causal material.
