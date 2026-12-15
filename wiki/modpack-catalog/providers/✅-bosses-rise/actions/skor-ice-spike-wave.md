# Skor Gauntlet — Ice Spike Wave

- Estado: `COUNTED_EXACT` / contrato estático nível 2 (SHA-exato).

## 1) Identidade e proveniência
- Provider: **Bosses'Rise** (`block_factorys_bosses`), modId `block_factorys_bosses`, versão `2.1.2`, MC 1.21.1 / NeoForge javafml [4,).
- JAR: `block_factorys_bosses-2.1.2-neo-1.21.1.jar` (23.943.105 bytes). SHA-1 `249a5f2ba43fd341d4a2831691c154d92aa5a12d`; SHA-256 `9e230bd509e7aeb3af4c08125db0340734c0179d83483649a16e45c0ea085e8c`.
- Owner item: `block_factorys_bosses:ice_gauntlet` (`net.unusual.block_factorys_bosses.item.IceGauntletItem extends ShieldItem`).
- Tipo: ação ativa carregada (hold/release) de item player-owned; settlement por rotina do provider (`GauntletAttachment.iceWave`).
- Descrição funcional (interpretação técnica): ao usar a manopla agachado, o release dispara uma onda de estacas de gelo no ponto de bloco mirando.
- Recursos/registries: loot `data/block_factorys_bosses/loot_table/entities/yeti.json`; classes `IceGauntletItem`, `GauntletAttachment`, `IceGauntletMessage` (presente no JAR).

## 2) Ativação, causalidade e condições
- Gatilho: `use(Level, Player, InteractionHand)` inicia `PlayerAnimationHandler.fromPlayer(player).startAnimation(player, GauntletAttachment.ATTACK_AND_HOLD)` e delega a `ShieldItem.use(...)`.
- Settlement: `releaseUsing(ItemStack, Level, LivingEntity, int)` só no servidor (`ServerPlayer` + `ServerLevel`).
- Guardas: retorna se `!isSecondaryUseActive()`; retorna se item em cooldown (`ItemCooldowns.isOnCooldown`); retorna se `charge = getUseDuration(stack,living) - remainingUseTicks < 0`.
- Targeting: raycast `Level.clip(new ClipContext(eye, eye+look*range, COLLIDER, NONE, player))`; `range = player.blockInteractionRange() * 1.1`. Se hit type == MISS, retorna.
- Ajuste de pitch: XRot > 85 usa 85; XRot < -85 usa -85 (yaw preservado).
- Ordem: animação `ATTACK_END` (11 ticks) antes do settlement; depois `GauntletAttachment.iceWave(...)`, `addCooldown(this, 80)`, `hurtAndBreak(1, serverPlayer, slot)`.
- Cancelamento: sem secondary use, em cooldown, MISS ou carga negativa não executa onda.

## 3) Efeitos primários e secundários
- Primário: `GauntletAttachment.iceWave(serverPlayer, serverLevel, radius, count, blockHitLocation, lookVec, 10.0f, 1.0f)` cria a onda/estacas de gelo do provider.
- Secundários no item: animação ATTACK_END, cooldown 80 ticks, durabilidade -1.
- Não observado no item (settlement interno do provider): dano/knockback/freeze por estaca e geometria interna de `iceWave` — NÃO VERIFICADO nesta ficha.
- Excluído da raiz: `hurtEnemy` aplica `setTicksFrozen(400)` e partículas SNOWFLAKE (10, spread 0.1) + SNOW_CLOUD (2, spread 0.6, y+1.5) server-side; é proc on-hit separado, não raiz de ação.

## 4) Parâmetros e fórmulas exatos
- `range = blockInteractionRange() * 1.1` (double).
- `radius = min(charge/32.0f + 0.5f, 1.5f) * 12.0f` (float). Mínimo efetivo ~6.0, teto 18.0.
- `count = min(charge, 32)` (int).
- Literais para `iceWave`: `10.0f`, `1.0f`.
- Cooldown: `addCooldown(this, 80)`.
- Durabilidade: `hurtAndBreak(1, LivingEntity, EquipmentSlot)`.
- `getUseDuration` herdado de `ShieldItem` (não sobrescrito localmente) — NÃO VERIFICADO.
- Proc on-hit separado: `setTicksFrozen(400)`.

## 5) Grafo técnico e consumidores
- Classe: `net.unusual.block_factorys_bosses.item.IceGauntletItem`.
- Métodos: `use` (Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder; `releaseUsing` (...I)V; `hurtEnemy` (...)Z; `inventoryTick` (...)V.
- Calls/consumidores: `PlayerAnimationHandler.fromPlayer/startAnimation`, `ShieldItem.use`, `ServerPlayer.isSecondaryUseActive/getCooldowns/getEyePosition/getViewVector/calculateViewVector/getXRot/getViewYRot`, `Level.clip`, `GauntletAttachment.iceWave`, `ItemCooldowns.addCooldown/isOnCooldown`, `ItemStack.hurtAndBreak`.
- Downstream: attachment de onda/estacas, cooldown vanilla, durabilidade, animação.
- Recursos: `entities/yeti.json`.

## 6) Autoria, estado e persistência
- Owner/caster: `ServerPlayer` passado a `iceWave`.
- Estado: cooldown vanilla no player; durabilidade no ItemStack; `inventoryTick` usa `CustomData` (`itemKey`, mapa estático `IS_MINING`, `swing_animtime`) para controle local/cosmético — não é autoridade da ação.
- Rede/sincronização: execução server-side; `IceGauntletMessage` (Vec3+double, client-bound) existe no JAR — papel exato NÃO VERIFICADO além de presença.
- Persistência: sem estado próprio persistente além de NBT/cooldown/durabilidade padrão.

## 7) Interoperabilidade e design de perks
- Superfície observável (não hook): gate secondary-use, cooldown 80, carga->radius/count, range 1.1*blockInteractionRange, literais 10.0f/1.0f, durabilidade 1.
- Pontos de extensão: nenhum hook/API pública de perk verificada; intervenção exigiria mixin no item ou em `GauntletAttachment.iceWave`.
- Riscos: alterar atribuição/alvo afeta autoria de dano; alterar cooldown/durabilidade afeta balanceamento; `iceWave` é compartilhável por outros chamadores (verificar antes).
- Invariante Black Arcana: não replicar onda, não duplicar cooldown/custo, não assumir autoridade do provider.

## 8) Validação e pendências
- Evidência: `javap -classpath block_factorys_bosses-2.1.2-neo-1.21.1.jar -private -c -s net.unusual.block_factorys_bosses.item.IceGauntletItem` (SHA-1 exato). Auditoria de artefato: `../EXACT-2.1.2-ARTIFACT-ACTION-AUDIT.md`.
- Limites: corpo de `GauntletAttachment.iceWave` não extraído; `getUseDuration` herdado NÃO VERIFICADO; papel de `IceGauntletMessage` NÃO VERIFICADO; config efetiva/QA físico não realizados.
- Próximos testes físicos (não executados): carga mínima útil, raio/contagem reais, dano/knockback/freeze das estacas, multiplayer/lag.
