# Lord Pumpkinhead's Lamp — Summon Lord's Felsteed

- Provider: **Born in Chaos** (`born_in_chaos_v1`)
- Version: `1.7.6`
- Exact physical/publisher SHA-1: `73704f38ac368c03716f9cc8f537470d3b352fa2`
- Owner: `born_in_chaos_v1:lord_pumpkinheads_lamp`
- Trigger: use on a block with filled lamp state
- State: `COUNTED_EXACT`

## Semantic identity

Summons provider `RIDING_LORDS_FELSTEED` and settles lamp/Magic Depletion state.

## Exact acquisition

Exact provider recipe plus Lord Pumpkinhead-head loot.

## Boundary

This is distinct from ordinary Fel Lamp because the owner and summoned provider entity are distinct; refill/capture is preparation.

Born in Chaos remains authority for item availability, Magic Depletion, summoned entities/effects, cooldowns, durability/consumption and settlement. Black Arcana catalogs the identity and must not replay provider behavior.

Source: `../EXACT-1.7.6-ARTIFACT-ACTION-AUDIT.md`.

## Auditoria bytecode SHA-exata (29/11/2026)

Artefato `born_in_chaos_[Neoforge]_1.21.1_1.7.6.jar`, 11842184 bytes, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Comandos: `javap -classpath '<JAR>' -p -c -constants net.mcreator.borninchaosv.item.LordPumpkinheadsLampItem`, `...procedures.LordPumpkinheadsLampclicProcedure` e `...procedures.RidinglordsfelsteedclickProcedure`. Para `born_in_chaos_v1:lord_pumpkinheads_lamp` o bytecode SHA-exato prova:

- **Ativação:** `LordPumpkinheadsLampItem.useOn(UseOnContext)` → `super.useOn` → `LordPumpkinheadsLampclicProcedure.execute(level,x,y,z,player)`, mesmo descritor `(Lnet/minecraft/world/level/LevelAccessor;DDDLnet/minecraft/world/entity/Entity;)V`. Item `EPIC`, `fireResistant`.
- **Prova de padrão compartilhado:** os despejos `javap -p -c -constants` de `FelLampPriShchielchkiePravoiKnopkoiMyshiNaBlokieProcedure` e `LordPumpkinheadsLampclicProcedure` têm **249 linhas cada** e são idênticos após normalizar os tokens de proprietário (`FEL_LAMP`/`LORD_PUMPKINHEADS_LAMP`, `EMPTY_FEL_LAMP`/`LORD_PUMPKINHEADS_EMPTY_LAMP`, `RIDING_FELSTEED`/`RIDING_LORDS_FELSTEED` e nome da classe). A lógica é a mesma; identidade e entidade invocada são distintas — portanto duas fichas e duas raízes `COUNTED_EXACT`.
- **Contrato:** mesmos gates (mão principal `== LORD_PUMPKINHEADS_LAMP`, sem `MAGIC_DEPLETION`, `y+1`/`y+2` não oclusivos), mesmo custo/troca por `LORD_PUMPKINHEADS_EMPTY_LAMP`, mesmas partículas (`SMOKE` 10 + `ANIM_FIRE` 12, spread `0.3`, speed `0.1`), mesmo som (`entity.skeleton_horse.ambient`, NEUTRAL, `1.3f/0.8f`) e cooldown **30** no item vazio, com summon de `RIDING_LORDS_FELSTEED` em `(x+0.5,y+1,z+0.5)` via `MOB_SUMMONED`.
- **Correção semântica (+0):** a lamparina cheia não aplica `MAGIC_DEPLETION`. `RidinglordsfelsteedclickProcedure` espelha a captura/recarga da raiz ordinária com `LORD_PUMPKINHEADS_EMPTY_LAMP`/`LORD_PUMPKINHEADS_LAMP`: ramo com `ETHEREAL_SPIRIT` e sem `MOVEMENT_SPEED` (cooldown 20, `MOVEMENT_SPEED` 2400 ticks amp 2, som `entity.horse.eat` `0.6f/0.8f`); ramo com lamparina vazia e shift (descarta entidade, repõe a lamparina cheia, cooldown 30, `MAGIC_DEPLETION` 30 ticks amp 0, 10 `SMOKE`). Captura/recarga é preparação de estado da mesma raiz, não segunda identidade.

São operandos literais do JAR 1.7.6, não valores medidos em jogo; o valor efetivo depende de loot/config carregados e do runtime do provider. Limites inalterados: `physical_qa=NOT_TESTED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`. Nenhum hook, runtime ou QA físico homologado. [Dossiê SHA-exato compartilhado](../EXACT-1.7.6-BYTECODE-INVOCATION-SUMMON-CONTRACTS.md).
