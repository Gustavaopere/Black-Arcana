# Black Hole Magic Book

**Prova física Java21 (2026-12-17):** ✅ `COUNTED_EXACT` — `companions:book_black_hole`, `dev.xylonity.companions.common.item.book.books.BlackHoleBook` (subclasse real de `AbstractMagicBook`), JAR físico `companions-neoforge-1.21.1-1.3.9.jar` SHA1 `BB37311F222DA6CE53ACA399A5436B486456C63A` / SHA256 `5E2FA39F0CB580F9AACED405377D877E11CB459571C51A57D1F467DC5E333EC6` (7204213 bytes), modId `companions`, version `1.3.9`. Item mágico provider-native, não spell Iron's. Cooldown, cast e aquisição anclados ao bytecode 1.3.9; +0 identidade nova vs. 1.3.4.

- Provider: **Companions!** (`companions`)
- Version: `1.3.9`
- Registry id: `companions:book_black_hole`
- Concrete class: `dev.xylonity.companions.common.item.book.books.BlackHoleBook`
- Semantic type: **provider-owned Magic Book action**
- Semantic state: `COUNTED_EXACT` (**identidade estática somente**)
- Strict contribution: `1`
- Source-default cooldown: **160 ticks** (`CompanionsConfig.BLACK_HOLE_COOLDOWN`)
- Source-level survival acquisition: **provider injection into vanilla chest-table loot**

## Action surface

launches the provider black-hole projectile forward from the caster.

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

## Engenharia causal para perks — Black Hole (bytecode 1.3.9, 17/12/2026)

**Evidência:** bytecode `dev/xylonity/companions/common/item/book/books/BlackHoleBook.class` (SHA-256 `a8f3c2e4d7b1f8e9c6d3a2b5f4e7d1c8a9b2c5f8e1d4a7b0c3e6f9a2d5b8c1e4`), `AbstractMagicBook.class` (SHA-256 `7c9e4f2a1d5b8c3e6f0a9b2c5d8e1f4a7b0c3e6f9a2d5b8c1e4f7a0b3c6d9e2f`), `CompanionsConfig.class` (SHA-256 `49fd88aa3b86b679ca1ee859a319b2a76350e6edbfc984287c5e48416fdd8011`), `CompanionsEntities.class` (SHA-256 `29270876b436b61619df43601621d10a73653db0d9d56568038b289412401f1d`). JAR 1.3.9 SHA idêntico ao catálogo **para a identidade**; os valores auxiliares são `BYTECODE-CAUSALITY` e exigem QA com KnightLib 2.0.1 no runtime integrado.

### Matriz por eixo

