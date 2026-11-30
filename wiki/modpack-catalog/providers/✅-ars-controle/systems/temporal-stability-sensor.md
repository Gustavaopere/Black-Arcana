# Temporal Stability Sensor — `ars_controle:temporal_stability_sensor`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Controle** (`ars_controle`)
- Versão: `1.21.1-1.6.16` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_controle-1.21.1-1.6.16.jar`, 313828 bytes, SHA-1 `795567371450debec83fe634fd0114c295f7da5a`, SHA-256 `595990B532B7E8CF23A5897C39EDCDD9ADD52F208BE9517FF7304E3B35361441`
- Classe: `dev.qther.ars_controle.block.TemporalStabilitySensorBlock`
- Proveniência histórica preservada: `Vonr/Ars-Controle@ecbb83ba512bc9ca7a025556fb9c62dbd32b6430` (fonte 1.6.15; divergência resolvida, prova atual é bytecode 1.6.16)
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_controle:temporal_stability_sensor` é um bloco **sem BlockEntityType registrado** — `ACRegistry$Tiles.register` registra apenas `warping_spell_prism`, `scryers_linkage` e `scroll_holder` (§2.1); todo o comportamento vive em `TemporalStabilitySensorBlock`. Identidade única; sem attachments, componentes ou periféricos próprios. Evidência: [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §6; `recipe/temporal_stability_sensor.json`.

## 2. Ativação, causalidade e condições

Somente em `ServerLevel`: `getAnalogOutputSignal` verifica `instanceof ServerLevel` @0–4 e retorna `0` fora de servidor @40–41. O bloco se reagenda em `tick` @18–23 e no assentamento inicial via `setPlacedBy` @76–78 (offsets 14–19). Não há gate de config, permissão, consentimento ou evento; a causalidade é inteiramente a leitura do valor de performance do servidor. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §6.

## 3. Efeitos primários e secundários

Efeito observável: sinal analógico de comparator que reflete o tempo médio de tick do servidor. `getAnalogOutputSignal(BlockState, Level, BlockPos)` `(Lnet/minecraft/world/level/block/state/BlockState;Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;)I` lê `MinecraftServer.getAverageTickTimeNanos()` @15–18 e produz `round(avgTickTimeNanos * 15.0 / 50.0 / NANOSECONDS_PER_MILLISECOND)` @22–38. Apesar do nome, **não** inspeciona tempo de mundo, magia temporal, Arcane Danger, cooldowns de spell ou cronologia. Disposição: `PROVIDER-OWNED PERFORMANCE OBSERVABILITY / DO NOT RECAST AS TIME MAGIC`. Nenhum efeito em jogo é afirmado além do sinal. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §6.

## 4. Parâmetros e fórmulas exatas

- Fórmula: `round(avgTickTimeNanos * 15.0d / 50.0d / NANOSECONDS_PER_MILLISECOND)` = `round(avgMs * 15 / 50)`, com `Math.round` @35–38, `l2i`/`ireturn` @39.
- **Sem clamp explícito a 0–15** neste método; saturação downstream de redstone não é inferida sem QA.
- Agendamento: `scheduleTick(pos, block, 10, TickPriority.EXTREMELY_HIGH)` em `tick` @18–23 e em `setPlacedBy` @76–78 (offsets 14–19) — intervalo de 10 ticks, prioridade extremamente alta.
- Aquisição (`recipe/temporal_stability_sensor.json`): apparatus, reagente `minecraft:clock`, pedestais `minecraft:ender_eye` e `ars_nouveau:source_gem_block`, `sourceCost: 0`.
- N/A para AOE, duração, alvo e custo de uso.

## 5. Grafo técnico e consumidores

`MinecraftServer.getAverageTickTimeNanos()` → `TemporalStabilitySensorBlock.getAnalogOutputSignal` → sinal de comparator; `tick`/neighbor → `scheduleTick(10, EXTREMELY_HIGH)`. A cadeia para no sinal de redstone — não há consumidor de magia temporal nem callback de provider além do domínio do bloco. Sem consumidor Black Arcana na main. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §6.

## 6. Autoria, estado e persistência

Sem owner, sem estado persistente, sem attachment/componente, sem SavedData e sem BlockEntityType (§1). O valor é lido do servidor a cada atualização. `mutating_hook=NOT_VERIFIED`; `runtime_dispatch=NOT_VERIFIED`; nenhum hook homologado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: presença do bloco, sinal analógico, fórmula de performance, agendamento 10-tick/extremamente-alto, ausência de entidade. Um perk não deve: recastar isso como magia temporal, alimentar Arcane Danger/balanço de spell com o sinal sem contrato aprovado, tratar o agendamento como autoridade de domínio temporal nem criar hook mutador. Mudanças de config/Source não se aplicam (sem campos próprios). `mutation=NO_MUTATION` (fail-closed).

## 8. Validação e pendências

Segunda leitura confirmou no bytecode `1.6.16`: ausência de registro em `ACRegistry$Tiles`, fórmula `15.0d`/`50.0d`/`NANOSECONDS_PER_MILLISECOND`/`Math.round` @22–38, retorno `0` fora de servidor @40–41, `scheduleTick(10, EXTREMELY_HIGH)` @18–23/@76–78 e ausência de clamp. Receita lida do ZIP com SHA-1 `7955673`. Não verificados: comportamento real do comparator acima de 50 ms/tick, custo de many-sensor, refresh pós-restart e qualquer uso em economia de magia (fora de escopo — o bloco não o implementa). `provider_universe_closed=false`; recorte `systems/` fecha 6/6 sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-30): [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2, §6, `javap -p -s -c -constants` no JAR SHA-1 `795567371450debec83fe634fd0114c295f7da5a` e JSON lido do ZIP. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `temporal_stability_sensor`, bloco sem BlockEntityType no JAR SHA-exato. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §6 |
| Comportamento | Sinal analógico = `round(avgMs*15/50)`; reagendamento 10-tick. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §6 |
| Parâmetros e escala | `15.0d`, `50.0d`, `NANOSECONDS_PER_MILLISECOND`; sem clamp; prioridade `EXTREMELY_HIGH`. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §6 |
| Alvo, área, duração | N/A — sensor de servidor, sem alvo/área/duração próprias. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | `sourceCost: 0` na aquisição; sem custo de uso, XP ou Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Apenas sinal de redstone; nenhuma autoridade de magia temporal. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §1, §6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
