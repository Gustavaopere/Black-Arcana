# Ressonância de pool cheio

**Estado 3.4.5:** ✅ contrato técnico estático certificado no JAR SHA-exato. Master ligado por default; parâmetros concretos lidos no bytecode.

## Contrato técnico estático — 3.4.5

1. **Identidade e proveniência:** raiz `com.otectus.arsnspells.augmentation.ResonanceManager`, estado `ResonanceState`, eventos `events.ResonanceEvents`, sincronização `network.ResonanceSyncPayload`. Provider `ars_n_spells` 3.4.5, SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`. Evidência: [EXACT-BINARY-3.4.5.md](../EXACT-BINARY-3.4.5.md), seção 4.

2. **Ativação, causalidade e condições:** `enable_resonance_system` default `true` (javap 950–953); `enable_ars_resonance` e `enable_irons_resonance` default `true` (javap 1210–1220). `computeResonance(Player)` recalcula a partir do pool; `resonance_threshold` default `0.95` é o gate de fração de mana — `0.0` deixa o gate aberto. `resonance_duration` default `100` ticks mantém o bônus após o pool cair abaixo do limiar; resolução/compute ocorre em intervalo declarado de 40 ticks. `clear`, `clearAll` e `cleanupOfflinePlayers` removem estado.

3. **Efeitos primários e secundários:** bônus de poder/dano escalonado com o quão cheio está o pool, aplicado a ambas as families quando `enable_ars_resonance`/`enable_irons_resonance` permitem. `getResonance`, `getArsResonance`, `getIronsResonance` e `cachedResonance` expõem o valor; `setClientResonance(float)` atualiza apresentação. O bônus é calculado pelo provider — Black Arcana não concede dano extra em paralelo.

4. **Parâmetros e fórmulas exatos:** `resonance_strength` default `1.0`, faixa `0..10` (javap 1224–1229) — multiplicador global. `resonance_threshold` default `0.95`, faixa `0..1` (javap 1254–1259). `resonance_duration` default `100` ticks, faixa `0..1200` (javap 1296–1301). `max_damage_multiplier` default `5.0`, faixa `1..100` (javap 1305–1309). O bônus real é limitado por esses valores; a fórmula interna de cache não foi estendida além da callsite `computeResonance`.

5. **Grafo técnico e consumidores:** `ResonanceManager.computeResonance` (javap 0–204) é chamado por `events.ResonanceEvents.onSpellCast/PreCalc/onSpellDamage` e `commands/ArsNSpellsCommands`; `ResonanceManager.getResonance` (0–56) é consumido por `SpellScalingUtil.getMultiplierForCaster`, `mixin.irons.MixinIronsSpellPowerResonance` e sincronização (`ResonanceSyncPayload`/`events.CapabilityResyncHandler`/`events.StateEvictionHandler`). `events.RegenSynergyHandler` não referencia `ResonanceManager` (confirmado por varredura de referências de classe no JAR 3.4.5) e pertence à raiz `ambient-source-jar-synergy`. Fluxo: cast/dano Ars → `ResonanceEvents` → `ResonanceManager.computeResonance` (lê `IManaBridge`/`ManaPoolRules`) → multiplicador de ressonância usado por `SpellScalingUtil` e `MixinIronsSpellPowerResonance`; `ResonanceSyncPayload.ClientHandler` e `client.ManaBarController` apresentam estado.

6. **Autoria, estado e persistência:** cache por jogador em `ResonanceState`; `cleanupOfflinePlayers(MinecraftServer)` remove jogadores desconectados. Sincronização de cliente é somente leitura/apresentação; persistência de cache entre restart não é reivindicada (`NÃO VERIFICADO`).

7. **Interoperabilidade e design de perks:** threshold, strength, duration e teto de dano são pontos de leitura. Perks futuras devem consultar `getResonance`, não adicionar multiplicador próprio ao dano do host nem confundir ressonância com Corruption/Strain do Black Arcana. `NO_MUTATION`/fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.otectus.arsnspells.augmentation.ResonanceManager` (métodos públicos confirmados); `AnsConfig` 3.4.5 linhas 950–953, 1210–1309; dossiê 3.4.5. Config efetiva, curva exata de escalonamento em jogo e QA `NÃO VERIFICADO`/`NOT_TESTED`.
