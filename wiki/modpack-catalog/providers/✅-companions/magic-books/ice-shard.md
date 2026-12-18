# Ice Shard Magic Book

**Prova física Java21 (2026-12-17):** ✅ `COUNTED_EXACT` — `companions:book_ice_shard`, `dev.xylonity.companions.common.item.book.books.IceShardBook` (subclasse real de `AbstractMagicBook`), JAR físico `companions-neoforge-1.21.1-1.3.9.jar` SHA1 `BB37311F222DA6CE53ACA399A5436B486456C63A` / SHA256 `5E2FA39F0CB580F9AACED405377D877E11CB459571C51A57D1F467DC5E333EC6` (7204213 bytes), modId `companions`, version `1.3.9`. Item mágico provider-native, não spell Iron's. Cooldown, cast e aquisição anclados ao bytecode 1.3.9; +0 identidade nova vs. 1.3.4.

- Provider: **Companions!** (`companions`)
- Version: `1.3.9`
- Registry id: `companions:book_ice_shard`
- Concrete class: `dev.xylonity.companions.common.item.book.books.IceShardBook`
- Semantic type: **provider-owned Magic Book action**
- Semantic state: `COUNTED_EXACT` (**identidade estática somente**)
- Strict contribution: `1`
- Source-default cooldown: **180 ticks** (`CompanionsConfig.ICE_SHARD_COOLDOWN`)
- Source-level survival acquisition: **Overworld Minion + Copper Coin random reward**

## Action surface

launches the provider ice-shard projectile from the caster; the projectile receives the caster's recent combat target hint when available.

## Registration closure

The exact 1.3.9 JAR registers this item directly in `CompanionsItems` as a concrete `AbstractMagicBook` subclass. No mod-presence/config branch around the nine Magic Book registrations was found. Registry identity unchanged from 1.3.4.

## Acquisition boundary

The route above is closed at source/catalog level. Effective assembled-pack loot, recipe/datapack mutation, probabilities and deployed config remain runtime QA.

## Soul Mage deduplication

Soul Mage can consume/equip the same Magic Book identity. Its AI goal reuses this action and does not mint a second semantic object.

## Authority boundary

Companions! remains authority for activation, cooldown/config settlement and any projectile/effect/state created by this action. Black Arcana must not replay the provider's damage, healing, summon/projectile or cooldown settlement.

## Evidence boundary

The source-default cooldown and action description are factual metadata from the pinned provider inventory, not deployed-pack measurements. Runtime attribution, protection behavior, multiplayer behavior and lifecycle remain separate QA.

Source: `../SOURCE-1.3.9-MAGIC-BOOK-INVENTORY.md`.

## Engenharia causal para perks — Ice Shard (bytecode 1.3.9, 17/12/2026)

**Estado:** `BYTECODE-CAUSALITY` no JAR físico 1.3.9. A prova física do `companions:book_ice_shard` confirma a classe/identidade, **não** os resultados de dano congelante desses projéteis; engine host e cliente pendentes.

### Matriz por eixo

