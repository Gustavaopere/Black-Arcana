# Ambient Source Jar Synergy

## Evidence boundary

Artefato alvo: `ars_n_spells-3.4.5.jar` (SHA-1 `d11957e862798c47b41fb0cee175bf3e4ef57676`, SHA-256 `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`, 3.885.178 bytes). Evidência agregada: [EXACT-BINARY-3.4.5.md](../EXACT-BINARY-3.4.5.md) e [evidence-universe-closure-3.4.5.md](../evidence-universe-closure-3.4.5.md).

## Contrato técnico estático — 3.4.5

Escopo: `claim_scope="STATIC_TECHNICAL_CATALOG_ONLY"` (sem mutação/runtime).

1. **Identidade e proveniência:** raiz semântica `com.otectus.arsnspells.events.RegenSynergyHandler` com política/utilitários `com.otectus.arsnspells.util.SourceSynergyPolicy` e `com.otectus.arsnspells.util.ChunkScanUtil`, tag `ars_n_spells:source_jars`, e guarda de compatibilidade `com.otectus.arsnspells.compat.ChronomancyCompat`. Provider/modId `ars_n_spells` 3.4.5, NeoForge 1.21.1/Java 21, JAR SHA-exato.

2. **Ativação, causalidade e condições:** `RegenSynergyHandler` é instância registrada no `NeoForge.EVENT_BUS` apenas quando Iron's está carregado (`ArsNSpells`). `onPlayerTick(PlayerTickEvent$Post)` (offsets 0–555): só servidor, e só quando `IronsCompat.isLoaded()`, `BridgeManager.isUnificationEnabled()` e `AnsConfig.ENABLE_SOURCE_JAR_SYNERGY.get()` são verdadeiros; caso contrário remove cache do jogador. Scan roda quando cache ausente, dimensão/radius/tags mudaram (`tagGeneration`), jogador moveu além de `SOURCE_JAR_CACHE_MOVE_THRESHOLD^2` ou `SourceSynergyPolicy.expired(scannedAt, now, scanInterval)`; antes de escanear exige chunks cobertos carregados (`ChunkScanUtil.coveredChunkKeys` + `level.hasChunk`), senão marca `nearSource=false` e incrementa `scansSkippedUnloaded`.

3. **Efeitos primários e secundários:** se houver Source Jar na caixa (`level.getBlockState(pos).is(ModTags.SOURCE_JARS)`) e mana do Iron's não estiver congelada por Chronomancy (`ChronomancyCompat.isManaRegenFrozen`), calcula `rate = CONVERSION_RATE_ARS_TO_IRON * SOURCE_JAR_SYNERGY_MULTIPLIER` e `boost = (float)SourceSynergyPolicy.income(rate, 1)` e aplica `bridge.setMana(player, min(current+boost, max))` a cada tick elegível. Efeito secundário: debug summary a cada 1200 ticks quando `DEBUG_MODE`.

4. **Parâmetros e fórmulas exatos:** defaults/faixas `AnsConfig`: `ENABLE_SOURCE_JAR_SYNERGY=true`, `SOURCE_JAR_SCAN_INTERVAL_TICKS=20` [1,200], `SOURCE_JAR_SCAN_RADIUS=4` [1,8] (código também limita a 8), `SOURCE_JAR_SYNERGY_MULTIPLIER=5.0` [0.01,2000.0], `SOURCE_JAR_CACHE_MOVE_THRESHOLD=4.0` [1.0,32.0], `CONVERSION_RATE_ARS_TO_IRON=1.0` [0.01,10.0]. `SourceSynergyPolicy.income(rate, elapsedTicks)` = `0` se inválido/não positivo; senão `rate * clamp(elapsedTicks,0,20) / 20.0`. `expired(scannedAt, now, intervalTicks)` é true quando `now < scannedAt` ou `now - scannedAt >= max(1,intervalTicks)`. `migratePerScanMultiplier(prev, intervalTicks)` = `prev * 20.0 / intervalTicks` (usado na migração de config schema < 2). Área: `X/Z ± radius`, `Y` de `max(playerY-1,minBuildHeight)` até `min(playerY+2,maxBuildHeight-1)`.

5. **Grafo técnico e consumidores:** produtor de estímulo: presença de bloco tagueado `ars_n_spells:source_jars` (default: `ars_nouveau:source_jar`, `ars_nouveau:creative_source_jar`, optional). Consumidores: `BridgeManager.getBridge()`/`IManaBridge.getMana/setMana/getMaxMana`. Guard externo: `ChronomancyCompat` (reflection `com.chronomancy.teams.TemporalPlayerRate.server`, congelado quando `rate <= 1.0E-4`). Limpeza de cache em `TagsUpdatedEvent` (incrementa `tagGeneration`), logout, mudança de dimensão e parada do servidor.

6. **Autoria, estado e persistência:** estado por jogador em `Map<UUID, SourceJarCache>` em memória (posição, dimensão, raio, geração de tags, `nearSource`, `scannedAtGameTime`); não persiste em NBT/disco. Não há autoria de entidade além do próprio jogador recebendo regen.

7. **Interoperabilidade e design de perks:** boundary observável: tag `source_jars`, configs de raio/intervalo/multiplicador/threshold e dependência de unificação+Iron's. Perks podem interagir só por configuração/tag/blocos, sem hook mutador. Não confundir com buffer do Glyph Press (`GlyphPressSourceBuffer`/`SourceUtil.canTakeSource`), que é outro subsistema.

8. **Validação e pendências:** evidência estática por `javap`/Vineflower de `RegenSynergyHandler`, `SourceSynergyPolicy`, `ChunkScanUtil`, `ChronomancyCompat`, `ModTags` e tag JSON `data/ars_n_spells/tags/block/source_jars.json`. Config efetiva da instalação local: `NÃO VERIFICADO`. QA físico/runtime: `NOT_TESTED`. Hook mutador: `NOT_VERIFIED`.
