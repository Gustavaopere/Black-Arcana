# Cooldown unificado

**Estado 3.4.3:** ✅ contrato técnico estático certificado no JAR SHA-exato. **Desligado por default** em tres camadas de config.

## Contrato técnico estático — 3.4.3

1. **Identidade e proveniência:** raiz `com.otectus.arsnspells.cooldown.UnifiedCooldownManager`, com `CooldownTracker`, `CooldownCategory`, `SpellCategorizer` e dados `data.CooldownData`. Provider `ars_n_spells` 3.4.3, SHA-1 `540b166576e47c5995e52b1389471846eecf881d`. Evidência: [EXACT-BINARY-3.4.3.md](../EXACT-BINARY-3.4.3.md), seção 4.

2. **Ativação, causalidade e condições:** `enable_cooldown_system` default `false` (javap 957–960) é o kill-switch master. Mesmo com master ligado, `enable_unified_cooldowns` default `false` (javap 1334–1337) e `enable_cross_mod_cooldowns` default `false` (javap 1341–1344) permanecem desligados. `UnifiedCooldownManager.isEnabled()` reflete esse estado. Eventos `events.CooldownHandler` e `events.IronsCooldownHandler` só interferem quando os gates estão ativos; `network.CooldownSyncPayload` publica o estado ao cliente.

3. **Efeitos primários e secundários:** `applyCooldown(Player,CooldownCategory,boolean)` e `applyCooldownAndGetEnd(...)` registram um fim de cooldown por categoria; `isOnCooldown` e `getRemainingCooldown` consultam; `clearCooldown`/`clearCooldowns` removem; `cleanupExpiredCooldowns` expurga entradas vencidas. Com os defaults, **nenhuma interferência cross-mod ocorre** — cada host mantém seu cooldown nativo.

4. **Parâmetros e fórmulas exatos:** `cooldown_category_duration` default `100` ticks (faixa `0..10000`, javap 1348–1353), base por categoria. `cross_mod_cooldown_multiplier` default `0.5` (faixa `0..10`, javap 1357–1362), aplicado quando `enable_cross_mod_cooldowns` está ativo. `getStats()` e `setClientCooldownEnd(...)` expõem o tracker de cliente. Unidades: ticks (20 = 1 s).

5. **Grafo técnico e consumidores:** `SpellCategorizer` → `CooldownCategory` → `UnifiedCooldownManager` → `CooldownTracker` → `data.CooldownData` (attachment) → `CooldownSyncPayload.ClientHandler`. Consumidores são os cast paths dos dois hosts; a categoria é derivada da spell, não de NBT de portador não confiável.

6. **Autoria, estado e persistência:** o tracker é por jogador e baseado em `AttachmentTypes`/`CooldownData`; `cleanupOfflinePlayers`-like cleanup é feito por `cleanupExpiredCooldowns`. Sincronização de cliente é somente apresentação; persistência entre servidor/restart não foi verificada além do attachment (`NÃO VERIFICADO`).

7. **Interoperabilidade e design de perks:** categoria, duração e multiplicador são parâmetros de leitura. Black Arcana não deve reduzir cooldown nativo dos hosts nem aplicar um segundo cooldown quando o provider está desligado; isso duplicaria autoridade. `NO_MUTATION`/fail-closed.

8. **Validação e pendências:** `javap -classpath <jar> -p -s -c com.otectus.arsnspells.cooldown.UnifiedCooldownManager` (todos os métodos públicos listados na seção 3 confirmados); `AnsConfig` 3.4.3 linhas 957–960 e 1334–1362; dossiê 3.4.3. Config efetiva da instalação e QA em servidor real `NÃO VERIFICADO`/`NOT_TESTED`.