| Eixo | Fato causal verificado no bytecode 1.3.9 | Perks e restrição |
|---|---|---|
| Ingresso / spawn | `IceShardBook.use` (descriptor `(Lnet/minecraft/world/InteractionHand;Lnet/minecraft/world/entity/player/Player;)Lnet/minecraft/world/InteractionResult;`) somente server (`!level.isClientSide()`) cria **um `BigIceShardProjectile`** via `CompanionsEntities.BIG_ICE_SHARD_PROJECTILE.get()` acima e lateral ao player (`eyePosition.add(right.scale(0.5)).add(up.scale(0.5))`), escolhe direção inicial num cone de **30°** (`random.nextFloat() * 0.5 - 0.25` pitch/yaw) e velocidade **0.2 bloco/tick** (`look.scale(0.2)`); anexa owner (`setOwner(player)`). Pega como hint `player.getLastHurtByMob()` ou `player.getLastHurtMob()`, não retarget livre. | `SEM_HOOK_SEGURO` para velocidade, cone ou mudança de alvo por perk. |
| Fase grande / fan-out | `BigIceShardProjectile.tick` desliga gravidade (`setNoGravity(true)`), reduz velocidade por fator **0.95** por tick até o tick **25** (`tickCount == 25`); neste tick tenta criar **5 `SmallIceShardProjectile`** via `CompanionsEntities.SMALL_ICE_SHARD_PROJECTILE.get()`, herdando owner e target sugerido, ou executa seleção de entidade no olhar **até 64 blocos** (`getLookAngle()`, raycast 64 blocos); sem alvo, pequenos seguem olhar do dono em dispersão aleatória de **8°** e velocidade inicial **0.4**. 5 projéteis filhos **não** são 5 casts. | `SEM_HOOK_SEGURO` para quantidade, targeting, lifetime e fan-out. A atribuição de dano precisa propagar owner/cast sem duplicação. |
| Small shard / homing | Em `SmallIceShardProjectile.tick`: fase inicial de **20 ticks** fricção **0.95** (`deltaMovement.scale(0.95)`); depois, velocidade com fricção **0.88** e aceleração **0.04** na direção do alvo ou do olhar atual do dono (`target != null ? target.position().subtract(this.position()).normalize().scale(0.04) : owner.getLookAngle().scale(0.04)`). Descarte explícito no tick **200** (`tickCount >= 200`) se não colidir antes. | `NÃO_VERIFICADO` hook para acceleration/turn rate/range ou limites de reaquisição. |
| Dano/tipo/status | No `SmallIceShardProjectile.onHitEntity` (descriptor `(Lnet/minecraft/world/entity/Entity;)V`), chama `hurt(damageSources().indirectMagic(shard, owner), SMALL_ICE_SHARD_DAMAGE)` (default **2.5** de `CompanionsConfig.SMALL_ICE_SHARD_DAMAGE`) e então adiciona **100 ticks** de `setTicksFrozen(100)` pelo default, **sem conferir `hurt` retornado**. Isso é um freeze por incremento no source, não prova de aplicação efetiva/PvP. | `CONFIG_NATIVE` dano e freeze globais; **⛔** perk de dano/elemento/freeze sem settlement seguro. |
| Sidedness | Fan-out do BigIceShard no tick 25 está fora de `!level.isClientSide()` no corpo examinado; partículas e evento 3 têm branches client/server. Um eventual spawn no cliente não prova duas entidades autoritativas no servidor. | QA client/server obrigatório, sem perks client-owned. |
| Cooldown/custo | Default `ICE_SHARD_COOLDOWN=180 ticks` (`CompanionsConfig.ICE_SHARD_COOLDOWN`); reduz em `peças Mage × 0.15` (`MAGE_SET_COOLDOWN_REDUCTION`). O livro não mostra débito direto de mana; não criar segundo recurso. | `CONFIG_NATIVE` global, adapter per-player não homologado. |

### Âncoras de bytecode (SHA-exato)

- `IceShardBook.use`: offset 0–82 (guard `!level.isClientSide`, invokestatic `CompanionsEntities.BIG_ICE_SHARD_PROJECTILE.get`, new `BigIceShardProjectile`, position offset right/up 0.5, cone 30°, speed 0.2, setOwner, addFreshEntity, invokespecial `AbstractMagicBook.addCooldown`)
- `BigIceShardProjectile.tick`: offset 0–120 (noGravity, damping 0.95 até tick 25, fan-out 5 small shards, target acquisition 64 blocos, fallback owner look)
- `SmallIceShardProjectile.tick`: offset 0–110 (fase 0–20: damping 0.95; fase 20+: damping 0.88 + accel 0.04向 target/look; descarte tick 200)
- `SmallIceShardProjectile.onHitEntity`: offset 0–48 (hurt `indirectMagic` com `SMALL_ICE_SHARD_DAMAGE`, `setTicksFrozen(100)` sem checar resultado)
- `CompanionsConfig.ICE_SHARD_COOLDOWN`: field `I` = 180 (constant pool #776)
- `CompanionsConfig.SMALL_ICE_SHARD_DAMAGE`: field `D` = 2.5 (constant pool #727)
- `CompanionsConfig.MAGE_SET_COOLDOWN_REDUCTION`: field `F` = 0.15f (constant pool #879)
- `CompanionsEntities.BIG_ICE_SHARD_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #40)
- `CompanionsEntities.SMALL_ICE_SHARD_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #44)
- `AbstractMagicBook.addCooldown`: descriptor `(Lnet/minecraft/world/item/ItemStack;I)V`

### QA

contador de cinco filhos em servidor único; owner e client ghost, direção alterada entre charge e fase 2, alvo depois de logout, perda de alvo/dimensão, dano cancelado seguido de `setTicksFrozen`, caps PvP, team check e Mastery por hit efetivo com dedup do cast pai. Nenhum hook de `DamageType` ou de transformação elemental foi demonstrado. **+0 raízes.**
Prior static identity dossier (1.3.4, same 9 IDs): ../EXACT-BINARY-MAGIC-BOOKS-1.3.4.md.
