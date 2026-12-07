# Village taverns — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes/recursos: ModVillageAddition; META-INF/accesstransformer.cfg; 5 pools e 15 NBTs de taverna
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Cinco pools `acolyte:village/<bioma>/tavern` em `data/acolyte/worldgen/template_pool/village/<bioma>/tavern.json`, biomas plains, desert, taiga, savanna e snowy. Cada pool referencia `acolyte:tavern/tavern_<bioma>` e ha um template de rua `data/acolyte/structure/streets/<bioma>_tavern_01.nbt`, um corpo `data/acolyte/structure/tavern/tavern_<bioma>.nbt` e uma casa `data/acolyte/structure/tavern/houses/tavern_<bioma>.nbt`. Sao cinco superficies de encontro, nao cinco `worldgen/structure` proprios; com os 13 IDs de castelo/Lieutenant/tower/watchtower compoem as 18 variantes publicadas. Os 28 NBTs do archive sao templates/pedacos, nao 28 IDs adicionais.

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

`ModVillageAddition.addNewVillageBuilding(ServerStartingEvent)` @0-264 le a configuracao no inicio do servidor e chama `addTavern(...)` @85, 129, 173, 217 e 261; os ramos internos de `addTavern` estao @120-193 e o retorno sem adicao e @196. Destinos: `minecraft:village/<bioma>/streets` e `minecraft:village/<bioma>/houses`; `both` alcanca ambos e `disabled` nenhum. Um pool de destino ausente e ignorado. A injecao acessa `StructureTemplatePool.templates` e substitui `rawTemplates` em `addBuildingToPool` @0-118 (PCs 60, 81, 115); `META-INF/accesstransformer.cfg` declara exposicao publica do primeiro campo e publica/remocao de final do segundo. A aplicacao efetiva do AT e compatibilidade no pack montado permanecem `NOT_VERIFIED`.

## 3. Efeitos primários e secundários

Efeito: insercao dos corpos de taverna nos pools de vila vanilla. Cada template principal/casa contem marcadores: Plains 1 oak, Desert 4 sandstone, Taiga 1 cobblestone, Savanna 1 acacia, Snowy 1 spruce. Containers por template: 1 `minecraft:chests/village/village_butcher` e 2-3 tabelas `village_<bioma>_house`. Os templates de rua nao contem marcador ou container. Nenhum spell ID ou pool de scroll Acolyte e fixado por estes corpos; os marcadores produzem humanos aleatorios e oportunidade de recrutamento.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas registra/envia recursos ou agencia o encontro.

## 4. Parâmetros e fórmulas exatas

Cada pool publicado: fallback `minecraft:empty`, elemento `minecraft:legacy_single_pool_element`, peso **1**, projecao `rigid`, processador `minecraft:empty`, localizacao `acolyte:tavern/tavern_<bioma>`. Config associada: `tavern_placement.<bioma>.pool` default `streets`, pesos de rua 3 e casa 12, intervalo inclusivo 1-100 (ver [Placement](../config/village-tavern-placement.md) e [Weights](../config/village-tavern-weights.md)). Quatro marcadores Desert nao garantem 16 humanos: cada marcador conta apenas magos no mesmo alcance.

Todos os valores acima são **construídos** no bytecode ou gravados nos recursos do JAR; não são garantia de spawn, frequência observada em jogo, cooldown ou preço efetivo.

## 5. Grafo técnico e consumidores

Cadeia: TOML COMMON -> `ModCommonConfigs` -> `ModVillageAddition.addNewVillageBuilding` -> `addTavern` -> `addBuildingToPool` -> pools vanilla -> template NBT -> `TavernSpawnMarkerBlockEntity`. `@SubscribeEvent` e `@EventBusSubscriber` confirmados em `javap -v`; BootstrapMethods #0/#1 confirmam `minecraft:village/<bioma>/streets` e `/houses`. Sem hook Black Arcana na main.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detem a politica de encontro, os pools e os marcadores; Iron's mantem a identidade e resolucao de magias, scrolls e recompensas de seu namespace. O estado relevante vive em NBT de template/marcador, em campos de block entity ou em registries de bootstrap; nao ha SavedData, sincronizacao ou caster proprio nesta superficie.

## 7. Interoperabilidade e design de perks

Pontos observaveis sao IDs, caminhos de recurso, constantes, PCs e contagens de marcador documentados - nao sao hooks homologados. Nao converter tentativa de spawn em garantia, qualidade de scroll em nivel fixo ou peso de pool em probabilidade de magia. `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha, todos presentes no JAR SHA-exato:

- `data/acolyte/structure/streets/desert_tavern_01.nbt`
- `data/acolyte/structure/streets/plains_tavern_01.nbt`
- `data/acolyte/structure/streets/savanna_tavern_01.nbt`
- `data/acolyte/structure/streets/snowy_tavern_01.nbt`
- `data/acolyte/structure/streets/taiga_tavern_01.nbt`
- `data/acolyte/structure/tavern/houses/tavern_desert.nbt`
- `data/acolyte/structure/tavern/houses/tavern_plains.nbt`
- `data/acolyte/structure/tavern/houses/tavern_savanna.nbt`
- `data/acolyte/structure/tavern/houses/tavern_snowy.nbt`
- `data/acolyte/structure/tavern/houses/tavern_taiga.nbt`
- `data/acolyte/structure/tavern/tavern_desert.nbt`
- `data/acolyte/structure/tavern/tavern_plains.nbt`
- `data/acolyte/structure/tavern/tavern_savanna.nbt`
- `data/acolyte/structure/tavern/tavern_snowy.nbt`
- `data/acolyte/structure/tavern/tavern_taiga.nbt`
- `data/acolyte/worldgen/template_pool/village/desert/tavern.json`
- `data/acolyte/worldgen/template_pool/village/plains/tavern.json`
- `data/acolyte/worldgen/template_pool/village/savanna/tavern.json`
- `data/acolyte/worldgen/template_pool/village/snowy/tavern.json`
- `data/acolyte/worldgen/template_pool/village/taiga/tavern.json`

`NOT_TESTED`: geracao efetiva, spawn em jogo, loot real, preservacao de marcadores, reload, datapacks, multiplayer e protecao. Verificacao SHA-exata: 90 recursos citados pelas 12 fichas estao presentes no JAR `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, com 28 NBTs lidos por parser proprio e hashes no dossie. A comparacao de hash com o JAR fisico autorizado e evidencia suplementar; o gate canonico de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`. A ligacao de evento e os 15 caminhos de NBT/pool foram conferidos no JAR SHA-exato; o AT depende do bootstrap do host.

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
