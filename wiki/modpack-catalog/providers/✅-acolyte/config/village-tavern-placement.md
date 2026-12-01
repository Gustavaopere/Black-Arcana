# Village tavern placement — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico autorizado em [dossiê §1](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) (evidência suplementar; gate de escopo publisher permanece `installed_artifact_identity=NOT_VERIFIED`; comparação física exata confirmada como evidência suplementar)
- Classes: net.raptorzizi.acolyte.config.ModCommonConfigs; net.raptorzizi.acolyte.worldgen.ModVillageAddition
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Família de **cinco opções `COMMON`** no arquivo `acolyte-common.toml`; nenhuma opção de magia, dano, mana ou recrutamento nesta família. Cada chave `tavern_placement.<bioma>.pool` aceita literalmente `streets`, `houses`, `both` ou `disabled`, com default `streets` para os cinco biomas; a comparação em `isValidPool(Ljava/lang/Object;)Z` @0–29 é exata.

| Chave TOML | Field de `ModCommonConfigs` | Registro `<clinit>()V`, PCs | Leitura no consumidor, PCs |
|---|---|---|---|
| `tavern_placement.plains.pool` | `PLAINS_TAVERN_POOL` | 45–74 | 52–58 |
| `tavern_placement.desert.pool` | `DESERT_TAVERN_POOL` | 125–154 | 96–102 |
| `tavern_placement.taiga.pool` | `TAIGA_TAVERN_POOL` | 205–234 | 140–146 |
| `tavern_placement.savanna.pool` | `SAVANNA_TAVERN_POOL` | 285–314 | 184–190 |
| `tavern_placement.snowy.pool` | `SNOWY_TAVERN_POOL` | 365–394 | 228–234 |

Artefato publisher `acolyte-1.0.3.jar`, CurseForge file `8098233` / Modrinth `r0BSsxdc`; [dossiê SHA-exato](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) e [contratos e proveniência](../BINARY-CONTRACTS-1.0.3.md). Publisher ARR vs. TOML MIT: conflito registrado, sem inferir licença de redistribuição.

## 2. Ativação, causalidade e condições

O consumidor é `ModVillageAddition.addNewVillageBuilding(Lnet/neoforged/neoforge/event/server/ServerStartingEvent;)V`, no início do servidor. `addTavern(Lnet/minecraft/core/Registry;Lnet/minecraft/core/Registry;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;II)V` decide o destino: @120–137 rua, @140–158 casa, @161–193 ambos; o caminho `disabled` chega ao retorno @196 sem adicionar construção. Cada opção é lida pelo field correspondente e passada como string; não há callback de jogador, permissão ou custo.

## 3. Efeitos primários e secundários

Efeito observável: inclusão dos templates de taverna nos pools de estruturas de vila `minecraft:village/<bioma>/streets` e `minecraft:village/<bioma>/houses`. A aplicação ocorre no `ServerStartingEvent`, portanto **não altera vilas já geradas**. O peso relativo de cada destino está em [Weights](village-tavern-weights.md) e os templates em [Village taverns](../encounters/village-taverns.md).

O efeito final do produto pertence ao Iron's/vanilla; esta superfície apenas constrói a configuração ou a `MerchantOffer`.

## 4. Parâmetros e fórmulas exatas

Valores aceitos: exatamente `streets` | `houses` | `both` | `disabled`; default `streets`. `isValidPool(Ljava/lang/Object;)Z` @0–29 valida a string por igualdade literal. `AcolyteMod.<init>` @77–98 registra `COMMON`. PCs de leitura e registro na tabela da seção 1; os PCs de seleção em `addTavern` são 120–193 e o retorno sem adição é @196. N/A para cooldown, AOE, dano e mana.

Todos os valores acima são **construídos** no bytecode; não são preço efetivo de menu, frequência observada em jogo nem cooldown.

## 5. Grafo técnico e consumidores

`ModCommonConfigs.<clinit>()V` @45–394 define os cinco `ConfigValue<String>` com `isValidPool`. `ModVillageAddition.addNewVillageBuilding(ServerStartingEvent)` lê os cinco fields e chama `addTavern(...)`; `addTavern` @120–193 seleciona rua/casa/ambos e @196 retorna sem adição. `addBuildingToPool(Registry,Registry,ResourceLocation,String,int)` @48–118 insere o template com elemento legacy, projeção rígida e processador vazio; pool ausente é ignorado @11–28. Cadeia para no registro de pools do Minecraft; sem consumidor Black Arcana na `main`.

Cadeia: superfície Acolyte → consumidor do host/vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém a política de encontro/configuração; Iron's mantém identidade e resolução de magias, scrolls e recompensas de seu namespace. O estado relevante é o TOML `COMMON` mais o pool de registry em memória no início do servidor; não há owner/caster, NBT próprio ou sincronização de rede nesta superfície. Datapacks podem substituir os templates e pesos; a ficha registra o comportamento do JAR, não uma configuração efetiva de pack.

## 7. Interoperabilidade e design de perks

Pontos observáveis: chaves TOML, `isValidPool`, os cinco fields e os ramos de `addTavern`. Não tratar um pool de vila como área de efeito, alvo de spell ou autorização de teleporte Black Arcana. Sem hook mutador homologado: `mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`. `provider_universe_closed=false`.

Pontos observáveis são classes, descritores, PCs e constantes documentados — não são hooks homologados.

## 8. Validação e pendências

`NOT_TESTED`: geração com registros efetivos, frequência real em vilas, compatibilidade com outros modificadores de vilas, reload em jogo, dois jogadores e proteção. Bytecode verificado no JAR SHA-exato: `isValidPool` @0–29, `<clinit>` @45–394, `addTavern` @120–196, `addBuildingToPool` @11–118. [Dossiê](../EXACT-1.0.3-CONFIG-ECONOMY-BYTECODE-CONTRACTS.md) §3.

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
