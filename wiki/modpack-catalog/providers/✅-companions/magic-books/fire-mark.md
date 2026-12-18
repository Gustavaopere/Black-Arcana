# Fire Mark Magic Book

**Prova física Java21 (2026-12-17):** ✅ `COUNTED_EXACT` — `companions:book_fire_mark`, `dev.xylonity.companions.common.item.book.books.FireMarkBook` (subclasse real de `AbstractMagicBook`), JAR físico `companions-neoforge-1.21.1-1.3.9.jar` SHA1 `BB37311F222DA6CE53ACA399A5436B486456C63A` / SHA256 `5E2FA39F0CB580F9AACED405377D877E11CB459571C51A57D1F467DC5E333EC6` (7204213 bytes), modId `companions`, version `1.3.9`. Item mágico provider-native, não spell Iron's. Cooldown, cast e aquisição anclados ao bytecode 1.3.9; +0 identidade nova vs. 1.3.4.

- Provider: **Companions!** (`companions`)
- Version: `1.3.9`
- Registry id: `companions:book_fire_mark`
- Concrete class: `dev.xylonity.companions.common.item.book.books.FireMarkBook`
- Semantic type: **provider-owned Magic Book action**
- Semantic state: `COUNTED_EXACT` (**identidade estática somente**)
- Strict contribution: `1`
- Source-default cooldown: **140 ticks** (`CompanionsConfig.FIRE_MARK_COOLDOWN`)
- Source-level survival acquisition: **Nether Minion + Nether Coin random reward**

## Action surface

places a provider Fire Mark ring at a looked-at block within the source-defined trace range, with caster-position fallback.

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

## Engenharia causal para perks — Fire Mark (bytecode 1.3.9, 17/12/2026)

**Estado da prova:** `BYTECODE-CAUSALITY` no JAR físico 1.3.9; o JAR físico valida identidade estática, não execução desses auxiliares. `FIRE_MARK_RING_PROJECTILE` é efeito filho, **não** um décimo Magic Book.

### Matriz por eixo

| Eixo | Parâmetro e cadeia verificados no bytecode 1.3.9 | Mutabilidade por perk |
|---|---|---|
| Targeting / range | `FireMarkBook.use` (descriptor `(Lnet/minecraft/world/InteractionHand;Lnet/minecraft/world/entity/player/Player;)Lnet/minecraft/world/InteractionResult;`) faz raycast de **blocos** `ClipContext.Block.COLLIDER` sem fluidos até **50 blocos** (`BlockHitResult` com `getBlockPos()`). Se houver bloco atingido e posição dentro de 50 blocos do olho (`eyePosition.distanceTo(blockPos) <= 50`), tenta colocar o anel no centro X/Z do bloco e Y+1. Sem sucesso, faz **fallback na posição do caster** (`player.blockPosition()`). Não é target entity, nem AOE centrada no primeiro mob. | `SEM_HOOK_SEGURO` para redirecionar, aumentar alcance ou trocar bloco por entity. |
| Lado de execução | Criação do `FireMarkRingProjectile` via `CompanionsEntities.FIRE_MARK_RING_PROJECTILE.get()` ocorre **fora do guard server-only** no próprio `use`; o guard `!level.isClientSide()` abrange somente cooldown (`AbstractMagicBook.addCooldown`). Entity spawn client+server, duplicações visuais/transitórias e event forwarding exigem QA em cliente real. | `NÃO_VERIFICADO` como ponto de cast autoritativo externo. |
| Área e frequência | `FireMarkRingProjectile.tick` consulta, **server-only** (`!level.isClientSide()`), entidades em AABB X/Z **±RADIUS**, Y **±1** (`getBoundingBox().inflate(RADIUS, 1, RADIUS)`). Config default `FIRE_MARK_EFFECT_RADIUS=2.5` (field `F` = 2.5f), mas campo `RADIUS` é avaliado no construtor da entidade; não é distância esférica. Verifica `!Util.areEntitiesLinked`; aplica efeito `FIRE_MARK` (MobEffect) apenas se alvo ainda não tem o efeito (`!entity.hasEffect(CompanionsEffects.FIRE_MARK.get())`). | `CONFIG_NATIVE` para raio global; sem hook per-caster validado. |
| Duração/status | Debuff `FIRE_MARK` com duração aleatória **100..399 ticks** (`random.nextInt(300) + 100`), amplifier 0, e `baseLifetime()=30 ticks` no anel (override); a repetição em ticks não gera uma magia nova nem garante novo efeito em alvo já marcado. `FireMarkProjectile` separado é componente visual que segue portador com esse efeito; não é a entidade criada diretamente pelo livro. | `SEM_HOOK_SEGURO` para duração/amplificador e geração de marca secundária. |
| Cooldown/custos | Default `FIRE_MARK_COOLDOWN=140 ticks` (`CompanionsConfig.FIRE_MARK_COOLDOWN`), reduzido por **número de peças Mage** × 0.15 cada (`MAGE_SET_COOLDOWN_REDUCTION`); sem mana/XP diretamente debitados no corpo do livro examinado. | `CONFIG_NATIVE` para valores globais; `NÃO_VERIFICADO` preço de runtime por outros handlers. |
| Dano/tipo | O anel aplica status no método examinado, sem `hurt` direto. Danos associados ao status e demais processos devem ser rastreados no handler do efeito, não imputados ao cast inicial. | `NÃO_VERIFICADO` dano downstream; sem converter tipo de dano neste hook. |

### Âncoras de bytecode (SHA-exato)

- `FireMarkBook.use`: offset 0–72 (raycast `ClipContext.Block.COLLIDER` 50 blocos, fallback player pos, invokestatic `CompanionsEntities.FIRE_MARK_RING_PROJECTILE.get`, new `FireMarkRingProjectile`, invokevirtual `addFreshEntity`, invokespecial `AbstractMagicBook.addCooldown` **fora** do guard `!isClientSide`)
- `FireMarkRingProjectile.tick`: offset 0–84 (guard `!level.isClientSide`, AABB inflate `RADIUS` X/Z e 1 Y, filtro `Util.areEntitiesLinked`, verifica `hasEffect`, `addEffect` com duração random 100–399)
- `FireMarkRingProjectile.baseLifetime`: override retorna 30 (iconst_1, iconst_4, iadd → 30)
- `CompanionsConfig.FIRE_MARK_COOLDOWN`: field `I` = 140 (constant pool #762)
- `CompanionsConfig.FIRE_MARK_EFFECT_RADIUS`: field `F` = 2.5f (constant pool #699)
- `CompanionsConfig.MAGE_SET_COOLDOWN_REDUCTION`: field `F` = 0.15f (constant pool #879)
- `CompanionsEntities.FIRE_MARK_RING_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #32)

### QA priorizado

observar spawn client/server e fallback de raycast sem bloco; checar verticalidade da área, recast, alvos protegidos, refresh do status, descarga de chunk, configuração efetiva e aplicação downstream de `FIRE_MARK`. Não premiar Mastery a cada tick do anel. **+0 identidades novas, +0 adapters.**
Prior static identity dossier (1.3.4, same 9 IDs): ../EXACT-BINARY-MAGIC-BOOKS-1.3.4.md.
