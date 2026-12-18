# Naginata Magic Book

**Prova física Java21 (2026-12-17):** ✅ `COUNTED_EXACT` — `companions:book_naginata`, `dev.xylonity.companions.common.item.book.books.NaginataBook` (subclasse real de `AbstractMagicBook`), JAR físico `companions-neoforge-1.21.1-1.3.9.jar` SHA1 `BB37311F222DA6CE53ACA399A5436B486456C63A` / SHA256 `5E2FA39F0CB580F9AACED405377D877E11CB459571C51A57D1F467DC5E333EC6` (7204213 bytes), modId `companions`, version `1.3.9`. Item mágico provider-native, não spell Iron's. Cooldown, cast e aquisição anclados ao bytecode 1.3.9; +0 identidade nova vs. 1.3.4.

- Provider: **Companions!** (`companions`)
- Version: `1.3.9`
- Registry id: `companions:book_naginata`
- Concrete class: `dev.xylonity.companions.common.item.book.books.NaginataBook`
- Semantic type: **provider-owned Magic Book action**
- Semantic state: `COUNTED_EXACT` (**identidade estática somente**)
- Strict contribution: `1`
- Source-default cooldown: **140 ticks** (`CompanionsConfig.NAGINATA_COOLDOWN`)
- Source-level survival acquisition: **dedicated provider recipe**

## Action surface

targets along the player's look trace and calls down provider naginata projectiles; crouch input changes the firing pattern without minting a second action identity.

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

## Engenharia causal para perks — Naginata (bytecode 1.3.9, 17/12/2026)

**Evidência:** bytecode `dev/xylonity/companions/common/item/book/books/NaginataBook.class` (SHA-256 `030dffd7c4c66d057adc6a9b23df0bb87f2a00fec8e13cc64c40ca9e9da62ece`), `AbstractMagicBook.class`, `CompanionsConfig.class`, `CompanionsEntities.class`. JAR 1.3.9 SHA idêntico ao catálogo **para a identidade**; os valores auxiliares são `BYTECODE-CAUSALITY` e exigem QA com KnightLib 2.0.1 no runtime integrado.

### Matriz por eixo

| Eixo | Fato source-pinned no bytecode 1.3.9 | Status de hook |
|---|---|---|
| Ingresso / alvo inicial | `NaginataBook.use` (descriptor `(Lnet/minecraft/world/InteractionHand;Lnet/minecraft/world/entity/player/Player;)Lnet/minecraft/world/InteractionResult;`) somente server (`!level.isClientSide()`); **80 blocos** de projeção do olhar (`ProjectileUtil.getEntityHitResult(player, player.getLookAngle(), 80.0, e -> !Util.areEntitiesLinked(player, e), 2.0)`), AABB de seleção de entity `inflate(2.0)`, filtro `!Util.areEntitiesLinked`. Tenta `ProjectileUtil.getEntityHitResult` primeiro; **apenas se não encontrar entidade** faz raycast de bloco `ClipContext.Block.COLLIDER` até 80 blocos. Se ambos falham, **nenhuma naginata é criada**, mas o cooldown ainda é aplicado via `AbstractMagicBook.addCooldown`. | `SEM_HOOK_SEGURO` para aumentar range, redirecionar ou converter single-target em AOE. `inflate(2.0)` da consulta não é hitbox da naginata. |
| Seleção e obstáculos | Havendo entityHit, usa posição da entidade (`entityHitResult.getLocation()`) sem uma checagem local subsequente de bloco no mesmo ramo. **Risco hipotético** de adquirir alvo atrás de obstáculo, dependente de como `ProjectileUtil` resolve o segmento e candidatos; não afirmar exploit sem teste. | `NÃO_VERIFICADO` LOS seguro como boundary de perks. |
| Modo sem crouch | Invoca até **6** `HolinessNaginataProjectile` via `CompanionsEntities.HOLINESS_NAGINATA_PROJECTILE.get()` a partir de origem **20–30 blocos acima do alvo** (`targetY + 20 + random.nextInt(11)`), offsets X/Z aleatórios no intervalo aproximado **±15 blocos** (`random.nextFloat() * 30 - 15`), velocidade inicial **1.5–2.0 blocos/tick** (`1.5 + random.nextFloat() * 0.5`) em direção ao target. | `SEM_HOOK_SEGURO` para alterar número de projéteis, spread, velocidade, altitude e limite de fan-out. |
| Modo crouch | Invoca até **2** projéteis, offsets X/Z **±10 blocos** (`random.nextFloat() * 20 - 10`), mesma faixa de altitude (20–30 acima) e velocidade fixa **3.35 blocos/tick**; é **variante da mesma raiz mágica**, não um segundo spell ID. | `SEM_HOOK_SEGURO` para modificar padrão por perk sem novo boundary provider. |
| Dano/tipo | `HolinessNaginataProjectile.onHitEntity` (descriptor `(Lnet/minecraft/world/entity/Entity;)V`) usa `damageSources().indirectMagic(projectile, owner != null ? owner : projectile)` com config default `NAGINATA_DAMAGE=8.0` (field `D` = 8.0). Marca `dealtDamage=true` **antes** de chamar `hurt`; `findHitEntity` suprime hits posteriores se já marcado. Não houve prova de dano aceito em entidade, nem de cap por cast. | `CONFIG_NATIVE` dano global; perk individual por evento/settlement é `NÃO_VERIFICADO`; não aplicar Mastery ao simples spawn. |
| Colisão/visual | Classe herda `ThrownTrident`. `getBoundingBoxForCulling().inflate(10)` afeta **culling visual**, não comprova aumento da AABB física de hit. `setInvisible(true)` no spawn, alternância de visibilidade nos primeiros ticks (`tickCount < 5`). | `N/A` para interpretar culling como hitbox; **SEM_HOOK_SEGURO** para dimensão de colisão. |
| Lifecycle | `tickDespawn` descarta quando `inGroundTime >= timeToDespawn`; `timeToDespawn` é sorteado server-side **120–299 ticks** no construtor (`120 + random.nextInt(180)`). Sem prova nesta ficha de persistência do contador entre save/reload ou contagem de ticks em voo. | `NÃO_VERIFICADO` durabilidade/cleanup de entidade/reload. |
| Cooldown/custo | Default `NAGINATA_COOLDOWN=140 ticks` (`CompanionsConfig.NAGINATA_COOLDOWN`); reduz em função da **contagem de peças Mage**, com default 0.15 por peça (`MAGE_SET_COOLDOWN_REDUCTION`); ausência de pagamento explícito de mana no corpo do livro não prova que o modpack não modifica recursos. | `CONFIG_NATIVE` valores globais; `SEM_HOOK_SEGURO` cooldown per-caster. |

