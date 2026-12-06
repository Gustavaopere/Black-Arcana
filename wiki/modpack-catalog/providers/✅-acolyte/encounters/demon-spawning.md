# Demon spawning — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes/recursos: DemonSpawner; ModUtils.checkDemonSpawnRules; ModCommonSetup.spawnPlacements; resource biome_modifier/demon_*_spawns.json
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Familia de aparecimento natural e helper de selecao. Tres biome modifiers `data/acolyte/neoforge/biome_modifier/demon_{archer,mage,warrior}_spawns.json` usam `neoforge:add_spawns` sobre `#minecraft:is_overworld`, grupos de tamanho 1/1 e pesos relativos **10/14/14** para archer/mage/warrior, respectivamente. Classe `DemonSpawner`, predicado `ModUtils.checkDemonSpawnRules` @0-86 e `ModCommonSetup.spawnPlacements` @0-162.

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

O predicado natural exige biome fora da tag `Tags.Biomes.NO_DEFAULT_MONSTERS`, dificuldade diferente de `PEACEFUL`, `Monster.isDarkEnoughToSpawn` e `Monster.checkMobSpawnRules`; a regra `allowDemonNaturalSpawning` e consultada quando o accessor e `ServerLevel`. `spawnPlacements` registra as tres entidades desta familia `ON_GROUND` (e as tres humanas no mesmo metodo), heightmap `MOTION_BLOCKING_NO_LEAVES`, com operacao OR. Outros mods podem contribuir condicoes OR adicionais: nao presumir veto universal.

## 3. Efeitos primários e secundários

`DemonSpawner.spawnRandom(ServerLevel,BlockPos)` @0-163 sorteia archer/warrior/mage com peso igual **1/1/1**, centraliza no X/Z, escolhe orientacao, chama `finalizeSpawn` com `MobSpawnType.STRUCTURE`, adiciona ao servidor e retorna a entidade (nulo se a criacao falhar). Nao e o scheduler natural, nao verifica terreno, nao consulta gamerule e nao marca persistencia nesse metodo. Consumidor observado: ovo de spawn aleatorio em `ModItemsRegistry$1.useOn` @31.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas registra/envia recursos ou agencia o encontro.

## 4. Parâmetros e fórmulas exatas

Pesos naturais 10/14/14, grupos 1/1, alvo `#minecraft:is_overworld`. Helper 1/1/1, `MobSpawnType.STRUCTURE`. Valores sao relativos ao pool de spawning, nao porcentagens, e nao devem ser confundidos com a distribuicao natural resultante.

Todos os valores acima são **construídos** no bytecode ou gravados nos recursos do JAR; não são garantia de spawn, frequência observada em jogo, cooldown ou preço efetivo.

## 5. Grafo técnico e consumidores

Cadeia: biome modifier -> spawn placement/predicado -> entidade host -> arquétipo Iron's; via separada: ovo/marcador -> `DemonSpawner.spawnRandom` -> `DemonEntity`. `javap -v` confirma `BootstrapMethods #0 -> checkDemonSpawnRules`, `#1 -> checkHumanSpawnRules` e `@SubscribeEvent` nos metodos de evento. Sem hook Black Arcana na main.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detem a politica de encontro, os pools e os marcadores; Iron's mantem a identidade e resolucao de magias, scrolls e recompensas de seu namespace. O estado relevante vive em NBT de template/marcador, em campos de block entity ou em registries de bootstrap; nao ha SavedData, sincronizacao ou caster proprio nesta superficie.

## 7. Interoperabilidade e design de perks

Pontos observaveis sao IDs, caminhos de recurso, constantes, PCs e contagens de marcador documentados - nao sao hooks homologados. Nao converter tentativa de spawn em garantia, qualidade de scroll em nivel fixo ou peso de pool em probabilidade de magia. `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha, todos presentes no JAR SHA-exato:

- `data/acolyte/neoforge/biome_modifier/demon_archer_spawns.json`
- `data/acolyte/neoforge/biome_modifier/demon_mage_spawns.json`
- `data/acolyte/neoforge/biome_modifier/demon_warrior_spawns.json`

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
