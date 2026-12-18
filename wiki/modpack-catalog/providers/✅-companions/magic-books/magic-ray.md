# Magic Ray Magic Book

**Prova física Java21 (2026-12-17):** ✅ `COUNTED_EXACT` — `companions:book_magic_ray`, `dev.xylonity.companions.common.item.book.books.MagicRayBook` (subclasse real de `AbstractMagicBook`), JAR físico `companions-neoforge-1.21.1-1.3.9.jar` SHA1 `BB37311F222DA6CE53ACA399A5436B486456C63A` / SHA256 `5E2FA39F0CB580F9AACED405377D877E11CB459571C51A57D1F467DC5E333EC6` (7204213 bytes), modId `companions`, version `1.3.9`. Item mágico provider-native, não spell Iron's. Cooldown, cast e aquisição anclados ao bytecode 1.3.9; +0 identidade nova vs. 1.3.4.

- Provider: **Companions!** (`companions`)
- Version: `1.3.9`
- Registry id: `companions:book_magic_ray`
- Concrete class: `dev.xylonity.companions.common.item.book.books.MagicRayBook`
- Semantic type: **provider-owned Magic Book action**
- Semantic state: `COUNTED_EXACT` (**identidade estática somente**)
- Strict contribution: `1`
- Source-default cooldown: **200 ticks** (`CompanionsConfig.MAGIC_RAY_COOLDOWN`)
- Source-level survival acquisition: **provider injection into vanilla chest-table loot**

## Action surface

builds a provider magic ray from successive ray pieces along the look direction until the configured/source-bounded path is exhausted or blocked.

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

## Engenharia causal para perks — Magic Ray (bytecode 1.3.9, 17/12/2026)

**Escopo da prova:** leitura do bytecode do JAR físico 1.3.9; SHA exato do JAR físico prova apenas a identidade registral descrita acima. **BYTECODE-CAUSALITY**, não equivalência binária dos efeitos, runtime, adapter RPG ou QA. Host KnightLib 2.0.1 é uma dependência real cuja semântica de scheduler/lifetime não foi homologada neste dossiê.

### Matriz por eixo

| Eixo | Comportamento observável no bytecode 1.3.9 | Mutabilidade externa |
|---|---|---|
| Ingresso / cast | `MagicRayBook.use` (descriptor `(Lnet/minecraft/world/InteractionHand;Lnet/minecraft/world/entity/player/Player;)Lnet/minecraft/world/InteractionResult;`) executa ramo server-only (`!level.isClientSide()`); gera todos os segmentos na mesma ação do livro e depois aplica cooldown via `AbstractMagicBook.addCooldown`. `AbstractMagicBook.use` herda swing e som, sem etapa de mana exposta no corpo examinado. | `SEM_HOOK_SEGURO` para modificar o cast por perk; nenhuma API de cast própria comprovada. |
| Alcance / targeting | Vetor do olhar (`player.getLookAngle()`), origem no olho + 1 bloco (`eyePosition.add(look.x, look.y, look.z)`); loop `i < 30`, incremento de distância de **1 bloco por iteração**: **até 30 posições amostradas**, não raio esférico nem 30 hits garantidos. Interrompe depois de criar um segmento também na primeira posição de bloco **não passável**, onde `level.getBlockState(pos).getCollisionShape(level, pos).isEmpty()` é falso. | Alcance de feixe constante no corpo; `SEM_HOOK_SEGURO` para multiplicar por perks. |
| Número / atraso | Primeiro segmento cria `MagicRayCircleProjectile` via `CompanionsEntities.MAGIC_RAY_CIRCLE_PROJECTILE.get()` imediatamente; os demais criam `MagicRayPieceProjectile` via `CompanionsEntities.MAGIC_RAY_PIECE_PROJECTILE.get()`, todos com `TickScheduler.scheduleServer(level, ..., 3)` quando há `ServerLevel` (`level instanceof ServerLevel`). **Um mesmo atraso de 3 ticks**, não espaçamento progressivo de 3 ticks por segmento. | `SEM_HOOK_SEGURO` para multiplicar segmentos, delay ou converter alvo único em AOE. |
| Área / hitbox | Cada segmento (`MagicRayPieceProjectile.tick`) examina `LivingEntity` em AABB da entidade ampliada em **0.75 bloco** (`entity.getBoundingBox().inflate(0.75)`) e seleciona **somente o primeiro** elemento da lista a cada tick (`entities.stream().findFirst()`). AABB física-base, bounding boxes reais e ordenação da consulta dependem do runtime, não da escala visual. | Não há raio central configurável no livro; `SEM_HOOK_SEGURO` para largura/targets por segmento. |
| Dano / tipo / periodicidade | Por tick de cada `MagicRayPieceProjectile` server-side (`!level.isClientSide()`), chama `hurt(damageSources().indirectMagic(segment, owner), MAGIC_PIECE_DAMAGE)` para o primeiro alvo elegível. Default `MAGIC_PIECE_DAMAGE=5.5` (field `D` = 5.5, config declarada range [1,1000]); **tentativa de dano ≠ dano aceito** por invulnerability/eventos. `MagicRayCircleProjectile` herda o mesmo tick de colisão. | `CONFIG_NATIVE` para o valor global de dano; `NÃO_VERIFICADO` para hook de valor por jogador; tipo `indirectMagic` não é conversão elemental livre. |
| Lifetime / efeito persistente | `MagicRayPieceProjectile.baseLifetime()` retorna **18 ticks** (override); `MagicRayCircleProjectile.baseLifetime()` retorna **22 ticks** (override). O descarte efetivo pertence à classe `KnightLib AbstractProjectile`, não inspecionada nesta prova; números são overrides source, não tempo físico cronometrado. | `SEM_HOOK_SEGURO` para tempo por perk. |
| Cooldown / custos | Default `MAGIC_RAY_COOLDOWN=200 ticks` (`CompanionsConfig.MAGIC_RAY_COOLDOWN`). `addCooldown(this, (int)(base * (1 - pieces * MAGE_SET_COOLDOWN_REDUCTION)))`; helper `Util.getMageArmorCount(player)` **retorna contagem de peças** (0–4); default redução **0.15 por peça**. Sem leitura de mana/XP no método de livro. | `CONFIG_NATIVE` apenas valores globais; `SEM_HOOK_SEGURO` para benefício individual via RPG. |