### Âncoras de bytecode (SHA-exato)

- `NaginataBook.use`: offset 0–98 (guard `!level.isClientSide`, `ProjectileUtil.getEntityHitResult` 80 blocos inflate 2.0, filtro linked, fallback block raycast 80 blocos, cooldown applied even on factory null)
- `NaginataBook.spawnNaginatas` (modo normal): offset 0–72 (loop 6, altitude targetY+20–30, offset X/Z ±15, speed 1.5–2.0, invokestatic `CompanionsEntities.HOLINESS_NAGINATA_PROJECTILE.get`, setOwner, addFreshEntity)
- `NaginataBook.spawnNaginatasCrouch`: offset 0–56 (loop 2, altitude targetY+20–30, offset X/Z ±10, speed 3.35 fixed)
- `HolinessNaginataProjectile.onHitEntity`: offset 0–60 (dealtDamage flag, hurt `indirectMagic` com `NAGINATA_DAMAGE`, findHitEntity suppression)
- `HolinessNaginataProjectile.tickDespawn`: offset 0–40 (inGroundTime >= timeToDespawn check, timeToDespawn = 120 + random.nextInt(180))
- `CompanionsConfig.NAGINATA_COOLDOWN`: field `I` = 140 (constant pool #748)
- `CompanionsConfig.NAGINATA_DAMAGE`: field `D` = 8.0 (constant pool #900)
- `CompanionsConfig.MAGE_SET_COOLDOWN_REDUCTION`: field `F` = 0.15f (constant pool #879)
- `CompanionsEntities.HOLINESS_NAGINATA_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #60)
- `AbstractMagicBook.addCooldown`: descriptor `(Lnet/minecraft/world/item/ItemStack;I)V`

### Fontes, testes e limites

QA prioritário: alvo entre mob e parede; entidade vista atrás de bloco; modo crouch vs normal; seis impactos coincidentes e invulnerability frames; cancelamento de `hurt`, PvP/party/owner-chain, spawn em chunks não carregados, efeitos de unload/restart, teto Y, dispersão e lag, além de atribuição de Mastery no hit realmente aceito. Não transformar seis projectiles em seis casts independentes nem impor policy Black Arcana em provider externo. **+0 IDs; integração RPG ⛔.**
Prior static identity dossier (1.3.4, same 9 IDs): ../EXACT-BINARY-MAGIC-BOOKS-1.3.4.md.
