# Heal Ring Magic Book

**Prova física Java21 (2026-12-17):** ✅ `COUNTED_EXACT` — `companions:book_heal_ring`, `dev.xylonity.companions.common.item.book.books.HealRingBook` (subclasse real de `AbstractMagicBook`), JAR físico `companions-neoforge-1.21.1-1.3.9.jar` SHA1 `BB37311F222DA6CE53ACA399A5436B486456C63A` / SHA256 `5E2FA39F0CB580F9AACED405377D877E11CB459571C51A57D1F467DC5E333EC6` (7204213 bytes), modId `companions`, version `1.3.9`. Item mágico provider-native, não spell Iron's. Cooldown, cast e aquisição anclados ao bytecode 1.3.9; +0 identidade nova vs. 1.3.4.

- Provider: **Companions!** (`companions`)
- Version: `1.3.9`
- Registry id: `companions:book_heal_ring`
- Concrete class: `dev.xylonity.companions.common.item.book.books.HealRingBook`
- Semantic type: **provider-owned Magic Book action**
- Semantic state: `COUNTED_EXACT` (**identidade estática somente**)
- Strict contribution: `1`
- Source-default cooldown: **200 ticks** (`CompanionsConfig.HEAL_RING_COOLDOWN`)
- Source-level survival acquisition: **End Minion + End Coin random reward**

## Action surface

creates the provider healing-ring projectile/effect at the caster.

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

## Engenharia causal para perks — Heal Ring (bytecode 1.3.9, 17/12/2026)

**Estado:** `BYTECODE-CAUSALITY` no JAR físico 1.3.9; identidade SHA-exata e cooldown default não equivalem a cura efetivamente medida no modpack.

### Matriz por eixo

| Eixo | Mecânica causal no bytecode 1.3.9 | Fronteira de perk |
|---|---|---|
| Spawn / dono | `HealRingBook.use` (descriptor `(Lnet/minecraft/world/InteractionHand;Lnet/minecraft/world/entity/player/Player;)Lnet/minecraft/world/InteractionResult;`) cria `HEAL_RING_PROJECTILE` via `CompanionsEntities.HEAL_RING_PROJECTILE.get()` **somente no servidor** (`!level.isClientSide()`), na posição do player (`player.position()`), com `setOwner(player)` e `level.addFreshEntity`. Cooldown é aplicado via `AbstractMagicBook.addCooldown` mesmo com factory `null`. | `SEM_HOOK_SEGURO` para múltiplos anéis, posição alternativa ou healing projectile re-spawn. |
| Alvo / geometria | Ao trigger, `HealRingProjectile.tick` escolhe **todas** `LivingEntity` em `owner.getBoundingBox().inflate(2.0, 2.0, 2.0)`; é **AABB**, não esfera raio 2; não filtra equipe, hostilidade ou vínculo no método (`Util.areEntitiesLinked` não chamado aqui). | `SEM_HOOK_SEGURO` para excluir hostis/expandir área por perk sem provider API. |
| Momento / duração | Campo `hasHealed` (boolean) começa false. Quando `tickCount % 10 == 0` e ainda false, realiza uma rodada e marca true; **máximo uma rodada local por entidade anel**. `baseLifetime()` retorna **23 ticks** (override: `bipush 23` → ireturn). Não há serializer local demonstrado para `hasHealed`; reload e exatamente-once precisam teste. | `SEM_HOOK_SEGURO` para duração/taxa de pulses. Não presumir cura cada 10 ticks. |
| Cura e inversão | Se `entity.isInvertedHealAndHarm()` (undead), chama `hurt(damageSources().indirectMagic(ring, owner), HEAL_RING_HEALING)`; caso contrário chama `entity.heal(HEAL_RING_HEALING)`. Config default `HEAL_RING_HEALING=6.0` **health points** (field `D` = 6.0); efeito real limitado pelo dano/HP faltante e resistência/eventos. | `CONFIG_NATIVE` para magnitude global; boost por usuário **NÃO_VERIFICADO**. Mastery deve contar cura efetiva e dano aceito separadamente, não tentativa. |
| Sidedness / sync | O bloco local de cura/dano **não testa `!level.isClientSide`** no `tick` examinado; partículas possuem `instanceof ServerLevel`, mas execução efetiva em ambos os lados depende de engine/entidade. Esse é um risco de duplicação de observação, não bug comprovado. | **⛔** não disparar perks client-side. |
| Cooldown/custos | Default `HEAL_RING_COOLDOWN=200 ticks` (`CompanionsConfig.HEAL_RING_COOLDOWN`), multiplicado por `1 - (peças Mage × 0.15)` (`MAGE_SET_COOLDOWN_REDUCTION`). O `use` não debitou mana explicitamente. | `CONFIG_NATIVE` global; não criar custo transacional duplicado no Black Arcana. |

### Âncoras de bytecode (SHA-exato)

- `HealRingBook.use`: offset 0–58 (guard `!level.isClientSide`, invokestatic `CompanionsEntities.HEAL_RING_PROJECTILE.get`, new `HealRingProjectile`, invokespecial `<init>` com owner, invokevirtual `addFreshEntity`, invokespecial `AbstractMagicBook.addCooldown`)
- `HealRingProjectile.tick`: offset 0–94 (AABB inflate 2.0, iteração entidades, `tickCount % 10 == 0` guard, `hasHealed` flag, `isInvertedHealAndHarm` branch, `heal`/`hurt` com `HEAL_RING_HEALING`)
- `HealRingProjectile.baseLifetime`: override retorna 23 (bipush 23, ireturn)
- `CompanionsConfig.HEAL_RING_COOLDOWN`: field `I` = 200 (constant pool #769)
- `CompanionsConfig.HEAL_RING_HEALING`: field `D` = 6.0 (constant pool #706)
- `CompanionsConfig.MAGE_SET_COOLDOWN_REDUCTION`: field `F` = 0.15f (constant pool #879)
- `CompanionsEntities.HEAL_RING_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #36)
- `AbstractMagicBook.addCooldown`: descriptor `(Lnet/minecraft/world/item/ItemStack;I)V`, aplica redução por `Util.getMageArmorCount(player) × MAGE_SET_COOLDOWN_REDUCTION`

### QA de aceitação

LivingEntity com HP total/parcial, undead/entidades invertidas, aliados e hostis, duas ativações simultâneas, recast, chunk unload, death/logout do dono, delay e servidor dedicado. Recompensa de Mastery somente por delta de HP ou dano pós-settlement observável; nenhum hook seguro foi homologado. **+0 novas magias.**
Prior static identity dossier (1.3.4, same 9 IDs): ../EXACT-BINARY-MAGIC-BOOKS-1.3.4.md.
