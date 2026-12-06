# Castles — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes/recursos: recursos data/acolyte/worldgen/{structure,template_pool,structure_set}/castle/*; net/raptorzizi.acolyte.block.demon_spawn_marker.DemonSpawnMarkerBlockEntity
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Tres variantes de estrutura `acolyte:castle/castle_{0,1,2}`. O conjunto `acolyte:castle` usa `data/acolyte/worldgen/structure_set/castle.json` com tres entradas de peso **1/1/1**; o seletor de bioma e `#acolyte:has_castle`, de `data/acolyte/tags/worldgen/biome/has_castle.json` (`replace=false`).
| Variante | Configuracao | Pool | Template | Marcadores NBT verificados |
|---|---|---|---|---|
| `castle_0` | `structure/castle/castle_0.json` | `template_pool/castle/castle_0.json` | `structure/castle/castle_0.nbt` | 2 ativos com `spawnCount=2` = 4 tentativas |
| `castle_1` | `structure/castle/castle_1.json` | `template_pool/castle/castle_1.json` | `structure/castle/castle_1.nbt` | contagens 3/1/1 ativas = 5; 1 com `hasSpawned=1` |
| `castle_2` | `structure/castle/castle_2.json` | `template_pool/castle/castle_2.json` | `structure/castle/castle_2.nbt` | contagens 3/2 ativas = 5; 1 com `hasSpawned=1` |
Os caminhos completos iniciam em `data/acolyte/worldgen/` para configuracao/pool e em `data/acolyte/structure/` para NBT. O parsing NBT do JAR SHA-exato confirma as contagens e os estados acima.

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

Consumidor: o codec `minecraft:jigsaw` na etapa `surface_structures`. Nao existe gerador Java Acolyte de castelo a atribuir. A geracao depende da composicao de biomas/datapacks; os marcadores de spawn so agem quando a gamerule `allowDemonStructureSpawning` habilita o ticker (ver [Demon spawn markers](demon-spawn-markers.md)). Nao ha gatilho de jogador, custo ou cast.

## 3. Efeitos primários e secundários

Efeito observavel: tres variantes geometricas com containers e marcadores. Nenhum castelo grava entidade diretamente no NBT; as tentativas de aparecimento vem dos marcadores. As referencias de loot sao: `castle_0` = `acolyte:chests/generic/consumables` x1, `irons_spellbooks:chests/filler_storage_loot` x3, `.../component_storage` x1, `.../bookshelf_loot` x2; `castle_1` = `acolyte:chests/castle/castle_loot_magic` x1, filler x4, consumables x1, castle_loot x2; `castle_2` = `castle_loot_magic_rare` x1, consumables x1, bookshelf x1, filler x2, component x1, castle_loot x1.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas registra/envia recursos ou agencia o encontro.

## 4. Parâmetros e fórmulas exatas

Parametros exatos: `minecraft:jigsaw`, jigsaw size **1**, start height absoluta **0** projetada em `WORLD_SURFACE_WG`, `spawn_overrides` vazio, expansion hack desativado. Cada start pool tem `minecraft:single_pool_element`, peso **1**, projecao `rigid`, processadores `minecraft:empty` e fallback `minecraft:empty`. Structure set: `minecraft:random_spread`, **spacing 85**, **separation 50** chunks, salt **947261038**, distancia maxima do centro **80 blocos**. Tag `#acolyte:has_castle` inclui `#minecraft:is_forest`, `#minecraft:is_hill`, `#minecraft:is_taiga`, `minecraft:snowy_plains`, `#c:is_plains`, `minecraft:savanna`, `minecraft:savanna_plateau`, `minecraft:windswept_savanna`, `minecraft:meadow`.

Todos os valores acima são **construídos** no bytecode ou gravados nos recursos do JAR; não são garantia de spawn, frequência observada em jogo, cooldown ou preço efetivo.

## 5. Grafo técnico e consumidores

Cadeia: JSON de estrutura/set/tag -> `minecraft:jigsaw` (host) -> template NBT -> marcadores `acolyte:demon_spawn_marker_be` -> `DemonSpawnMarkerBlockEntity.tick` -> `DemonSpawner`/arquétipo host -> containers -> tabelas de loot Acolyte/Iron's/vanilla. O `javap -p -s -c` do JAR confirma `tick` @0-251 e `findValidSpawnPos` @0-105 na classe do marcador. Sem consumidor Black Arcana na main.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detem a politica de encontro, os pools e os marcadores; Iron's mantem a identidade e resolucao de magias, scrolls e recompensas de seu namespace. O estado relevante vive em NBT de template/marcador, em campos de block entity ou em registries de bootstrap; nao ha SavedData, sincronizacao ou caster proprio nesta superficie.

## 7. Interoperabilidade e design de perks

Pontos observaveis sao IDs, caminhos de recurso, constantes, PCs e contagens de marcador documentados - nao sao hooks homologados. Nao converter tentativa de spawn em garantia, qualidade de scroll em nivel fixo ou peso de pool em probabilidade de magia. `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha, todos presentes no JAR SHA-exato:

- `data/acolyte/structure/castle/castle_0.nbt`
- `data/acolyte/structure/castle/castle_1.nbt`
- `data/acolyte/structure/castle/castle_2.nbt`
- `data/acolyte/tags/worldgen/biome/has_castle.json`
- `data/acolyte/worldgen/structure/castle/castle_0.json`
- `data/acolyte/worldgen/structure/castle/castle_1.json`
- `data/acolyte/worldgen/structure/castle/castle_2.json`
- `data/acolyte/worldgen/structure_set/castle.json`
- `data/acolyte/worldgen/template_pool/castle/castle_0.json`
- `data/acolyte/worldgen/template_pool/castle/castle_1.json`
- `data/acolyte/worldgen/template_pool/castle/castle_2.json`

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
