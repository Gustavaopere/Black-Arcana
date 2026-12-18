# Ice Tornado Magic Book

**Prova física Java21 (2026-12-17):** ✅ `COUNTED_EXACT` — `companions:book_ice_tornado`, `dev.xylonity.companions.common.item.book.books.IceTornadoBook` (subclasse real de `AbstractMagicBook`), JAR físico `companions-neoforge-1.21.1-1.3.9.jar` SHA1 `BB37311F222DA6CE53ACA399A5436B486456C63A` / SHA256 `5E2FA39F0CB580F9AACED405377D877E11CB459571C51A57D1F467DC5E333EC6` (7204213 bytes), modId `companions`, version `1.3.9`. Item mágico provider-native, não spell Iron's. Cooldown, cast e aquisição anclados ao bytecode 1.3.9; +0 identidade nova vs. 1.3.4.

- Provider: **Companions!** (`companions`)
- Version: `1.3.9`
- Registry id: `companions:book_ice_tornado`
- Concrete class: `dev.xylonity.companions.common.item.book.books.IceTornadoBook`
- Semantic type: **provider-owned Magic Book action**
- Semantic state: `COUNTED_EXACT` (**identidade estática somente**)
- Strict contribution: `1`
- Source-default cooldown: **200 ticks** (`CompanionsConfig.ICE_TORNADO_COOLDOWN`)
- Source-level survival acquisition: **Overworld Minion + Copper Coin random reward**

## Action surface

summons the provider tornado projectile immediately ahead of the caster.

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

## Engenharia causal para perks — Ice Tornado (bytecode 1.3.9, 17/12/2026)

**Estado:** `BYTECODE-CAUSALITY` no JAR físico 1.3.9, sem prova do efeito no runtime integrado. Identidade `companions:book_ice_tornado` já era contada uma vez.

### Matriz por eixo

| Eixo | Implementação observada no bytecode 1.3.9 | Estado de integração |
|---|---|---|
| Cast / spawn | `IceTornadoBook.use` (descriptor `(Lnet/minecraft/world/InteractionHand;Lnet/minecraft/world/entity/player/Player;)Lnet/minecraft/world/InteractionResult;`) server-only (`!level.isClientSide()`) cria um `TornadoProjectile` via `CompanionsEntities.TORNADO_PROJECTILE.get()` ao nível Y do caster (`player.getY()`), deslocado **1 bloco** na direção **horizontal normalizada** de olhar (`look.normalize().scale(1.0)`), atribui owner (`setOwner(player)`) e aplica cooldown via `AbstractMagicBook.addCooldown` mesmo em falha da factory. | `SEM_HOOK_SEGURO` para cast ou spawn de múltiplos tornados. |
| Movimento | Tornado inicializa campos sincronizados `GROUNDY` (Y base), `STARTX`/`STARTZ` (origem), `ALPHA` (ângulo paramétrico) em `SynchedEntityData`; no `tick`, muda X/Z com trajetória paramétrica dependente de `t = tickCount * 0.2f` (`x = STARTX + Mth.cos(ALPHA + t) * radius`, `z = STARTZ + Mth.sin(ALPHA + t) * radius`), mantém altura base `GROUNDY`. Sua direção/curva não é um simples projétil em linha reta. | `SEM_HOOK_SEGURO` para velocidade/direção e range sem modificar provider. |
| Área/target | A cada tick examina `Entity` numa `getBoundingBox().inflate(1.0, 1.0, 1.0)` (AABB, não esfera), exclui entidades vinculadas usando `Util.areEntitiesLinked(owner, entity)`, aplica push na direção para fora (`entity.push(...)`), módulo parametrizado por **1.4** com pequeno offset Y e tenta `hurt(damageSources().indirectMagic(tornado, owner), ICE_TORNADO_DAMAGE)` em `LivingEntity`. | `SEM_HOOK_SEGURO` para hitbox, máximo de alvos e hit interval; Mastery por `hurt` realmente aceito. |
| Dano/tipo | Config default `ICE_TORNADO_DAMAGE=3.0` (field `D` = 3.0) em cada tentativa de dano por tick. Não há verificação local de sucesso em `hurt` antes de empurrar; Knockback/push não garante damage. | `CONFIG_NATIVE` dano global; nenhum hook de type conversion ou cap por jogador validado. |
| Lifetime/collisions | `baseLifetime()` retorna **120 ticks** (override: `bipush 120` → `ireturn`); `onHitBlock` ignora colisão com face superior/inferior (`Direction.UP`, `Direction.DOWN`), demais faces podem remover entidade (`discard()`); `onExpire` chama `discard()`. Lógica de push/hurt está no método `tick` sem guard local server-only, portanto sidedness necessita QA. | `NÃO_VERIFICADO` paridade client/server, cancelamentos, unloaded chunk e persistência. |
| Cooldown/custo | Default `ICE_TORNADO_COOLDOWN=200 ticks` (`CompanionsConfig.ICE_TORNADO_COOLDOWN`), redução per-piece Mage (0.15 por peça default, `MAGE_SET_COOLDOWN_REDUCTION`), sem mana cobrada nesse body. | `CONFIG_NATIVE` global, perk por jogador `⛔`. |

### Âncoras de bytecode (SHA-exato)

- `IceTornadoBook.use`: offset 0–64 (guard `!level.isClientSide`, invokestatic `CompanionsEntities.TORNADO_PROJECTILE.get`, new `TornadoProjectile`, position Y + look.horizontal.normalize × 1.0, setOwner, addFreshEntity, invokespecial `AbstractMagicBook.addCooldown`)
- `TornadoProjectile.tick`: offset 0–140 (parametric X/Z via cos/sin `tickCount * 0.2`, AABB inflate 1.0, `Util.areEntitiesLinked`, push módulo 1.4, hurt `indirectMagic` com `ICE_TORNADO_DAMAGE`)
- `TornadoProjectile.baseLifetime`: override retorna 120 (bipush 120, ireturn)
- `TornadoProjectile.onHitBlock`: offset 0–56 (ignora UP/DOWN, demais faces discard)
- `CompanionsConfig.ICE_TORNADO_COOLDOWN`: field `I` = 200 (constant pool #783)
- `CompanionsConfig.ICE_TORNADO_DAMAGE`: field `D` = 3.0 (constant pool #685)
- `CompanionsConfig.MAGE_SET_COOLDOWN_REDUCTION`: field `F` = 0.15f (constant pool #879)
- `CompanionsEntities.TORNADO_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #48)
- `AbstractMagicBook.addCooldown`: descriptor `(Lnet/minecraft/world/item/ItemStack;I)V`

### QA

testar empurrão sem dano (i-frames, cancelamento), owner e aliados, vários alvos em AABB, AABB exposto a paredes e faces de blocos, corner collision, cliente/servidor, dois tornados simultâneos, spawn sem direção horizontal e performance em entidades numerosas. Não somar tick damage como novo cast ou Mastery genérica. **+0 IDs e adapters.**
Prior static identity dossier (1.3.4, same 9 IDs): ../EXACT-BINARY-MAGIC-BOOKS-1.3.4.md.
