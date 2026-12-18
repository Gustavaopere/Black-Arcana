# Stone Spikes Magic Book

**Prova física Java21 (2026-12-17):** ✅ `COUNTED_EXACT` — `companions:book_stone_spikes`, `dev.xylonity.companions.common.item.book.books.StoneSpikesBook` (subclasse real de `AbstractMagicBook`), JAR físico `companions-neoforge-1.21.1-1.3.9.jar` SHA1 `BB37311F222DA6CE53ACA399A5436B486456C63A` / SHA256 `5E2FA39F0CB580F9AACED405377D877E11CB459571C51A57D1F467DC5E333EC6` (7204213 bytes), modId `companions`, version `1.3.9`. Item mágico provider-native, não spell Iron's. Cooldown, cast e aquisição anclados ao bytecode 1.3.9; +0 identidade nova vs. 1.3.4.

- Provider: **Companions!** (`companions`)
- Version: `1.3.9`
- Registry id: `companions:book_stone_spikes`
- Concrete class: `dev.xylonity.companions.common.item.book.books.StoneSpikesBook`
- Semantic type: **provider-owned Magic Book action**
- Semantic state: `COUNTED_EXACT` (**identidade estática somente**)
- Strict contribution: `1`
- Source-default cooldown: **140 ticks** (`CompanionsConfig.STONE_SPIKES_COOLDOWN`)
- Source-level survival acquisition: **End Minion + End Coin random reward**

## Action surface

creates a forward ground-spike pattern with a central row and two angled side rows.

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

## Engenharia causal para perks — Stone Spikes (bytecode 1.3.9, 17/12/2026)

**Estado:** `BYTECODE-CAUSALITY` no JAR físico 1.3.9, sem prova de paridade de corpos de método com JAR físico ou comportamento em jogo. O catálogo permanece uma única identidade `companions:book_stone_spikes`.

### Matriz por eixo

| Eixo | Fatos verificáveis no bytecode 1.3.9 | Mutabilidade RPG |
|---|---|---|
| Geometria/spawn | `StoneSpikesBook.use` (descriptor `(Lnet/minecraft/world/InteractionHand;Lnet/minecraft/world/entity/player/Player;)Lnet/minecraft/world/InteractionResult;`) gera **três fileiras**: uma frontal com **10** candidatos (`for i in 0..9`), duas laterais rotacionadas **±30°** (`Mth.cos(yaw ± 30°)`, `Mth.sin(yaw ± 30°)`) com **3** cada (**16 tentativas de spawn**, sujeito à factory `CompanionsEntities.STONE_SPIKE_PROJECTILE.get()`). Espaçamento por fileira de **1.5 blocos** a partir de 1.5 (`baseOffset + i * 1.5`). Não é um cone AOE nativo nem 16 spells independentes. | `SEM_HOOK_SEGURO` para contagem, ângulo, comprimento ou largura. |
| Temporalidade | Primeira espícula de cada fileira é criada imediatamente (`spawnSpike(..., 0)`); demais programadas com `TickScheduler.scheduleServer(level, ..., i * 2)` quando `level instanceof ServerLevel` (delay 2, 4, 6... ticks por fileira). A criação e agendamento no método de livro **não estão sob guard server-only**, só o cooldown está; precisa diferenciar duplicação cliente/servidor e semântica KnightLib `TickScheduler`. | `NÃO_VERIFICADO` listener confiável por cast; nunca contar cada spawn como novo cast. |
| Local do solo/custo | `findSpikeH` (descriptor `(Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/level/Level;F)I`) varre blocos verticalmente desde o Y inicial (`startY`) até max/min build height (ordem depende de pitch: `pitch < 0` → up, else down), procurando primeiro collision shape não-vazio (`level.getBlockState(pos).getCollisionShape(level, pos).isEmpty() == false`), ou utiliza Y original caso não encontre. **Até 16 scans verticais** por cast; limites de chunk/claims/solidez precisam QA. | `SEM_HOOK_SEGURO` para expor range vertical/perf sem alterar algoritmo provider-native. |
| Área de acerto | Cada `StoneSpikeProjectile.tick` examina entidades em `getBoundingBox().inflate(0.3, 0.3, 0.3)` e testa owner+linked exclusion (`owner != null && Util.areEntitiesLinked(owner, entity)`). Não confundir aumento da AABB de busca com tamanho físico do projétil. Pode alcançar **várias** entidades por tick e repetir tentativas ao longo de vários ticks. | `SEM_HOOK_SEGURO` para hitbox, target cap e recast. |
| Dano/tipo | `hurt(damageSources().indirectMagic(spike, owner), STONE_SPIKE_DAMAGE)`, default config **4.0** (field `D` = 4.0). Um roll de **25%** (`random.nextFloat() < 0.25`) tenta POISON se não houver efeito (`!entity.hasEffect(MobEffects.POISON)`), por **20..99 ticks** (`20 + random.nextInt(80)`), amplifier 0. No corpo examinado, o roll acontece **sem conferir se `hurt` retornou true**. | `CONFIG_NATIVE` magnitude global; `NÃO_VERIFICADO` para dano/poison por perk; XP deve distinguir proc de dano aceito. |
| Lifetime / lado | `baseLifetime()` retorna **36 ticks** (override: `bipush 36` → `ireturn`). O corpo `tick` invoca lógica de `hurt` e POISON **sem guard server-only local**; partículas em tick 5 usam `level instanceof ServerLevel` e remoção é explícita ao expirar (`discard()`). | `NÃO_VERIFICADO` sides, armor/PvP/claims e custo de loops por segundo. |
| Cooldown | Default `STONE_SPIKES_COOLDOWN=140 ticks` (`CompanionsConfig.STONE_SPIKES_COOLDOWN`); desconto default 0.15 por peça da armadura Mage (`MAGE_SET_COOLDOWN_REDUCTION`), não um perk RPG. Sem mana explicitamente cobrada nesse corpo. | `CONFIG_NATIVE` global, hook individual `⛔`. |