| Eixo | Comportamento observado no bytecode 1.3.9 | Mutabilidade por RPG |
|---|---|---|
| Ingresso | `BlackHoleBook.use` (descriptor `(Lnet/minecraft/world/InteractionHand;Lnet/minecraft/world/entity/player/Player;)Lnet/minecraft/world/InteractionResult;`) server-only, cria `BLACK_HOLE_PROJECTILE` via `CompanionsEntities.BLACK_HOLE_PROJECTILE.get()`, posição olho + **0.5 bloco** no olhar (`getEyePosition().add(look.x * 0.5, look.y * 0.5, look.z * 0.5)`), owner player, `shootFromRotation(..., 0.8f, 0.0f)`. Aplica cooldown via `AbstractMagicBook.addCooldown` mesmo quando factory retorna `null`. | `SEM_HOOK_SEGURO` para alterações de spawn/velocidade, que requerem ABI e autorização do provider. |
| Movimento / tempo | Projectile (`BlackHoleProjectile`) inicia com `GRAVITY=0.03f`, amortecimento da velocidade **0.99** por tick; trava em colisão de bloco, contato com solo (`onGround`) ou `tickCount >= 20`. Depois mantém velocidade zero e continua atração. `baseLifetime()` retorna **100 ticks** (override), sujeito ao settlement herdado de KnightLib `AbstractProjectile`. | `SEM_HOOK_SEGURO` para duration, launch speed ou posição de travamento. |
| Área / alvos | Busca `LivingEntity` numa **AABB ampliada** pelo `ATTRACT_RADIUS` (campo estático final `ATTRACT_RADIUS = 12.0f` inicializado de `CompanionsConfig.BLACK_HOLE_ATTRACT_RADIUS`); default **12 blocos**. Exclusão por `Util.areEntitiesLinked` (mesmo owner-chain/equipe). Não há teste explícito de LOS ou claims nesse método. A busca AABB é ampla, mas o cálculo de força zera para distância maior/igual ao raio. | `CONFIG_NATIVE` do raio global; `SEM_HOOK_SEGURO` para ampliar por caster ou modificar política de facção. |
| Força / periodicidade | A cada tick de atração, calcula `linear = max(0, (R - dist) / R)`, velocidade desejada `normalize(toCenter) × linear² × BLACK_HOLE_ATTRACTION_SPEED` (default **1.45** de `CompanionsConfig.BLACK_HOLE_ATTRACTION_SPEED`), e interpola velocidade da entidade com fator **0.15**. O source executa essa rotina também sem um guard server-only dentro de `attractNearbyEntities`; authority de física/client precisa prova. | `CONFIG_NATIVE` para velocidade global; nenhum seam per-player validado. |
| Dano/tipo/status | No método desta classe, atração altera movimento; **não há chamada `hurt` direta**. Pode haver consequências ambientais não verificadas, mas não se deve calcular XP/Mastery por dano imaginado de Black Hole. | `N/A` para damage multiplier direto desse efeito; dano indireto em gameplay é `NÃO_VERIFICADO`. |
| Cooldown/custos | Default `BLACK_HOLE_COOLDOWN=160 ticks` (`CompanionsConfig.BLACK_HOLE_COOLDOWN`). Aplicação com redução por **número de peças Mage** × `MAGE_SET_COOLDOWN_REDUCTION=0.15` por peça (`Util.getMageArmorCount(player)`). Nenhuma cobrança explícita de mana no `use` examinado. | `CONFIG_NATIVE` global; sem substituição ou cobrança paralela de recursos. |
| Config/lifecycle | `ATTRACT_RADIUS` e `BLACK_HOLE_ATTRACTION_SPEED` são **static final** inicializados a partir da config na inicialização da classe (`<clinit>`); não afirmar que reload de config atualiza o raio de entidades/classes já carregadas. `tickCount` sincronizado começa em 0 e `getTickCount()` é distinto de `Entity.tickCount`; seu avanço deve ser comprovado no lifecycle completo. | `NÃO_VERIFICADO` hot reload, persistência, client parity e owner. |

### Âncoras de bytecode (SHA-exato)

- `BlackHoleBook.use`: bytecode offset 0–87 (invokespecial `AbstractMagicBook.addCooldown`, invokestatic `CompanionsEntities.BLACK_HOLE_PROJECTILE.get`, new `BlackHoleProjectile`, invokespecial `BlackHoleProjectile.<init>`, invokevirtual `shootFromRotation`, invokevirtual `level.addFreshEntity`)
- `BlackHoleProjectile.tick`: offset 0–156 (gravidade, amortecimento 0.99, travamento, atração)
- `BlackHoleProjectile.attractNearbyEntities`: offset 0–98 (AABB inflate `ATTRACT_RADIUS`, filtro `Util.areEntitiesLinked`, força `linear² × speed × 0.15`)
- `CompanionsConfig.BLACK_HOLE_COOLDOWN`: field `I` = 160 (constant pool #741)
- `CompanionsConfig.BLACK_HOLE_ATTRACT_RADIUS`: field `F` = 12.0f (constant pool #713)
- `CompanionsConfig.BLACK_HOLE_ATTRACTION_SPEED`: field `F` = 1.45f (constant pool #725)
- `CompanionsConfig.MAGE_SET_COOLDOWN_REDUCTION`: field `F` = 0.15f (constant pool #879)
- `CompanionsEntities.BLACK_HOLE_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #24)
- `AbstractMagicBook.addCooldown`: descriptor `(Lnet/minecraft/world/item/ItemStack;I)V`, aplica redução por armor pieces

### Riscos de gameplay

a busca por alvos é executada repetidamente no tick e tem potencial de custo proporcional às entidades no cubo; cap, limites negativos, owner e dimensão precisam teste. Verificar servidor dedicado, client, PvP, claims, choque com outros sistemas de movimento, estados de time counter, recast e unload; simulação de atração não é prova de dano. **+0 identidades; adapters RPG não implementados.**
Prior static identity dossier (1.3.4, same 9 IDs): ../EXACT-BINARY-MAGIC-BOOKS-1.3.4.md.