### Âncoras de bytecode (SHA-exato)

- `MagicRayBook.use`: offset 0–112 (guard `!level.isClientSide`, loop i<30, eye+look, block collision check, primeiro segmento `MAGIC_RAY_CIRCLE_PROJECTILE`, demais `MAGIC_RAY_PIECE_PROJECTILE`, `TickScheduler.scheduleServer(..., 3)`, invokespecial `AbstractMagicBook.addCooldown`)
- `MagicRayPieceProjectile.tick`: offset 0–80 (guard `!level.isClientSide`, AABB inflate 0.75, findFirst, hurt `indirectMagic` com `MAGIC_PIECE_DAMAGE`)
- `MagicRayPieceProjectile.baseLifetime`: override retorna 18 (bipush 18, ireturn)
- `MagicRayCircleProjectile.baseLifetime`: override retorna 22 (bipush 22, ireturn)
- `CompanionsConfig.MAGIC_RAY_COOLDOWN`: field `I` = 200 (constant pool #790)
- `CompanionsConfig.MAGIC_PIECE_DAMAGE`: field `D` = 5.5 (constant pool #678)
- `CompanionsConfig.MAGE_SET_COOLDOWN_REDUCTION`: field `F` = 0.15f (constant pool #879)
- `CompanionsEntities.MAGIC_RAY_CIRCLE_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #52)
- `CompanionsEntities.MAGIC_RAY_PIECE_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #56)
- `Util.getMageArmorCount`: descriptor `(Lnet/minecraft/world/entity/player/Player;)I` retorna contagem 0–4
- `AbstractMagicBook.addCooldown`: descriptor `(Lnet/minecraft/world/item/ItemStack;I)V`

### Riscos e aceitação

segmentos podem tentar `hurt` repetidamente em ticks sucessivos; procs/Mastery devem depender de resultado efetivamente aplicado e deduplicar por **identidade causal da conjuração**, ainda não demonstrada no provider. Testar paredão logo à frente (o source ainda gera o segmento bloqueado), vários alvos, i-frames, cancellation, owner offline, recasts, scheduler e permanência ao descarregar chunk; não declarar 30 acertos nem cooldown do Soul Mage idêntico ao jogador sem testar. **+0 novas magias, +0 adapters.**
Prior static identity dossier (1.3.4, same 9 IDs): ../EXACT-BINARY-MAGIC-BOOKS-1.3.4.md.
