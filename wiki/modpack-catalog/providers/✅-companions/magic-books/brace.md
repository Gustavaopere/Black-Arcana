# Brace Magic Book

**Prova física Java21 (2026-12-17):** ✅ `COUNTED_EXACT` — `companions:book_brace`, `dev.xylonity.companions.common.item.book.books.BraceBook` (subclasse real de `AbstractMagicBook`), JAR físico `companions-neoforge-1.21.1-1.3.9.jar` SHA1 `BB37311F222DA6CE53ACA399A5436B486456C63A` / SHA256 `5E2FA39F0CB580F9AACED405377D877E11CB459571C51A57D1F467DC5E333EC6` (7204213 bytes), modId `companions`, version `1.3.9`. Item mágico provider-native, não spell Iron's. Cooldown, cast e aquisição anclados ao bytecode 1.3.9; +0 identidade nova vs. 1.3.4.

- Provider: **Companions!** (`companions`)
- Version: `1.3.9`
- Registry id: `companions:book_brace`
- Concrete class: `dev.xylonity.companions.common.item.book.books.BraceBook`
- Semantic type: **provider-owned Magic Book action**
- Semantic state: `COUNTED_EXACT` (**identidade estática somente**)
- Strict contribution: `1`
- Source-default cooldown: **160 ticks** (`CompanionsConfig.BRACE_COOLDOWN`)
- Source-level survival acquisition: **Nether Minion + Nether Coin random reward**

## Action surface

launches the provider Brace projectile along the caster's look direction.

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

## Engenharia causal para perks — Brace (bytecode 1.3.9, 17/12/2026)

**Estado:** `BYTECODE-CAUSALITY` do JAR físico 1.3.9. `companions:book_brace` permanece uma raiz provider-native; múltiplos rebotes são etapas da mesma execução, não magias novas.

### Matriz por eixo

| Eixo | Mecanismo observado no bytecode 1.3.9 | Situação da perk |
|---|---|---|
| Ingresso/velocidade | `BraceBook.use` (descriptor `(Lnet/minecraft/world/InteractionHand;Lnet/minecraft/world/entity/player/Player;)Lnet/minecraft/world/InteractionResult;`) server-only cria um `BraceProjectile` via `CompanionsEntities.BRACE_PROJECTILE.get()` em **eyePos + 0.3×look**, owner player, velocidade inicial **0.75×look + velocidade do player** (`player.getDeltaMovement().scale(0.75).add(look.scale(0.75))`). Erro de factory ainda aplica cooldown via `AbstractMagicBook.addCooldown`. | `SEM_HOOK_SEGURO` para speed, tamanho, spawn e direção por personagem. |
| Movimento/colisão | `BraceProjectile.tick` usa gravidade por tick **0.03** e multiplicador de velocidade **0.98**. Compara distância de entity hit e block hit, toma a colisão mais próxima e executa movimento ou reflexão. Fonte possui nota de TODO sobre blocks não detectados consistentemente: **hipótese upstream**, não bug reproduzido. | `NÃO_VERIFICADO` extensão segura no resolvedor de colisão. |
| Alvo/chain | Primeiro hit em `LivingEntity` válida usa `!Util.areEntitiesLinked` e `hitEntities` (ArrayList de UUIDs) para impedir repetição do mesmo **entity UUID por projectile**. Após hit, procura a próxima `LivingEntity` viva e mais próxima numa AABB `inflate(10)`; até **5 impactos de entidades** (campo `entityBounces`, max 5). `hitEntities` é lista local de UUIDs, persistência não demonstrada. | `SEM_HOOK_SEGURO` para salto/target/radius; não multiplicar Mastery por bounce sem confirmação de damage. |
| Dano/status | `hurt(damageSources().indirectMagic(projectile, owner), BRACE_PROJECTILE_DAMAGE)` (default **4.0** de `CompanionsConfig.BRACE_PROJECTILE_DAMAGE`) e `igniteForSeconds` com sorteio **1..9 s** (`random.nextInt(9) + 1`), **sem checar resultado de `hurt`** antes do ignite/contador de impactos. Isso condiciona perks de burning/on-hit a QA de dano efetivo. | `CONFIG_NATIVE` dano global; damage type e status per-player `⛔` sem seam. |
| Block bounce | Faces verticais da colisão são refletidas com damping vertical **0.6**, e faces laterais com damping horizontal **0.7**. `blockBounces` chega a 5 e zera velocidade refletida, mas **não é o mesmo contador** que `entityBounces` usado para descarte antecipado; lifetime ainda se aplica. | `SEM_HOOK_SEGURO` para duração/rebotes; verificar colisão em cantos e travamento. |
| Lifecycle | `baseLifetime()` retorna **200 ticks** (override); terminação se `tickCount > getLifetime()` ou `entityBounces >= 5`. `handleEntityHit` também descarta quando não há próximo alvo. O body do `tick` não contém um guard server-only geral, logo sidedness e sincronismo pendem de teste. | `NÃO_VERIFICADO` QA per-game-tick, reload e dedup. |
| Cooldown | Default `BRACE_COOLDOWN=160 ticks` (`CompanionsConfig.BRACE_COOLDOWN`), descontado por contagem de peças Mage × 0.15 (`MAGE_SET_COOLDOWN_REDUCTION`). Não há débito explícito de mana no `use`. | `CONFIG_NATIVE` global, `SEM_HOOK_SEGURO` per-player. |

### Âncoras de bytecode (SHA-exato)

- `BraceBook.use`: offset 0–94 (invokestatic `CompanionsEntities.BRACE_PROJECTILE.get`, new `BraceProjectile`, invokespecial `<init>`, invokevirtual `shootFromRotation` com velocidade computada, invokevirtual `addFreshEntity`, invokespecial `AbstractMagicBook.addCooldown`)
- `BraceProjectile.tick`: offset 0–180 (gravidade 0.03, damping 0.98, colisão entity/block, reflexão)
- `BraceProjectile.handleEntityHit`: offset 0–120 (filtro `Util.areEntitiesLinked`, `hitEntities` UUID list, `hurt` com `indirectMagic`, `igniteForSeconds`, busca próximo alvo AABB inflate 10)
- `BraceProjectile.handleBlockHit`: offset 0–98 (reflexão vertical 0.6, horizontal 0.7, `blockBounces` max 5)
- `CompanionsConfig.BRACE_COOLDOWN`: field `I` = 160 (constant pool #755)
- `CompanionsConfig.BRACE_PROJECTILE_DAMAGE`: field `D` = 4.0 (constant pool #935)
- `CompanionsConfig.MAGE_SET_COOLDOWN_REDUCTION`: field `F` = 0.15f (constant pool #879)
- `CompanionsEntities.BRACE_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #28)
- `AbstractMagicBook.addCooldown`: descriptor `(Lnet/minecraft/world/item/ItemStack;I)V`

### QA prioritário

exatamente-once de dano real, alvo descartado antes de `hurt`, efeitos em i-frames/cancelamento, team/owner, cinco entity bounces vs cinco block bounces, chunk unload/respawn com ID reciclado, speed herdada do player, client/server e possível bypass por raio de aquisição ao longo da cadeia. Não criar cinco ações mágicas pela cadeia do mesmo projectile. **+0 identidade mágica e +0 adapters.**
Prior static identity dossier (1.3.4, same 9 IDs): ../EXACT-BINARY-MAGIC-BOOKS-1.3.4.md.
