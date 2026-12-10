# Rhinoceros

**Estado:** ⚠️ PARTIAL — raiz de aplicação de efeito por ataque com poção, N2 não certificado.

## Identidade

Alex's Mobs Continued 2.1.13, NeoForge Minecraft 1.21.1, modlist #021: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não presumir equivalência 2.3.0. Registry `alexsmobs:rhinoceros` @1749–1760 bootstrap296, EntityRhinoceros SHA-256 `2d35cb934b7aa8a151710609cd877a543ff1e7138e4fc240bcb42596c7e99963`.

## Ativação, parâmetros e custos

mobInteract Code `b05d48d0d65717521615367037fc5f0d27a86f019a0fce317d893baaf83e5d6d`: chama Animal.mobInteract primeiro. Adulto com POTION/SPLASH_POTION/LINGERING_POTION → getContainedPotion; se não nulo e applyPotion true, ENTITY_INTERACT, DYE_USE, usePlayerItem(player,hand,stack), GLASS_BOTTLE addItem ou se false drop, SUCCESS. Não inferir débito criativo/lado sem host. Ramo separado RHINOCEROS_FOODSTUFFS e !trusts(UUID) adiciona trusted UUID, usePlayerItem, EAT/som, SUCCESS. Fora desses ramos retorna super.

getContainedPotion Code `a42ca21299f4ce7adfc7106e514ab4208cfd672e59b32f86d7a2689904a7233a`: POTION_CONTENTS, null se ausente, extrai potion Optional e Holder.value; não lê custom effects. applyPotion Code `664570471e4e93be20190e488723a5081c8a8b695b98ffaa5fa589b8fbff4c60`: null ou Potions.WATER → resetPotion(), true; senão effects.size>=1 e registry ID não nulo do **primeiro** MobEffectInstance → guarda ID, amplifier, duration, inflictedCount=0, true; senão false. Não impor categoria de efeito inexistente.

## Liquidação

attackWithPotion(LivingEntity,F)V Code `b0a94ad256eb2589b4e31d2cf374f3805539f5f76d14c9f04bb5875224bad4c7`: lê getPotionEffect, pede hurt(mobAttack(self),amount), descarta bool; efeito não nulo → instancia duration/level armazenados. Só se alvo não possui mesmo efeito e addEffect true incrementa inflictedCount. count>15 e nextInt(3)==0 OU count>20 → resetPotion após ataque, inclusive se não aplicou efeito. Não são 15 cargas fixas; dano/efeito separados. Pendem callsites de ataque/charge, reset/getters, NBT, seleção, confiança e débito efetivo. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

CI [48436934710](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48436934710) SUCCESS, HEAD `df03cbc1fe2366885e7883843a64ea3871ca3341`, artifact 16351424027 ZIP SHA-256 `8beb99db4c13ab79d25d31478c03b617d47ca5aad80d2ee78477110463b691c4`, interoperability-followup.json SHA-256 `38139b76bded0274783aa7f94a2869b0843de9af0737f69bdea8f428f35e3a64`. Hashes recalculados e digest Actions confrontado; publisher 2.1.13. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD citado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Grupo newly_observed_roots e registry_census.

Tag de confiança/alimento publicada: `data/alexsmobs/tags/item/rhinoceros_foodstuffs.json`, SHA-256 `a509c1b7b52d9a9e016db06c4e6a9efd801937dbede85d0d61b84b1ed6c9b7e6` (registry_census.data_paths, artifact 16351424027). Membros e resolução ativa ainda não demonstrados.
