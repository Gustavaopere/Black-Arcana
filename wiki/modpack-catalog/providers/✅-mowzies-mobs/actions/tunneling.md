# Tunneling

- Provider: **Mowzie's Mobs** (`mowziesmobs`)
- Version: `1.8.2`
- Provider ability id: `tunneling`
- Classificação: **Geomancy player power**
- Provider surface: Earthrend Gauntlet
- State: `COUNTED_EXACT`

## Identidade semântica

Ação Geomancy registrada no `PLAYER_ABILITIES` exato. Sua identidade existe no artefato atual e a disponibilidade implantada está habilitada pela configuração provider-native efetiva (`enable_tunneling = true`).

## Reachability

O exact `TunnelingAbility.canUse()` lê `ConfigHandler$EarthrendGauntlet.enableTunneling`. O valor efetivo implantado foi coletado e confirmado: `true` (CONFIRMED em `mowziesmobs-common.toml`), decidindo strict em vez de deployed-disabled. Source/default não é substituto; o valor coletado é o que vale.

## Evidence boundary

A ficha registra somente identidade, causalidade, deduplicação e reachability já sustentadas pelo catálogo canônico. Fórmulas, dano, duração, cooldown/durabilidade, animação, networking e demais detalhes finos não são inferidos.

Source: `../PLAYER-MAGIC-INVENTORY.md`.