### Âncoras de bytecode (SHA-exato)

- `StoneSpikesBook.use`: offset 0–104 (três fileiras: central 10, laterais ±30° 3 cada, espaçamento 1.5, `findSpikeH` vertical scan, primeira imediata, demais `TickScheduler.scheduleServer(..., i*2)`, invokespecial `AbstractMagicBook.addCooldown` **fora** de guard server-only)
- `StoneSpikesBook.findSpikeH`: offset 0–60 (vertical scan build height up/down por pitch, primeiro collision shape não-vazio)
- `StoneSpikeProjectile.tick`: offset 0–72 (AABB inflate 0.3, owner/linked exclusion, hurt `indirectMagic` com `STONE_SPIKE_DAMAGE`, poison roll 25% 20–99 ticks sem checar hurt result)
- `StoneSpikeProjectile.baseLifetime`: override retorna 36 (bipush 36, ireturn)
- `CompanionsConfig.STONE_SPIKES_COOLDOWN`: field `I` = 140 (constant pool #797)
- `CompanionsConfig.STONE_SPIKE_DAMAGE`: field `D` = 4.0 (constant pool #692)
- `CompanionsConfig.MAGE_SET_COOLDOWN_REDUCTION`: field `F` = 0.15f (constant pool #879)
- `CompanionsEntities.STONE_SPIKE_PROJECTILE`: static field `Lnet/minecraft/core/Holder;` (constant pool #64)
- `TickScheduler.scheduleServer`: descriptor `(Lnet/minecraft/server/level/ServerLevel;Ljava/lang/Runnable;I)V`
- `AbstractMagicBook.addCooldown`: descriptor `(Lnet/minecraft/world/item/ItemStack;I)V`

### QA e segurança

testar construção com teto, caverna, bedrock e chunks não carregados; 16 candidatas e scans verticais em servidor lotado; injeção client-server do scheduler; vários alvos/iframes/status; friendly/PvP, world protection e reload. Não presumir WorldEffectPolicy Black Arcana aplicada ao projectile provider-native. **+0 raízes semânticas e adapters.**
Prior static identity dossier (1.3.4, same 9 IDs): ../EXACT-BINARY-MAGIC-BOOKS-1.3.4.md.
