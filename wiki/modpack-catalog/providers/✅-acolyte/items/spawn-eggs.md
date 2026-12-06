# `spawn-eggs` — ovos de spawn (10 IDs agrupados) — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmos tamanho, SHA-1 e SHA-256 do publisher (`1534642 / 8098233`); a leitura do JAR físico autorizado é evidência suplementar em [EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §1. Gate canônico: `installed_artifact_identity=NOT_VERIFIED`.
- Classe: `net.neoforged.neoforge.common.DeferredSpawnEggItem`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

Fonte: [dossiê SHA-exato](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md), [contratos binários](../BINARY-CONTRACTS-1.0.3.md) e [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json). Cada PC é um localizador no dump `javap -p -c -s -constants` do JAR pinado (SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df`); nenhum corpo de método, disassembly ou asset é reproduzido. O conflito publisher ARR / TOML MIT segue sem inferência de licença.

## 1. Identidade e proveniência

- Esta ficha agrupa **10 registros independentes de item** (8 ovos `DeferredSpawnEggItem` do tipo `net.neoforged.neoforge.common.DeferredSpawnEggItem` e 2 itens custom que também spawnam entidades: `demon_spawn_egg` via `ModItemsRegistry$1` e `human_spawn_egg` via `ModItemsRegistry$2`). IDs, suppliers, cores e PCs estão na tabela abaixo; todos pertencem a `acolyte` e ao JAR pinado.
- Tradução `item.acolyte.<id>` presente em `assets/acolyte/lang/en_us.json` para os 10 IDs; as descrições funcionais aqui são interpretação técnica própria, não texto oficial.

| ID | Supplier | Entidade / classe | Cores primária / secundária | Registro |
|---|---|---|---|---|
| `demon_mage_spawn_egg` | `lambda$static$21` | `DEMON_MAGE` | `10196108 / 5657425` | PC 359 |
| `demon_warrior_spawn_egg` | `lambda$static$22` | `DEMON_WARRIOR` | `10196108 / 5657425` | PC 376 |
| `demon_archer_spawn_egg` | `lambda$static$23` | `DEMON_ARCHER` | `10196108 / 5657425` | PC 393 |
| `demon_spawn_egg` | `lambda$static$24` | `ModItemsRegistry$1` | N/A — item custom | PC 410 |
| `human_mage_spawn_egg` | `lambda$static$25` | `HUMAN_MAGE` | `14396554 / 5657425` | PC 427 |
| `human_warrior_spawn_egg` | `lambda$static$26` | `HUMAN_WARRIOR` | `14396554 / 5657425` | PC 444 |
| `human_archer_spawn_egg` | `lambda$static$27` | `HUMAN_ARCHER` | `14396554 / 5657425` | PC 461 |
| `human_spawn_egg` | `lambda$static$28` | `ModItemsRegistry$2` | N/A — item custom | PC 478 |
| `horn_merchant_spawn_egg` | `lambda$static$29` | `HORN_MERCHANT` | `4083067 / 16448250` | PC 495 |
| `lieutenant_spawn_egg` | `lambda$static$30` | `LIEUTENANT` | `1710638 / 11674146` | PC 512 |

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `ModItemsRegistry.<clinit>()V` | PC 359–520: `String <id>` + `DeferredRegister$Items.register` para os 10 IDs |
| S2 | `ModItemsRegistry.lambda$static$21..23/25..27/29..30();` | PC 0–22: `DeferredSpawnEggItem`, holder de `ModEntityRegistry`, duas `int`, `ItemPropertiesHelper.material()`, `Properties.stacksTo(64)` |
| S3 | `ModItemsRegistry.lambda$static$24/$28();` | PC 0–14: `Item$Properties` padrão e instância de `ModItemsRegistry$1`/`$2` |
| S4 | `ModItemsRegistry$1.useOn(UseOnContext)` | PC 0–67: `getLevel`, `getClickedPos`, `getClickedFace`, `BlockPos.relative`, `DemonSpawner.spawnRandom`, `getPlayer().isCreative()`, `shrink(1)`, `SUCCESS`/`sidedSuccess` |
| S5 | `ModItemsRegistry$2.useOn(UseOnContext)` | PC 0–67: equivalente com `HumanSpawner.spawnRandom` |
| S6 | `DemonSpawner.spawnRandom(ServerLevel,BlockPos)` | PC 0–163: `nextInt(3)` + `lookupswitch` (0→arqueiro, 1→guerreiro, default→mago), `create`, `moveTo`, `finalizeSpawn(...,STRUCTURE,...)`, `addFreshEntity` |
| S7 | `HumanSpawner.spawnRandom(ServerLevel,BlockPos)` | PC 0–163: equivalente com `HUMAN_ARCHER`/`HUMAN_WARRIOR`/`HUMAN_MAGE` |

## 2. Ativação, causalidade e condições

Os 8 ovos `DeferredSpawnEggItem` usam o comportamento vanilla/NeoForge de ovo de spawn: `useOn` pertence ao host e consulta o holder `Supplier` registrado. Acolyte **declara** o holder, as duas cores (decorativas) e `stacksTo(64)`; o resultado da tentativa de spawn é do host e permanece `physical_qa=NOT_TESTED`.

Os 2 itens custom (`demon_spawn_egg` via `ModItemsRegistry$1`, `human_spawn_egg` via `ModItemsRegistry$2`) implementam `useOn` explicitamente. A cadeia observada é: obter `Level` e `clickedPos`/`clickedFace`, calcular `BlockPos.relative(face)` (PC 18–25), chamar `DemonSpawner.spawnRandom`/`HumanSpawner.spawnRandom` com o `ServerLevel` (PC 31), consultar `getPlayer().isCreative()` (PC 36–39), e, fora do modo criativo, chamar `getItemInHand().shrink(1)` (PC 46–50). O ramo servidor devolve `InteractionResult.SUCCESS` (PC 53–56); o ramo cliente devolve `InteractionResult.sidedSuccess(level.isClientSide)` (PC 58–67).

**Guarda observada:** `getPlayer()` é chamado sem verificação de `null`; não há guarda explícita para uso sem jogador (por exemplo, dispenser). Isto é uma descrição do bytecode, não uma conclusão sobre exceção em runtime. Também não há verificação de bloqueio substituível, permissão de terra, quantidade de spawn, filtro de bioma ou cancelamento neste `useOn`. As cores e `stacksTo(64)` pertencem somente aos 8 ovos padrão; os 2 itens custom usam `Item$Properties` padrão (`lambda$static$24/$28`).

`DemonSpawner.spawnRandom` e `HumanSpawner.spawnRandom` sorteiam `nextInt(3)` (`iconst_3` em PC 4): 0→arqueiro (PC 40), 1→guerreiro (PC 59), valor restante→mago (PC 78, ramo `default`). Se `EntityType.create` devolver `null`, o método devolve `null` (PC 99–100). Caso contrário posiciona com `moveTo(x+0.5, y, z+0.5, random*360, 0)` (PC 101–138), chama `finalizeSpawn` com `getCurrentDifficultyAt`, `MobSpawnType.STRUCTURE` e `null` (PC 145–152), adiciona com `addFreshEntity` (PC 158) e devolve a entidade (PC 163).

## 3. Efeitos primários e secundários

Efeito declarado: criação e spawn de uma entidade Acolyte no bloco adjacente à face clicada (2 itens custom) ou o efeito nativo de ovo de spawn do host (8 ovos padrão). Arquetipos, estatísticas e equipamento da entidade pertencem ao pipeline de arquétipo e às fichas de entidade; esta ficha não documenta dano, IA ou loot da entidade.

Consumo: `shrink(1)` apenas no ramo servidor dos 2 itens custom e somente quando `getPlayer().isCreative()` é falso. Não háshrink local nos 8 ovos padrão (o consumo é do host). `spawnRandom` é uma **tentativa** de spawn aceita somente se `create` devolver não-nulo e `addFreshEntity` for chamada; o resultado em jogo é `physical_qa=NOT_TESTED`. Não há dano, cura, status, projétil, AOE, teleporte, knockback ou alteração de bloco nesta classe de item.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Contagem de IDs | 10 (8 `DeferredSpawnEggItem` + 2 itens custom) |
| Cores demônio | `10196108` primária, `5657425` secundária (`lambda$static$21–23`) |
| Cores humano | `14396554` primária, `5657425` secundária (`lambda$static$25–27`) |
| Cor `horn_merchant` | `4083067` / `16448250` (`lambda$static$29`) |
| Cor `lieutenant` | `1710638` / `11674146` (`lambda$static$30`) |
| Propriedades dos ovos padrão | `ItemPropertiesHelper.material()` + `Properties.stacksTo(64)` (`bipush 64`, PC 14–16) |
| Propriedades dos itens custom | `new Item$Properties()` sem helper e sem `stacksTo` (`lambda$static$24/$28`, PC 0–14) |
| Posição de spawn | `clickedPos.relative(clickedFace)` (PC 18–25) |
| Direção / rotação | `moveTo(x+0.5d, y, z+0.5d, random.nextFloat()*360.0f, 0.0f)` (PC 101–138) |
| Tipo de spawn | `MobSpawnType.STRUCTURE` em `finalizeSpawn` (PC 148) |
| Sorteado | `nextInt(3)`: 0 arqueiro, 1 guerreiro, demais mago (PC 4–12, 40/59/78) |
| Consumo | `shrink(1)` somente se `!getPlayer().isCreative()` (PC 36–50) |

As cores são inteiros passados ao construtor de `DeferredSpawnEggItem`; não são dano, cura ou probabilidade. `nextInt(3)` não é uma taxa determinística por entidade, e o sorteado não é convertido em multiplicador aqui.

## 5. Grafo técnico e consumidores

Cadeia: `ModItemsRegistry.<clinit>` → `lambda$static$21..30` → `DeferredSpawnEggItem` ou `ModItemsRegistry$1/$2` → `useOn` → `DemonSpawner`/`HumanSpawner.spawnRandom` → `ModEntityRegistry` → `EntityType.create` → `moveTo`/`finalizeSpawn`/`addFreshEntity`. Os 10 IDs têm entrada em `assets/acolyte/lang/en_us.json` e aparecem em tabelas/loot e comércio conforme as fichas de entidade; nenhum consumidor Black Arcana foi acrescentado na `main`. O vínculo ovo→entidade é o holder registrado, não uma segunda identidade de spawn.

## 6. Autoria, estado e persistência

Acolyte detém o registro dos IDs, as cores, o `useOn` custom, o sorteio e a decisão de spawn; NeoForge detém `DeferredSpawnEggItem`; Minecraft detém `EntityType.create`, `finalizeSpawn`, `addFreshEntity`, inventário e liquidação de stack. Owner/caster lógico é o `Player` de `UseOnContext` (quando presente); a entidade criada não herda NBT deste item e nenhum componente, packet, sincronização, serializer ou divergência save/memória é escrito aqui. O `spawnRandom` devolve a entidade criada ao chamador, que descarta o valor (`pop` implícito no fluxo de `useOn`). Não há ticking próprio nem mudança de dimensão nesta ficha.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | Cada ID é um item distinto; os 2 itens custom não são ovos `DeferredSpawnEggItem`. Não criar identify duplicada nem confundir ovo com entidade. |
| Targeting / proteção | Alvo é o bloco adjacente à face clicada; sem raio, filtro de entidade, veto de proteção ou verificação de bioma neste `useOn`. |
| Dano / cura / atributos | N/A: nenhum dano, cura ou atributo; cores são apenas apresentação do ovo. |
| Custos / casting / mana | Uma unidade da stack nos 2 itens custom quando `!isCreative()`; sem mana/XP/perk local. Ovo padrão liquida no host. |
| Delay / cooldown / recast | Nenhum cooldown explícito; `shrink(1)` limita usos por stack. Não criar recast automático observando `spawnRandom`. |
| Movimento / animação | N/A: sem animação própria; `moveTo` aplica posição e rotação iniciais da entidade. |
| Persistência / multiplayer | Sem NBT/packet próprios; `ServerLevel` no ramo servidor. Relog, morte e multiplayer **NÃO TESTADOS**. |
| Eventos / Mastery / exatamente uma liquidação | Um `useOn` e no máximo um `shrink(1)` por uso; sem evento local. Não premiar Mastery por spawnar. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Resolvido no dump SHA-exato (SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df`): S1–S7 e as checagens do [dossiê](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §3. A segunda leitura crítica confirmou as 10 cores/IDs, `bipush 64`, `BlockPos.relative`, `getPlayer()` sem guarda de null, `shrink(1)`, os dois ramos de `InteractionResult`, o `lookupswitch` de `nextInt(3)` e `MobSpawnType.STRUCTURE`. Nenhum hook mutador foi homologado.

`NOT_TESTED`: conferir o hash instalado, uso em servidor dedicado, criativo/sobrevivência, dispenser/sem jogador, bloqueios substituíveis, resultado de `addFreshEntity`, equipamento e estatísticas da entidade spawned, multiplayer e uma única liquidação de stack por uso.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | 10 IDs, classes, suppliers, cores e holders no dump SHA-exato. | §1; [dossiê](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | `useOn`, `spawnRandom` e os dois ramos de `InteractionResult` lidos em bytecode. | Esta ficha, §§2–3 |
| Parâmetros e escala | `10196108/5657425`, `14396554/5657425`, `4083067/16448250`, `1710638/11674146`, `stacksTo(64)`, `nextInt(3)`, `STRUCTURE`. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Bloco adjacente à face; sem raio; sem duração de efeito ativo. | Esta ficha, §§2–4 |
| Custos e aprendizagem | `shrink(1)` nos 2 itens custom fora do criativo; sem mana/XP/perk local. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (item/sorteio) → NeoForge (`DeferredSpawnEggItem`) → vanilla (`EntityType`/spawn). | Esta ficha, §§5–7 |
| Grau de validação | Bytecode SHA-exato; spawn real, QA físico e hook pendentes. | [dossiê](../EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) §3–4 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
