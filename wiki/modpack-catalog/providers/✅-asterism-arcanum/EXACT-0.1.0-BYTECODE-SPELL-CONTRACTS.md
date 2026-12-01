# Asterism Arcanum 0.1.0 — contratos de spells em bytecode SHA-exato

**Escopo:** dossiê de evidência compartilhada para as fichas `astral/*.md`. Valores lidos diretamente do JAR físico `asterismarcanum-1.21.1-0.1.0.jar` (987.245 bytes; SHA-1 `4a25ba80116168ddcc812f71467c0598127e774a`; SHA-256 `191422cf3096a79e158d3262b52ea98fb1abc745847d4eb356548a5a5f58eebc`), idêntico ao autorizado pela modlist #56. Nenhum JAR da instalação foi modificado.

Comando reproduzível (JDK 21):

```powershell
javap -classpath '<JAR>' -p -c -constants com.birdie.asterismarcanum.spells.StarfireSpell
```

Os offsets abaixo são do `javap -c` do artefato exato. Eles comprovam identidade, rarity, escola, nível máximo, cooldown nominal, mana, power e cast time **declarados**. Config efetiva, custo debitado, IA, networking e QA físico permanecem `NÃO VERIFICADO`/`NOT_TESTED`.

| ID `asterismarcanum:` | Classe | Ficha | rarity | nível máx. | cooldown (s) | mana base / por nível | power base / por nível | cast time (ticks) | CastType |
|---|---|---|---|---|---|---|---|---|---|
| `astral_echo` | `AstralEchoSpell` | [astral-echo.md](astral/astral-echo.md) | RARE (offset 23) | 8 (offset 35) | 12.0d (offset 40) | 15 (offset 63) / 5 (offset 69) | 4 (offset 53) / 1 (offset 58) | 0 (offset 74) | INSTANT (offset 0) |
| `astral_gateway` | `AstralGatewaySpell` | [astral-gateway.md](astral/astral-gateway.md) *(CONDITIONAL, fora do recorte)* | LEGENDARY (offset 23) | 1 (offset 35) | 60.0d (offset 39) | 300 (offset 73) / 0 (offset 52) | 0 (offset 57) / 0 (offset 62) | 40 (offset 67) | LONG (offset 0) |
| `brightburst` | `BrightburstSpell` | [brightburst.md](astral/brightburst.md) | RARE (offset 23) | 6 (offset 35) | 20.0d (offset 40) | 25 (offset 73) / 5 (offset 53) | 1 (offset 58) / 1 (offset 63) | 0 (offset 68) | INSTANT (offset 0) |
| `celestial_tether` | `CelestialTetherSpell` | [celestial-tether.md](astral/celestial-tether.md) | UNCOMMON (offset 23) | 8 (offset 35) | 30.0d (offset 40) | 30 (offset 74) / 15 (offset 53) | 5 (offset 59) / 1 (offset 64) | 0 (offset 69) | INSTANT (offset 0) |
| `luminous_beam` | `LuminousBeamSpell` | [luminous-beam.md](astral/luminous-beam.md) | COMMON (offset 23) | 10 (offset 35) | 12.0d (offset 40) | 3 (offset 74) / 1 (offset 53) | 1 (offset 58) / 1 (offset 63) | 100 (offset 68) | CONTINUOUS (offset 0) |
| `piercing_light` | `PiercingLightSpell` | [piercing-light.md](astral/piercing-light.md) | RARE (offset 23) | 10 (offset 35) | 20.0d (offset 40) | 25 (offset 73) / 5 (offset 53) | 1 (offset 58) / 0 (offset 63) | 0 (offset 68) | INSTANT (offset 0) |
| `silvery_barbs` | `SilveryBarbsSpell` | [silvery-barbs.md](astral/silvery-barbs.md) | RARE (offset 23) | 5 (offset 35) | 1.0d (offset 39) | 25 (offset 70) / 5 (offset 50) | 2 (offset 55) / 1 (offset 60) | 0 (offset 65) | INSTANT (offset 0) |
| `star_swarm` | `StarSwarmSpell` | [star-swarm.md](astral/star-swarm.md) | COMMON (offset 23) | 10 (offset 35) | 12.0d (offset 40) | 3 (offset 74) / 1 (offset 53) | 1 (offset 58) / 1 (offset 63) | 100 (offset 68) | CONTINUOUS (offset 0) |
| `starcutter` | `StarcutterSpell` | [starcutter.md](astral/starcutter.md) | UNCOMMON (offset 21) | 8 (offset 33) | 13.0d (offset 38) | 20 (offset 71) / 5 (offset 51) | 1 (offset 56) / 1 (offset 61) | 0 (offset 66) | INSTANT (offset 0) |
| `starfire` | `StarfireSpell` | [starfire.md](astral/starfire.md) | COMMON (offset 23) | 10 (offset 35) | 0.3d (offset 40) | 6 (offset 74) / 2 (offset 53) | 7 (offset 58) / 2 (offset 64) | 0 (offset 69) | INSTANT (offset 0) |
| `summon_lunar_moths` | `SummonLunarMothsSpell` | [summon-lunar-moth.md](astral/summon-lunar-moth.md) | RARE (offset 23) | 1 (offset 35) | 150.0d (offset 39) | 150 (offset 75) / 0 (offset 52) | 20 (offset 57) / 10 (offset 63) | 30 (offset 69) | LONG (offset 0) |

## Namespace e escola

Todas as classes declaram as strings `asterismarcanum` e o ID próprio no `<init>` e chamam `DefaultConfig.setSchoolResource(ASARSchoolRegistry.ASTRAL_RESOURCE)`, confirmando a escola Astral no bytecode. Isso não prova que a config implantada esteja ativa nem que a escola seja aplicada a todo dano.

## Regras de leitura

- `mana` e `power` são **defaults declarados**; o custo debitado depende da config do host Iron's (`baseManaCost + manaCostPerLevel × (nível−1)` multiplicado por `MANA_MULTIPLIER`), não verificado no pack.
- `cooldown` é o valor nominal de `DefaultConfig`; reduções/overrides do host não foram medidos.
- `castTime` em ticks é o campo da classe; `CastType` define a fase de cast.
- Efeitos, targeting, entidades filhas, limites e cleanup já estão descritos nas fichas; este dossiê confirma somente os pontos acima e a identidade binária.

## Resultado

- 11 classes de Spell presentes no JAR exato; 10 `COUNTED_EXACT` (sobrevivência) + Astral Gateway `CONDITIONAL`.
- +0 novas identidades; Trailblaze ausente do registro binário (dossiê anterior).
- `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
