# Obsidilith Summoning

- Provider: **Bosses of Mass Destruction** (`bosses_of_mass_destruction`)
- Version: `1.3.3`
- Exact physical/publisher SHA-1: `446ff63afb858ad49149d24b72541739de83d38d`
- Trigger item: vanilla Eye of Ender
- Provider target: Obsidian Altar / `obsidilith_end_frame`
- Semantic type: deliberate boss-summoning ritual/action
- State: `COUNTED_EXACT`

## Identity and trigger

The exact installed artifact provides an Ender Eye interaction path through the provider's Obsidilith summon block/mixin surface. Using an Eye of Ender on the provider summon frame is the deliberate player action root.

The vanilla Eye remains the input object; BOMD owns the target frame, summon scheduling and resulting boss lifecycle.

## Server settlement

Exact-artifact inspection closes the following provider settlement:

- Eye of Ender is consumed server-side;
- the provider schedules the summon event;
- the summon frame is removed/replaced through provider logic;
- an Obsidilith entity is created and added by the provider.

Scheduler phases, particles, sounds, runes and downstream boss AI are consequences of this same root, not separate semantic identities.

## Reachability

The exact artifact packages Obsidilith arena/worldgen resources. No exact 1.3.3 provider config field was found that disables this summon action.

This is sufficient for the catalog's exact-current action/reachability classification.

## Evidence boundary

The exact physical JAR equals the audited publisher artifact. This card records the action identity, trigger, provider-owned settlement and reachability proven by the exact-artifact audit; it does not infer unstated timing, arena-generation probability or combat behavior.

Source: `../EXACT-1.3.3-ARTIFACT-AUDIT.md`.

## Auditoria SHA-exata (2026-11-29)

- **Evidência:** [dossiê de contratos nível 2](../EXACT-1.3.3-BYTECODE-ACTION-CONTRACTS.md), `javap -p -c -s` no JAR SHA-1 `446ff63afb858ad49149d24b72541739de83d38d`. A ficha fina acima resume o contrato; operandos literais e offsets estão no dossiê.
- **Classe/wiring:** `bosses_of_mass_destruction.mixins.json` registra `EnderEyeUseMixin` (common, `minVersion 0.8`, `JAVA_17`, `required true`, `defaultRequire 1`); `onEyeUsed(UseOnContext, CallbackInfoReturnable)` → `ObsidilithSummonBlock.onEnderEyeUsed`, que exige bloco `OBSIDILITH_SUMMON_BLOCK` com `HAS_EYE=false` (offsets 17-50) e retorna sem alteração fora isso (offset 149). Pacote dos helpers de spawn: `...entity.spawn` (não `entity.util`).
- **Dano/feitos:** cliente retorna `InteractionResult.SUCCESS` e agenda só partículas (`TimedEvent(...,0,80)`); servidor escreve `HAS_EYE=true`, `setBlock(...,2)`, `itemStack.shrink(1)`, `levelEvent(1503,pos,0)` e retorna `PASS` (offsets 82-146). `addSummonEntityEvent` usa `TimedEvent(...,100)`; a lambda troca o frame por `AIR`, cria `BMDEntities.OBSIDILITH`, posiciona em `pos+(0.5,0,0.5)` e chama `addFreshEntity` (offsets 139-173).
- **Custo/limite:** um Eye of Ender por invocação (`shrink(1)` no servidor); nenhum campo de config exato 1.3.3 desliga esta ativação. Contrato estático certificado; nenhum hook mutador, dano/efeito aceito em servidor, QA físico ou homologação integral. `NO_MUTATION` mantido.
