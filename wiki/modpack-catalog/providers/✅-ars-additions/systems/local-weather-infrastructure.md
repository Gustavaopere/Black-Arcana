# Local Weather Infrastructure — `ars_additions:local_weather_status` (dormante)

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / CONTRATO = PLUMBING DORMENTE NO CAMINHO DE PRODUÇÃO / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `com.github.jarva.arsadditions.common.data.WeatherStatus`, `...setup.registry.AddonAttachmentRegistry.LOCAL_WEATHER`, `...setup.networking.SendLocalWeatherStatus`
- Suporte: `LevelChunk.setData/getData/getExistingData`, `ChunkWatchEvent.Watch`, `FMLEnvironment.production`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_additions:local_weather_status` é um attachment serializável de chunk registrado pelo provedor, com enum `WeatherStatus` e payload de sincronização `SendLocalWeatherStatus`. Não é uma habilidade ativa: o contrato estático concluído aqui é exatamente o fato de o plumbing estar **dormante** no caminho de produção 21.3.0. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §5; dumps `javap-com.github.jarva.arsadditions.common.data.WeatherStatus.txt`, `javap-com.github.jarva.arsadditions.setup.networking.SendLocalWeatherStatus.txt`, `javap-com.github.jarva.arsadditions.setup.registry.AddonAttachmentRegistry.txt`.

## 2. Ativação, causalidade e condições

- `WeatherStatus.setWeatherStatus(ChunkWatchEvent.Watch)` (offsets 5-21): lê `FMLEnvironment.production`; se `true`, grava `chunk.setData(LOCAL_WEATHER, NONE)`. Em produção, o evento de watch **força o estado para `NONE`**.
- Fora de produção, o método segue lendo o attachment existente (`hasData`/`getExistingData`, offsets 31-79) e pode amostrar valores via `values()` — caminho de desenvolvimento/experimento.
- O manifesto `ars_additions.mixins.json` do JAR não registra nenhum mixin de weather; a implementação `mixin/weather/WeatherMixins.java` da fonte histórica está integralmente comentada.

Conclusão causal: não existe ganho de controle de clima por chunk no caminho de produção auditado. A presença do attachment/payload não ativa o sistema.

## 3. Efeitos primários e secundários

Efeito observável no JAR: leitura/escrita de um valor enumerado no attachment do chunk e sincronização do estado via payload — com `NONE` forçado em produção. Não há override de chuva/neve/trovão, mudança de bioma, dano, Source/mana, summon nem teleporte atribuível ao caminho de produção. `getRainLevel`/`getPrecipitation` existem como leitores do enum, mas não são acionados por mixin de weather no manifesto. Nenhum efeito de gameplay é afirmado além do bytecode lido.

## 4. Parâmetros e fórmulas exatas

- Enum `WeatherStatus`: **5** valores — `NONE`, `CLEAR`, `RAIN`, `SNOW`, `THUNDER` (`$values` com `iconst_5`, offsets 249-255); codificado por `StringRepresentable.EnumCodec` e `BY_ID`.
- Guarda de produção: `getstatic FMLEnvironment.production; ifeq 22` → se `true`, `setData(LOCAL_WEATHER, NONE)` (offsets 8-21).
- Leitura: `ChunkAccess.getExistingData(LOCAL_WEATHER).orElse(NONE)` (offsets 190-194) — default `NONE`.
- N/A para AOE, raio, duração, custo Source, XP e aprendizagem de spell: não há sistema ativo a parametrizar.

## 5. Grafo técnico e consumidores

`ChunkWatchEvent.Watch` → `WeatherStatus.setWeatherStatus` → `LevelChunk.setData/getData` (`LOCAL_WEATHER`) → `SendLocalWeatherStatus.sendChunkStatus` (payload). A cadeia para no attachment do chunk e no payload de sincronização; não há mixin que consuma o estado para alterar clima no caminho de produção. Nenhum consumidor de gameplay foi encontrado sem o qualificador "dormante".

## 6. Autoria, estado e persistência

Não há owner: o estado é um attachment de chunk (`LevelChunk`), serializável e sincronizável por chunk assistido. Em produção, o valor é `NONE` por design do próprio bytecode, não por config. Não há ledger paralelo, cooldown, mudança de dimensão relevante nem hook homologado. Se uma versão futura ativar o sistema, esta ficha deve ser reaberta por alteração pertinente do artefato antes de qualquer conclusão de controle climático.

## 7. Interoperabilidade e design de perks

Ponto observável: existência do attachment/payload e a guarda `FMLEnvironment.production → NONE`. Um perk não deve tratar `local_weather_status` como contrato de controle do clima, não deve acionar `getRainLevel`/`getPrecipitation` como se houvesse sistema ativo e não deve duplicar sincronização de chunk. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: enum de 5 valores; `setWeatherStatus(Watch)` com `FMLEnvironment.production` e `setData(LOCAL_WEATHER, NONE)`; leitura com `getExistingData(...).orElse(NONE)`; ausência de mixin de weather no manifesto e implementação histórica comentada. Não verificados: config efetiva, comportamento em ambiente não-produção, versões futuras e QA físico. `provider_universe_closed=false`; o recorte observado `systems/` fecha em 11/11 neste lote, sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §5 e `javap -p -s -c -constants` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO (o contrato é "plumbing dormante em produção"); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e **não** certifica controle de clima ativo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `local_weather_status`, enum de 5 valores e payload no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §5; dump `WeatherStatus` |
| Comportamento | `production → NONE`; sem mixin de weather no manifesto. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §5 |
| Parâmetros e escala | 5 valores; default `NONE`; N/A para raio/custo/duração. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §5 |
| Alvo, área, duração | Attachment de chunk; sem sistema ativo; N/A para AOE. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | N/A: nenhum custo, XP ou spell ativo. | Esta ficha, seção 4 |
| Integração e autoridade | Fronteira é o attachment/payload; sem hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/manifesto SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §1, §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
