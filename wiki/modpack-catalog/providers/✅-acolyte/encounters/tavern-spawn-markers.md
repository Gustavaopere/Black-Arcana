# Tavern spawn markers — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes/recursos: ModBlocksRegistry; ModBlockEntityRegistry; TavernSpawnMarkerBlock; TavernSpawnMarkerBlockEntity; HumanSpawner
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Cinco blocos e cinco block items pareados: `tavern_spawn_marker_{oak,acacia,spruce,cobblestone,sandstone}`, respectivamente para Plains, Savanna, Snowy, Taiga e Desert. Tipo de block entity `acolyte:tavern_spawn_marker_be`. Registros em `ModBlocksRegistry.<clinit>()V` @8-67 e `ModBlockEntityRegistry.lambda$static$0` @0-76; nao ha loot table propria `data/acolyte/loot_table/blocks/tavern_spawn_marker_*.json` no archive.

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

`TavernSpawnMarkerBlock.getTicker` @0-28 funciona apenas no servidor e para o tipo correto. `TavernSpawnMarkerBlockEntity.tick` @0-145 verifica a cada **100 ticks** com fase derivada da posicao; nao ha gate dia/noite. Exige `allowHumanStructureSpawning=true` e segue quando `nextFloat() <= 0.4`.

## 3. Efeitos primários e secundários

Conta somente `HumanMageEntity` no AABB do bloco inflado em **50** e interrompe com contagem >= 4; warriors/archers nao entram nesse cap. Busca ate **20** posicoes X/Z nos offsets -5..4, descendo do Y do marcador +3 ate -3, com apoio solido e nao ar, pes/cabeca nao solidos. Com local valido chama `HumanSpawner.spawnRandom` (1/1/1, `MobSpawnType.STRUCTURE`); sem local, tenta em verificacao futura. Nao existe `hasSpawned` nem contagem persistida: superficie recorrente de encontro/recrutamento.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas registra/envia recursos ou agencia o encontro.

## 4. Parâmetros e fórmulas exatas

Constantes: intervalo 100 ticks @8-49, gamerule @56-70, sorteio 0.4 @71-87, cap 4 e AABB 50 @88-122, spawn @123-145; `findValidSpawnPos` @0-201, offsets -5..4 e 20 tentativas. Nao sao knobs de configuracao nem custo de perk.

Todos os valores acima são **construídos** no bytecode ou gravados nos recursos do JAR; não são garantia de spawn, frequência observada em jogo, cooldown ou preço efetivo.

## 5. Grafo técnico e consumidores

Cadeia: template de taverna -> `TavernSpawnMarkerBlockEntity.tick` -> `findValidSpawnPos` -> `HumanSpawner.spawnRandom` -> `HumanEntity` -> oportunidade de recrutamento. Bytecode SHA-exato em `javap_encounters.txt`; sem hook Black Arcana na main.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detem a politica de encontro, os pools e os marcadores; Iron's mantem a identidade e resolucao de magias, scrolls e recompensas de seu namespace. O estado relevante vive em NBT de template/marcador, em campos de block entity ou em registries de bootstrap; nao ha SavedData, sincronizacao ou caster proprio nesta superficie. A contagem de magos e a reposicao continua permanecem sujeitas a QA com recrutamento e multiplayer; `allowHumanNaturalSpawning` nao controla este caminho.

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
