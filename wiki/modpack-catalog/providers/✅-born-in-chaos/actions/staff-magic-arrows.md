# Staff of Magic Arrows — Magic Arrow

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:staff_of_magic_arrows`
- Trigger: direct staff use
- State: `COUNTED_EXACT`

## Semantic identity

Fires the provider Magic Arrow action; Spiritual Dust and Nightmare-set state modify the same action.

## Exact acquisition

Exact Bonescaller/Supreme Bonescaller loot plus provider recipe.

## Boundary

Projectile lifecycle and modifier state do not mint additional identities.

Born in Chaos remains authority for item availability, Magic Depletion, projectiles/entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê de contratos de utilitários](../EXACT-1.7.6-BYTECODE-INVOCATION-UTILITY-CONTRACTS.md), `javap -p -c -constants` no JAR SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`. A ficha fina acima resume o contrato; os operandos literais e offsets estão no dossiê.
- **Classe/wiring:** `StaffOfMagicArrowsAItem.use` → `StaffofMagicArrowsPriIspolzovaniiStrielkovoghoPriedmietaProcedure.execute`; `durability=150`, `fireResistant`, `Rarity.COMMON`, `ATTACK_DAMAGE +3.0`, `ATTACK_SPEED -2.4`, `GeoItem`.
- **Custo e tiro:** com `SPIRITUAL_DUST` no inventário, remove 1 fora de `CREATIVE` e dispara dano base `3.0f`; sem dust, `1.8f`. Ambos usam knockback `1`, piercing `5`, velocidade `5.0`, origem `eyeY-0.1`, som `magic_staff_shoot` `0.6/1.0` e partículas `RITUAL` 5. Animação `geckoAnim=shot_right/shot_left` e `hurtAndBreak(1)`.
- **Modificador e cooldown:** conjunto completo Nightmare (`HEAD`, `LEGS`, `CHEST`, `FEET`) → `25` ticks; caso contrário `40`, em `STAFF_OF_MAGIC_ARROWS`. `MAGICHIT` no acerto e `MAGICTRAIL` por tick são consumidores do mesmo projétil.
- **Limite:** contrato estático certificado; nenhum `MAGIC_DEPLETION`, hook mutador, resultado em servidor ou QA físico homologado. `NO_MUTATION` mantido.
