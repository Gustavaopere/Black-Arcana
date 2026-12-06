# `systems/gamerules` — gamerules de spawning — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmos tamanho, SHA-1 e SHA-256 do publisher (`1534642 / 8098233`); a leitura do JAR físico autorizado é evidência suplementar em [EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md) §1. Gate canônico: `installed_artifact_identity=NOT_VERIFIED`.
- Classe: `ModGameRules`, `ModUtils`, `DemonSpawnMarkerBlockEntity`, `TavernSpawnMarkerBlockEntity`, `HornMerchantSpawner`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

Fonte: [dossiê SHA-exato](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md), [contratos binários](../BINARY-CONTRACTS-1.0.3.md) e [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json). Cada PC é um localizador no dump `javap -p -c -s -constants` do JAR pinado (SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df`); nenhum corpo de método, disassembly ou asset é reproduzido. O conflito publisher ARR / TOML MIT segue sem inferência de licença.

## 1. Identidade e proveniência

Cinco gamerules booleanas de categoria `SPAWNING`; **default publisher: `true` para todas**. Os defaults do registro não provam os valores salvos no mundo.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `ModGameRules.<clinit>()V` | PCs 0–75: cinco `GameRules$BooleanValue.create(true)` + `register`. |
| S2 | `ModGameRules.init()V` | PC 0; chamado pelo construtor de `AcolyteMod` no PC 4. |
| S3 | `DemonSpawnMarkerBlockEntity.tick(...)` | PCs 23–29: `getGameRules` + `getBoolean(ALLOW_DEMON_STRUCTURE_SPAWNING)`; método até PC 251. |
| S4 | `TavernSpawnMarkerBlockEntity.tick(...)` | PCs 58–64: `getGameRules` + `getBoolean(ALLOW_HUMAN_STRUCTURE_SPAWNING)`; até PC 145. |
| S5 | `HornMerchantSpawner.tick(ServerLevel,ZZ)I` | PCs 37–43: `getGameRules` + `getBoolean(ALLOW_HORN_MERCHANT_SPAWNING)`; até PC 74. |
| S6 | `ModUtils.checkDemonSpawnRules(...)` | PCs 15–28: gate da regra natural; method ends PC 86. |
| S7 | `ModUtils.checkHumanSpawnRules(...)` | PCs 15–28: gate da regra natural; method ends PC 111. |

## 2. Ativação, causalidade e condições

As duas regras de estruturas bloqueiam somente os ticks dos marcadores correspondentes. O helper `DemonSpawner.spawnRandom` não consulta essas regras; `HumanSpawner.spawnRandom` também não, inclusive quando usado por ovo de spawn. A regra do Horn Merchant é lida depois da redefinição de seu timer. As duas regras naturais são consultadas pelo predicado apenas quando o accessor é uma instância de `ServerLevel` (`instanceof` PC 1, casts e leitura da gamerule nos PCs 7–24, early return `false` nos PCs 27–28); o restante do predicado está em [Demon spawning](../encounters/demon-spawning.md) e [Human spawning](../encounters/human-spawning.md). Não inferir que as cinco regras removem entidades existentes, bloqueiam toda criação por comando/ovo ou desativam a geração dos prédios.

## 3. Efeitos primários e secundários

Efeito observado: quando a regra relevante é lida como `false`, o consumidor correspondente interrompe sua ramificação (predicado natural devolve `false`; tick de marcador não prossegue com o spawn estrutural; tick de Horn Merchant não completa sua ramificação). Não há emissão de dano, cura, status, projectile ou som por esta leitura. Os valores lidos são do estado da gamerule no mundo em execução, não os defaults declarados; `physical_qa=NOT_TESTED`.

## 4. Parâmetros e fórmulas exatas

| Nome exato da regra | Field de `ModGameRules` | Registro `<clinit>()V` | Consumidor observado |
|---|---|---|---|
| `allowDemonStructureSpawning` | `ALLOW_DEMON_STRUCTURE_SPAWNING` | PCs 0–12 | `DemonSpawnMarkerBlockEntity.tick`, leitura PCs 23–29 |
| `allowHumanStructureSpawning` | `ALLOW_HUMAN_STRUCTURE_SPAWNING` | PCs 15–27 | `TavernSpawnMarkerBlockEntity.tick`, leitura PCs 58–64 |
| `allowHornMerchantSpawning` | `ALLOW_HORN_MERCHANT_SPAWNING` | PCs 30–42 | `HornMerchantSpawner.tick`, leitura PCs 37–43 |
| `allowDemonNaturalSpawning` | `ALLOW_DEMON_NATURAL_SPAWNING` | PCs 45–57 | `ModUtils.checkDemonSpawnRules`, gate PCs 15–28 |
| `allowHumanNaturalSpawning` | `ALLOW_HUMAN_NATURAL_SPAWNING` | PCs 60–72 | `ModUtils.checkHumanSpawnRules`, gate PCs 15–28 |

Todas as cinco usam `GameRules$Category.SPAWNING` e `BooleanValue.create(true)` no `<clinit>()`. O descritor dos predicados é `(Lnet/minecraft/world/entity/EntityType;Lnet/minecraft/world/level/ServerLevelAccessor;Lnet/minecraft/world/entity/MobSpawnType;Lnet/minecraft/core/BlockPos;Lnet/minecraft/util/RandomSource;)Z`. Correção da segunda leitura crítica: a documentação anterior citava `PCs 0–28` para os dois predicados naturais; o gate real está nos PCs 15–28 e os métodos terminam em 86 e 111 respectivamente.

## 5. Grafo técnico e consumidores

Cadeia: `AcolyteMod` (constructor PC 4) → `ModGameRules.init()` → `GameRules.register` → estado da gamerule no `ServerLevel` → consumidores acima → spawn natural/estrutural. Iron's mantém a identidade e resolução de spells, scrolls e recompensas de seu namespace. Consumidores adicionais podem existir em recursos/datapacks não auditados; esta ficha registra os consumidores observados no dump SHA-exato.

## 6. Autoria, estado e persistência

Acolyte detém registro, nomes, defaults e leituras; Minecraft detém `GameRules`, persistência do mundo e o estado da regra. Nenhum setter, comando, sincronização customizada, NBT próprio, jogo de servidor dedicado ou alteração de valor é implementado nestas classes. A observação do JAR não valida um ponto mutador para Black Arcana.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | Cinco chaves `SPAWNING`; não criar identify duplicada nem tratar default como estado salvo. |
| Targeting / proteção | Sem alvo de ataque; não substitui políticas de proteção nem prova bypass. |
| Dano / cura / atributos | N/A: somente gates booleanos de spawn. |
| Custos / casting / mana | N/A: sem custo, mana ou XP nesta superfície. |
| Delay / cooldown / recast | N/A: leitura de estado, não cooldown nem recast. |
| Movimento / animação | N/A. |
| Persistência / multiplayer | Estado pertence ao mundo/Minecraft; servidor dedicado e multiplayer `NOT_TESTED`. |
| Eventos / Mastery / exatamente uma liquidação | Nenhum evento local ou liquidação de perk homologado; não premiar Mastery por gamerule. |

## 8. Validação e pendências

Resolvido no dump SHA-exato: S1–S7. A segunda leitura crítica corrigiu os PCs dos predicados naturais para 15–28 e confirmou os PCs de leitura nos consumidores estruturais/merchant. Nenhum hook mutador homologado.

`NOT_TESTED`: valores efetivos salvos no mundo, comportamento em servidor dedicado, criação por comando/ovo, remoção de entidades, geração de prédios e qualquer integração com proteção/perks.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Cinco chaves, categoria SPAWNING, default true e PCs de registro. | §1; dossiê §3 |
| Comportamento | Leituras `getBoolean` nos cinco consumidores lidas em bytecode. | Esta ficha, §§2–3 |
| Parâmetros e escala | Nomes exatos, fields, PCs de registro e consumidor; predicados até 86/111. | Esta ficha, §4 |
| Alvo, área, duração | N/A: gates booleanos, sem raio ou duração. | Esta ficha, §§2–4 |
| Custos e aprendizagem | N/A: sem mana, XP ou custo. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (registro/leitura) → Minecraft GameRules; sem hook homologado. | Esta ficha, §§5–6 |
| Grau de validação | Bytecode SHA-exato com correção de PCs; estado salvo e QA físico pendentes. | Dossiê §3 |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`, `perk_certification=NOT_CERTIFIED`, `installed_artifact_identity=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
