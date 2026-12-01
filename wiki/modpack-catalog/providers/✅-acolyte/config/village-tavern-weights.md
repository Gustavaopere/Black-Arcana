# Village tavern weights — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico autorizado em [dossiê §1](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes: net.raptorzizi.acolyte.config.ModCommonConfigs; net.raptorzizi.acolyte.worldgen.ModVillageAddition
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Família de **dez inteiros `COMMON`** no arquivo `acolyte-common.toml`. Todas as dez opções têm intervalo inclusivo **1–100**; não existe peso zero autorizado pelo spec. Para desativar a adição, use `pool=disabled` em [Placement](village-tavern-placement.md), não um peso zero.

| Chave TOML | Field de `ModCommonConfigs` | Default | Registro `<clinit>()V`, PCs | Leitura de `ModVillageAddition`, PCs |
|---|---|---:|---|---|
| `tavern_placement.plains.streets_weight` | `PLAINS_TAVERN_STREETS_WEIGHT` | 3 | 77–94 | 61–70 |
| `tavern_placement.plains.houses_weight` | `PLAINS_TAVERN_HOUSES_WEIGHT` | 12 | 97–115 | 73–82 |
| `tavern_placement.desert.streets_weight` | `DESERT_TAVERN_STREETS_WEIGHT` | 3 | 157–174 | 105–114 |
| `tavern_placement.desert.houses_weight` | `DESERT_TAVERN_HOUSES_WEIGHT` | 12 | 177–195 | 117–126 |
| `tavern_placement.taiga.streets_weight` | `TAIGA_TAVERN_STREETS_WEIGHT` | 3 | 237–254 | 149–158 |
| `tavern_placement.taiga.houses_weight` | `TAIGA_TAVERN_HOUSES_WEIGHT` | 12 | 257–275 | 161–170 |
| `tavern_placement.savanna.streets_weight` | `SAVANNA_TAVERN_STREETS_WEIGHT` | 3 | 317–334 | 193–202 |
| `tavern_placement.savanna.houses_weight` | `SAVANNA_TAVERN_HOUSES_WEIGHT` | 12 | 337–355 | 205–214 |
| `tavern_placement.snowy.streets_weight` | `SNOWY_TAVERN_STREETS_WEIGHT` | 3 | 397–414 | 237–246 |
| `tavern_placement.snowy.houses_weight` | `SNOWY_TAVERN_HOUSES_WEIGHT` | 12 | 417–435 | 249–258 |

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

`ModVillageAddition.addNewVillageBuilding(Lnet/neoforged/neoforge/event/server/ServerStartingEvent;)V` lê cada valor e entrega a `addTavern(Lnet/minecraft/core/Registry;Lnet/minecraft/core/Registry;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;II)V`. Os PCs 120–193 escolhem o destino conforme [Placement](village-tavern-placement.md). Nenhum destino é criado quando `pool=disabled`; os pesos não são lidos nesse ramo. Sem gatilho de jogador ou custo: é configuração de worldgen no início do servidor.

## 3. Efeitos primários e secundários

O peso de rua é aplicado ao template `acolyte:streets/<bioma>_tavern_01`; o de casa a `acolyte:tavern/houses/tavern_<bioma>`. `addBuildingToPool(Lnet/minecraft/core/Registry;Lnet/minecraft/core/Registry;Lnet/minecraft/resources/ResourceLocation;Ljava/lang/String;I)V` @48–118 insere o peso no pool runtime e na lista de entradas ponderadas; um pool de destino ausente é ignorado @11–28. O peso é **relativo** às demais entradas, não uma chance absoluta de taverna em uma vila.

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas constrói a configuração ou a `MerchantOffer`.

## 4. Parâmetros e fórmulas exatas

Intervalo inclusivo **1–100** em todas as dez opções (`defineInRange(...III)` @91/112, 171/192, 251/272, 331/352, 411/432). Defaults: 3 para streets e 12 para houses, em cada um dos cinco biomas. `addTavern` @120–193 e `addBuildingToPool` @48–118 consomem os valores. N/A para dano, cooldown, AOE e duração.

Todos os valores acima são **construídos** no bytecode; não são preço efetivo de menu, frequência observada em jogo nem cooldown.

## 5. Grafo técnico e consumidores

`net/raptorzizi/acolyte/config/ModCommonConfigs.<clinit>()V` @77–435 fixa os dez `IntValue`s. `ModVillageAddition.addNewVillageBuilding(ServerStartingEvent)` lê os fields @61–258 e chama `addTavern`; `addBuildingToPool` @11–118 insere entrada ponderada com elemento legacy, projeção rígida e processador vazio @0–46. A cadeia para no pool de registry do Minecraft; sem consumidor Black Arcana na `main`.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte controla este contexto de encontro/configuração; Iron's mantém a identidade e resolução de magias, scrolls e recompensas de seu namespace. O estado é o TOML `COMMON` e a lista de entradas ponderadas em memória; não há NBT, owner, sincronização ou persistência própria. A validação dos números não demonstra frequência real em vilas geradas nem compatibilidade com outros modificadores.

## 7. Interoperabilidade e design de perks

Pontos observáveis: chaves, defaults, intervalo 1–100 e os PCs de inserção no pool. Não usar peso de worldgen como probabilidade de spawn de NPC, loot ou perk; não homologar hook mutador. `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`. `provider_universe_closed=false`.

Pontos observáveis são classes, descritores, PCs e constantes documentados — não são hooks homologados.

## 8. Validação e pendências

`NOT_TESTED`: frequência real em vilas, reload em jogo, pools ausentes, compatibilidade com datapacks/outros mods, dois jogadores e proteção. Verificação SHA-exata: `<clinit>` @77–435, leitura @61–258, `addTavern` @120–193, `addBuildingToPool` @11–118. [Dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §3.

Auditoria SHA-exata (2026-11-30): segunda leitura própria de PCs e constantes com `javap -p -s -c -constants` no JAR `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Classe(s), método(s), opções TOML e IDs provados no JAR SHA-exato. | [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §1–4 |
| Comportamento | Seleção, oferta/config e consumidor verificados no bytecode, sem efeito de produto aplicado. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Constantes, intervalos, fórmulas e PCs listados na seção 4 e no dossiê. | Esta ficha, seção 4; [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §3–4 |
| Alvo, área, duração | N/A — superfície de config/fábrica sem alvo, AOE ou duração próprios. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | Custo-base em Demon/Dark Horn, usos e XP construídos; sem XP de perk ou Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Acolyte (seleção/preço/config) vs. host (produtos) vs. vanilla (merchant); sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e ZIP SHA-exatos; runtime, config efetiva e QA pendentes. | [dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
