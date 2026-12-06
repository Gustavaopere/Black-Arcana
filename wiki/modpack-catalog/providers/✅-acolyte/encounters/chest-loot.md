# Chest loot acquisition — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes/recursos: 15 tabelas data/acolyte/loot_table/chests/*.json; consumidores vanilla/NeoForge e funcao irons_spellbooks:randomize_spell
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Quinze loot tables de containers, todas verificadas no JAR SHA-exato. Nao sao spells proprias. IDs e caminhos `data/acolyte/loot_table/chests/...`: `castle/castle_loot`, `castle/castle_loot_magic`, `castle/castle_loot_magic_rare`, `generic/beetroot`, `generic/consumables`, `generic/prison`, `tower/tower_loot`, `tower/tower_loot_magic` e sete `watchtower/<material>_watchtower` (acacia, birch, dark_oak, jungle, mangrove, oak, spruce).

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-ENCOUNTERS-RESOURCE-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

Nenhum metodo Acolyte aplica estas tabelas por codigo no conjunto observado. O consumidor e o sistema de loot de containers vanilla/NeoForge: os NBTs de castelo, torre, watchtower e taverna preservam a referencia ao nome da tabela. A resolucao final depende de registros e datapacks do host.

## 3. Efeitos primários e secundários

Efeito observavel: aquisicao de insumo magico do host e itens comuns. Entradas de scroll usam `irons_spellbooks:scroll` com funcao `irons_spellbooks:randomize_spell`; `quality` e o intervalo publicado ao randomizador, nao nivel fixo. `poor ink`, `decent ink`, `basic curios` e `all focuses` apontam para tabelas `irons_spellbooks:magic_items/...`; `arcane essence` e `blank rune` sao itens do host. Não há spell ID fixo em nenhuma das quinze tabelas.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas registra/envia recursos ou agencia o encontro.

## 4. Parâmetros e fórmulas exatas

| Tabela | Parametros de aquisicao verificados |
|---|---|
| `castle_loot` | poor ink 0-2 rolagens, chance de pool 0,5; basic curios 1 rolagem, chance 0,2; 5-9 rolagens comuns e 1 de equipamento |
| `castle_loot_magic` | arcane essence 2 rolagens de 2-5; scroll 1-2 com quality 0,1-0,4; poor ink 2-3 com chance 0,3; curios 1 com chance 0,4 |
| `castle_loot_magic_rare` | essence 1 rolagem de 4-10; scroll 1-2 com quality 0,3-0,8; blank rune chance 0,4; all focuses 1-2 com chance 0,5; curios chance 0,4; decent ink 2-3 |
| `generic/beetroot` | 2-5 rolagens: beetroot peso 7 contagem 2-8, soup peso 4, vazio peso 5 |
| `generic/consumables` | 4-8 rolagens de comida, municao, carvao e iluminacao; vazio peso 10 |
| `generic/prison` | 2-6 comuns; segunda pool de 1: ferro peso 3, esmeralda 2, espada 2, scroll 0-0,4 peso 1, curios peso 1 |
| `tower_loot` | poor ink 0-1 com chance 0,3; 4-7 comuns e 1 de equipamento |
| `tower_loot_magic` | scroll 1-2 com quality 0-0,6 e chance 0,4; poor ink 0-2; curios 0-1 com chance 0,25; essence peso 6, contagem 2-6 |
| sete `watchtower/<material>` | essence peso 5 contagem 1-3; scroll 1-2 quality 0-0,5 chance 0,25; poor ink 0-2; curios 1 com chance 0,2; 7 comuns e 1 equipamento (arco/besta/luneta 3/2/1) |
Chance de pool e teste da pool, nao conversao automatica em garantia por prédio; pesos competem com outras entradas e com vazio, quando presente.

Todos os valores acima são **construídos** no bytecode ou gravados nos recursos do JAR; não são garantia de spawn, frequência observada em jogo, cooldown ou preço efetivo.

## 5. Grafo técnico e consumidores

Cadeia: template NBT -> `minecraft:chest` -> loot table Acolyte -> entradas `irons_spellbooks:*` e vanilla -> funcao `randomize_spell` do host. As sete tabelas watchtower divergem apenas em comida/madeira local. Sem hook Black Arcana na main.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detem a politica de encontro, os pools e os marcadores; Iron's mantem a identidade e resolucao de magias, scrolls e recompensas de seu namespace. O estado relevante vive em NBT de template/marcador, em campos de block entity ou em registries de bootstrap; nao ha SavedData, sincronizacao ou caster proprio nesta superficie.

## 7. Interoperabilidade e design de perks

Pontos observaveis sao IDs, caminhos de recurso, constantes, PCs e contagens de marcador documentados - nao sao hooks homologados. Nao converter tentativa de spawn em garantia, qualidade de scroll em nivel fixo ou peso de pool em probabilidade de magia. `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha, todos presentes no JAR SHA-exato:

- `data/acolyte/loot_table/chests/castle/castle_loot.json`
- `data/acolyte/loot_table/chests/castle/castle_loot_magic.json`
- `data/acolyte/loot_table/chests/castle/castle_loot_magic_rare.json`
- `data/acolyte/loot_table/chests/generic/beetroot.json`
- `data/acolyte/loot_table/chests/generic/consumables.json`
- `data/acolyte/loot_table/chests/generic/prison.json`
- `data/acolyte/loot_table/chests/tower/tower_loot.json`
- `data/acolyte/loot_table/chests/tower/tower_loot_magic.json`
- `data/acolyte/loot_table/chests/watchtower/acacia_watchtower.json`
- `data/acolyte/loot_table/chests/watchtower/birch_watchtower.json`
- `data/acolyte/loot_table/chests/watchtower/dark_oak_watchtower.json`
- `data/acolyte/loot_table/chests/watchtower/jungle_watchtower.json`
- `data/acolyte/loot_table/chests/watchtower/mangrove_watchtower.json`
- `data/acolyte/loot_table/chests/watchtower/oak_watchtower.json`
- `data/acolyte/loot_table/chests/watchtower/spruce_watchtower.json`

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
