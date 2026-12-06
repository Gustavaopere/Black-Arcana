# Watchtowers — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes/recursos: 7 conjuntos data/acolyte/worldgen/structure_set/*_watchtower.json; tags e tabelas por material
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Sete configuracoes, sets, tags e loot tables por material (acacia, birch, dark_oak, jungle, mangrove, oak, spruce). ID `acolyte:watchtower/<material>_watchtower`; configuracao `data/acolyte/worldgen/structure/watchtower/<material>_watchtower.json`, pool `template_pool/watchtower/<material>_watchtower.json`, template `data/acolyte/structure/watchtower/<material>_watchtower.nbt`, set `structure_set/<material>_watchtower.json` e tag `tags/worldgen/biome/has_<material>_watchtower.json`.

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

Consumidor: `minecraft:jigsaw` em `surface_structures`. Cada NBT registra um marcador `acolyte:demon_spawn_marker_<material>` com `spawnCount=2` e `hasSpawned=false`, sob a gamerule do marcador. Nao ha entidade gravada diretamente nos sete templates e nao ha cast associado.

## 3. Efeitos primários e secundários

Efeito: duas tentativas de spawn aleatorio archer/warrior/mage por torre, via `DemonSpawnMarkerBlockEntity.tick`, e um container com `acolyte:chests/watchtower/<material>_watchtower`. As sete tabelas compartilham acesso magico de Iron's; a magia concreta nao e fixada pelo watchtower.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas registra/envia recursos ou agencia o encontro.

## 4. Parâmetros e fórmulas exatas

Cada set: uma entrada peso 1, `minecraft:random_spread`, **spacing 70**, **separation 40**, distancia maxima **16 blocos**; salts acacia 512847639, birch 723849561, dark_oak 619283745, jungle 408572916, mangrove 304918527, oak 947382615, spruce 836472910. Tags: acacia = savanna/savanna_plateau/windswept_savanna; birch = birch_forest/old_growth_birch_forest; dark_oak = dark_forest; jungle = jungle/sparse_jungle/bamboo_jungle; mangrove = mangrove_swamp/swamp; oak = plains/sunflower_plains/forest/flower_forest; spruce = taiga/snowy_taiga/snowy_plains/old_growth_pine_taiga/old_growth_spruce_taiga/grove/snowy_slopes. Loot: essence peso 5 contagem 1-3, scroll 1-2 quality 0-0,5 chance 0,25, poor ink 0-2, curios 1 com chance 0,2.

Todos os valores acima são **construídos** no bytecode ou gravados nos recursos do JAR; não são garantia de spawn, frequência observada em jogo, cooldown ou preço efetivo.

## 5. Grafo técnico e consumidores

Cadeia: set/tag/pool -> jigsaw host -> NBT -> marcador -> `DemonSpawner.spawnRandom` -> container -> tabela de loot. Sem hook Black Arcana na main.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detem a politica de encontro, os pools e os marcadores; Iron's mantem a identidade e resolucao de magias, scrolls e recompensas de seu namespace. O estado relevante vive em NBT de template/marcador, em campos de block entity ou em registries de bootstrap; nao ha SavedData, sincronizacao ou caster proprio nesta superficie.

## 7. Interoperabilidade e design de perks

Pontos observaveis sao IDs, caminhos de recurso, constantes, PCs e contagens de marcador documentados - nao sao hooks homologados. Nao converter tentativa de spawn em garantia, qualidade de scroll em nivel fixo ou peso de pool em probabilidade de magia. `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha, todos presentes no JAR SHA-exato:

- `data/acolyte/structure/watchtower/acacia_watchtower.nbt`
- `data/acolyte/structure/watchtower/birch_watchtower.nbt`
- `data/acolyte/structure/watchtower/dark_oak_watchtower.nbt`
- `data/acolyte/structure/watchtower/jungle_watchtower.nbt`
- `data/acolyte/structure/watchtower/mangrove_watchtower.nbt`
- `data/acolyte/structure/watchtower/oak_watchtower.nbt`
- `data/acolyte/structure/watchtower/spruce_watchtower.nbt`
- `data/acolyte/worldgen/structure/watchtower/acacia_watchtower.json`
- `data/acolyte/worldgen/structure/watchtower/birch_watchtower.json`
- `data/acolyte/worldgen/structure/watchtower/dark_oak_watchtower.json`
- `data/acolyte/worldgen/structure/watchtower/jungle_watchtower.json`
- `data/acolyte/worldgen/structure/watchtower/mangrove_watchtower.json`
- `data/acolyte/worldgen/structure/watchtower/oak_watchtower.json`
- `data/acolyte/worldgen/structure/watchtower/spruce_watchtower.json`
- `data/acolyte/worldgen/template_pool/watchtower/acacia_watchtower.json`
- `data/acolyte/worldgen/template_pool/watchtower/birch_watchtower.json`
- `data/acolyte/worldgen/template_pool/watchtower/dark_oak_watchtower.json`
- `data/acolyte/worldgen/template_pool/watchtower/jungle_watchtower.json`
- `data/acolyte/worldgen/template_pool/watchtower/mangrove_watchtower.json`
- `data/acolyte/worldgen/template_pool/watchtower/oak_watchtower.json`
- `data/acolyte/worldgen/template_pool/watchtower/spruce_watchtower.json`

`NOT_TESTED`: geracao efetiva, spawn em jogo, loot real, preservacao de marcadores, reload, datapacks, multiplayer e protecao. Verificacao SHA-exata: 90 recursos citados pelas 12 fichas estao presentes no JAR `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, com 28 NBTs lidos por parser proprio e hashes no dossie. A comparacao de hash com o JAR fisico autorizado e evidencia suplementar; o gate canonico de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`. Os sete salts, spacing/separation e os sete trios de caminhos foram lidos dos recursos do JAR.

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
