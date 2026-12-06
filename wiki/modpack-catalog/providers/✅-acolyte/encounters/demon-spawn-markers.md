# Demon spawn markers — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes/recursos: ModBlocksRegistry; ModBlockEntityRegistry; DemonSpawnMarkerBlock; DemonSpawnMarkerBlockEntity
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Nove blocos e nove block items pareados, uma classe de bloco e um tipo de block entity `acolyte:demon_spawn_marker_be`. IDs: `demon_spawn_marker_{oak,spruce,birch,dark_oak,acacia,jungle,mangrove,cobblestone,stone_bricks}`. As oito primeiras loot tables `data/acolyte/loot_table/blocks/demon_spawn_marker_<material>.json` devolvem o material comum (planks/cobblestone) com `minecraft:survives_explosion`, nunca o marcador; nao ha nona tabela. Registros em `ModBlocksRegistry.<clinit>()V` @73-184, `registerBlock` @0-15 e `registerBlockItem` @0-14; BE em `ModBlockEntityRegistry.lambda$static$1` @0-128.

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

`DemonSpawnMarkerBlock.getTicker(Level,BlockState,BlockEntityType)` @0-28 retorna nulo no cliente e so sincroniza o tipo correto. `DemonSpawnMarkerBlockEntity.tick(...)` @0-251 executa somente no servidor e espera `allowDemonStructureSpawning=true`; ate la nao cria entidade.

## 3. Efeitos primários e secundários

No primeiro tick elegivel, tenta `spawnCount` escolhas igualmente provaveis entre **demon warrior / archer / mage**. Para cada entidade, `findValidSpawnPos(ServerLevel,BlockPos)` @0-105 procura espaco nao solido de dois blocos ate 3 blocos acima e offsets X/Z -1..1, com apoio nao ar; se falhar, usa o bloco acima do marcador. Finaliza com `MobSpawnType.STRUCTURE`, marca o BE como persistente e adiciona a entidade ao servidor. Ao final marcar `hasSpawned=true`, inclusive se alguma criacao falhou: nao e reposicao continua.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas registra/envia recursos ou agencia o encontro.

## 4. Parâmetros e fórmulas exatas

Estado inicial: `spawnCount=1`, `hasSpawned=false` (`<init>` @0-25). Carregamento limita inferiormente a contagem a 1, sem limite superior demonstrado (`loadAdditional` @6-39); gravacao em `saveAdditional` @6-26. Os templates publicam contagens diferentes: castelos 4/3/2/1 e torres/watchtowers 2/1, com alguns marcadores ja com `hasSpawned=1`. Nao ha custo, cooldown ou XP de perk.

Todos os valores acima são **construídos** no bytecode ou gravados nos recursos do JAR; não são garantia de spawn, frequência observada em jogo, cooldown ou preço efetivo.

## 5. Grafo técnico e consumidores

Cadeia: template NBT -> `DemonSpawnMarkerBlockEntity.tick` -> `findValidSpawnPos` -> `DemonSpawner.spawnRandom` -> `DemonEntity` -> servidor. Cada classe e PC foram lidos de `javap -p -s -c` no JAR SHA-exato; sem consumidor Black Arcana na main.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detem a politica de encontro, os pools e os marcadores; Iron's mantem a identidade e resolucao de magias, scrolls e recompensas de seu namespace. O estado relevante vive em NBT de template/marcador, em campos de block entity ou em registries de bootstrap; nao ha SavedData, sincronizacao ou caster proprio nesta superficie. `spawnCount` e `hasSpawned` sao gravados/carregados no BE; o booleano reduz reexecucao apos recarga, mas exatamente uma execucao sob crash nao foi testada.

## 7. Interoperabilidade e design de perks

Pontos observaveis sao IDs, caminhos de recurso, constantes, PCs e contagens de marcador documentados - nao sao hooks homologados. Nao converter tentativa de spawn em garantia, qualidade de scroll em nivel fixo ou peso de pool em probabilidade de magia. `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

`NOT_TESTED`: geracao efetiva, spawn em jogo, loot real, preservacao de marcadores, reload, datapacks, multiplayer e protecao. Verificacao SHA-exata: 90 recursos citados pelas 12 fichas estao presentes no JAR `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, com 28 NBTs lidos por parser proprio e hashes no dossie. A comparacao de hash com o JAR fisico autorizado e evidencia suplementar; o gate canonico de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`.

Auditoria SHA-exata (2026-11-30): segunda leitura própria de 90 recursos citados, 28 NBTs e bytecode `javap -p -s -c` no JAR `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | IDs, caminhos de recurso e classes provados no JAR SHA-exato. | [dossiê](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) §1–4 |
| Comportamento | Condicoes, agendamento e selecao verificados em bytecode/recurso, sem efeito de produto aplicado. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Constantes, pesos, intervalos, salts e PCs listados na secao 4 e no dossie. | Esta ficha, seção 4; [dossiê](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) §2–5 |
| Alvo, área, duração | N/A para spell; superficie de worldgen/spawn/loot sem alvo, AOE ou duracao propria. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: nenhum custo de mana, XP de perk ou Mastery nesta superficie. | Esta ficha, seção 4 |
| Integração e autoridade | Acolyte (politica) vs. Iron's (produtos) vs. vanilla/jigsaw (consumidor); sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode, JSON e NBT SHA-exatos; runtime, datapacks e QA fisico pendentes. | [dossiê](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) §6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
