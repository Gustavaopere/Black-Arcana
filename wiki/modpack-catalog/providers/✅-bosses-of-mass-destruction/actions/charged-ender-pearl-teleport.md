# Charged Ender Pearl Teleport

- Provider: **Bosses of Mass Destruction** (`bosses_of_mass_destruction`)
- Version: `1.3.3`
- Exact physical/publisher SHA-1: `446ff63afb858ad49149d24b72541739de83d38d`
- Owner item: **Charged Ender Pearl**
- Semantic type: deliberate supernatural projectile teleport action
- State: `CONDITIONAL`

## Identity and trigger

Deliberate use of Charged Ender Pearl launches the provider's Charged Ender Pearl entity. The semantic root is the player-invoked teleport action; projectile flight and impact handling are its settlement path.

## Exact impact settlement

On collision, exact-artifact inspection closes provider behavior that:

- teleports the owner to the impact point;
- resets fall distance;
- applies Resistance;
- applies Slow Falling;
- applies nearby knockback;
- synchronizes impact effects;
- discards the projectile.

Those effects remain one causal action identity.

## Exact recipe

The exact shapeless recipe requires:

- Void Thorn;
- vanilla Ender Pearl;
- Ancient Anima.

Exact provider data supplies Ancient Anima through Night Lich entity loot.

## Reachability gate

Normal Ancient Anima acquisition depends on the Night Lich path. That path's normal Soul Star production is gated by deployed `lichConfig.summonMechanic.isEnabled`, whose effective value is not captured.

Therefore the Charged Ender Pearl action inherits that unresolved normal-acquisition gate.

## Disposition

- exact action identity: closed;
- exact impact settlement: closed;
- exact recipe: closed;
- current normal reachability: conditional through the Lich/Ancient Anima chain;
- strict state: `CONDITIONAL`.

## Evidence boundary

No additional root is created by Resistance, Slow Falling, knockback, impact VFX or projectile lifecycle.

Source: `../EXACT-1.3.3-ARTIFACT-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê de contratos nível 2](../EXACT-1.3.3-BYTECODE-ACTION-CONTRACTS.md), `javap -p -c -s` no JAR SHA-1 `446ff63afb858ad49149d24b72541739de83d38d`. A ficha fina acima resume o contrato; operandos literais e offsets estão no dossiê.
- **Classe/wiring:** `ChargedEnderPearlItem.use` toca `ENDER_PEARL_THROW/NEUTRAL` (`0.5f`, pitch `0.4f+random*0.4f+0.8f`), aplica cooldown `180` e, fora do cliente, cria `ChargedEnderPearlEntity` com `shootFromRotation(player,xRot,yRot,0.0f,1.5f,1.0f)` + `addFreshEntity` (offsets 17-135). `onHitEntity` aplica `hurt(thrown(owner,this),0.0F)` — dano literal zero (offsets 5-28).
- **Dano/feitos:** `serverCollision` (só `!isClientSide && !isRemoved()`) chama `teleportEntity(owner)`, `applyMobEffects(owner)`, envia `ChargedEnderPearlS2CPacket`, toca `CHARGED_ENDER_PEARL` e `discard()` (offsets 28-78). `teleportEntity` exige `ServerPlayer` com `connection.isAcceptingMessages()`, mesmo level e `!isSleeping()`, `dismountTo`/`teleportTo` + `resetFallDistance()` (offsets 86-139). `applyMobEffects`: `DAMAGE_RESISTANCE` `120t/amp 1` e `SLOW_FALLING` `20t/amp 0`, depois `knockback(0.4000000059604645d,dx,dz)` em AABB inflada `6.0/6.0/6.0` (offsets 146-220).
- **Custo/limite:** cooldown `180` ticks por uso; `Ancient Anima` ×2 vem de `loot_table/entities/lich.json`, cuja cadeia depende do gate `isEnabled` não capturado — raiz herda `CONDITIONAL` com `+0` estrito. Nenhum hook mutador, teleporte/efeito aceito, QA físico ou homologação integral. `NO_MUTATION` mantido.
