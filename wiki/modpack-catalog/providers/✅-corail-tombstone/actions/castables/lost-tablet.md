# Lost Tablet

## 1. Identidade
- **Mod**: Corail Tombstone (tombstone)
- **Versão do JAR analisado**: 9.5.6 (neoforge-1.21.1)
- **SHA-256 do JAR**: `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`
- **Classe principal**: `ovh.corail.tombstone.item.ItemLostTablet` (item registry name: `lost_tablet`)
- **SHA-256 da classe**: `4D426BF59541B633AB2039D9A8D9381C72F2403EB07FEBFFD5420A7872945541`
- **Hierarquia**: `ItemLostTablet` → `ItemGraveMagic` → `ItemCastableMagic` → `ItemGeneric`
- **Registro de item**: `ModItems.LOST_TABLET` → `tombstone:lost_tablet`
- **Enum de tipos**: `ItemLostTablet$Type` com 4 valores — `UNKNOWN` (0), `EXPLORATION` (1), `VILLAGE` (2), `TREASURE` (3)
- **Estado de catálogo**: ✅ **CERTIFICADO NÍVEL 2** — contrato técnico estático comprovado por bytecode SHA-exato.

## 2. Ativação e Condições
### 2.1 Elegibilidade (configuração)
- **Gate principal**: `SharedConfigTombstone.allowed_magic_items.allowLostTablet` (boolean, default `true`).
  - Evidência: construtor `ItemLostTablet()` linha 52 — `super("lost_tablet", SharedConfigTombstone.allowed_magic_items.allowLostTablet::get)`.
  - Se `false`, o item não é registrado (`ModItems` usa `ItemGeneric.create` com supplier condicional).
- **Configurações de busca** (todas em `ConfigTombstone.magic_item`):
  - `lostTabletSearchOutsideWorld` (boolean, default `true`) — permite buscar estruturas em outras dimensões.
  - `lostTabletSearchModdedStructure` (boolean, default `true`) — inclui estruturas de mods na busca de TREASURE.
  - `lostTabletDeniedStructures` (List<String>, default vazio) — ResourceLocations de estruturas proibidas para TREASURE.
  - `lostTabletDeniedWorlds` (List<String>, default vazio) — namespaces de dimensões proibidas para busca cross-world.

### 2.2 Despertar ("wake-up") — mecanismo passivo automático
- **Trigger**: `inventoryTick` a cada tick no servidor enquanto o item está no inventário de um `ServerPlayer` válido.
- **Pré-condições**: item não está "desperto" (`isWakeUp == false` ↔ `Type == UNKNOWN`).
- **Roll inicial** (primeiro tick): `Helper.RANDOM.nextInt(100) + EntityHelper.getPerkLevelWithBonus(player, ModPerks.archaeologist) * 10`.
  - Armazenado em `ModDataComponents.LOST_TABLET_ROLL_NO_SYNC` (Short, -1 = não rolado).
  - Perk **Archaeologist** (registro `ModPerks.archaeologist`) adiciona +10 por nível efetivo.
- **Cooldown de tentativa**:
  - Primeira espera: `TimeHelper.tickFromSecond(500 + RANDOM.nextInt(301))` → **500–800 segundos** (8m20s–13m20s).
  - Re-tentativa após falha (80% chance): `TimeHelper.tickFromSecond(1500 + RANDOM.nextInt(301))` → **1500–1800 segundos** (25m–30m).
  - Cooldown armazenado em `ModDataComponents.COOLDOWN_TIME_NO_SYNC` (Long, timestamp global).
  - Métodos: `getWakeUpCooldown` / `setWakeUpCooldown` (linhas 96–104).
- **Resolução da tentativa** (quando cooldown chega a 1 tick):
  - Chama `wakeUpMagic(player, stack, Type.get(roll))` (privado, linhas 108–186).
  - **Sucesso** (localização válida encontrada):
    - Define `LOST_TABLET_TYPE` (Short ordinal), `LOST_TABLET_ID` (String ResourceLocation), `LOCATION` (GlobalPos).
    - Remove `LOST_TABLET_ROLL_NO_SYNC`.
    - Dispara advancement conforme tipo: `find_lost_tablet_exploration` / `village` / `treasure`.
    - Envia `LangKey.MESSAGE_LOST_TABLET_WAKE_UP_SUCCESS`.
    - Retorna `true` → item fica "desperto" (`isWakeUp == true`).
  - **Falha** (20% chance via `RANDOM.nextInt(5) != 0` → 80% re-tenta, 20% falha definitiva):
    - Envia `LangKey.MESSAGE_LOST_TABLET_WAKE_UP_FAILED`.
    - `stack.shrink(1)` (consome 1 tablet).
    - Dropa `2–5` **Grave Dust** (`ModItems.grave_dust`, `Helper.RANDOM.nextInt(4) + 2`).
    - Dispara `grave_dust_from_breaking_tablet`.
    - Retorna `false` → item continua `UNKNOWN`, novo roll no próximo ciclo.

### 2.3 Uso ativo (após desperto)
- **Ação**: `use` (herdado de `ItemGraveMagic` → `ItemCastableMagic`) → inicia "casting" padrão do mod.
- **Pré-condição de uso**: `canEnchant` exige `isWakeUp(stack) == true` (linha 227–229).
- **Encantamento em túmulo** (`setEnchant` em `ISoulConsumer`):
  - Requer `isWakeUp == true`.
  - Custo: **1 alma** (`ConsumeResult.success(1)`).
  - Define `ENCHANTED = true` (DataComponent boolean).
  - Visual: `isFoil` retorna `ENCHANTED` (linha 235–237).
- **Execução do efeito** (`doEffects`, linhas 248–292):
  - Só roda no servidor (`ServerLevel`, `ServerPlayer`).
  - Valida `LOST_TABLET_ID` presente e `LOCATION != ORIGIN`.
  - Se `ConfigTombstone.general.teleportDim == false` e dimensão alvo ≠ atual → falha (`MESSAGE_TELEPORT_SAME_DIMENSION`).
  - Busca posição de spawn via `SpawnHelper.findStructurePlace(ResourceLocation.parse(id))`.
  - Se spawn inválido → falha (`MESSAGE_NO_SPAWN`, reset com cooldown 10 min).
  - **Sucesso**:
    - Cooldown global de item: 10 ticks (`EntityHelper.setGlobalItemCooldown`).
    - Remove `ENCHANTED`.
    - Atualiza `LOCATION` para spawn real encontrado.
    - Se `EXPLORATION` e bioma mudou, atualiza `LOST_TABLET_ID` para novo bioma.
    - Teleporta jogador via `Helper.teleport` (callback assíncrono).
    - Envia `MESSAGE_TELEPORT_SUCCESS`.
    - Dispara `use_lost_tablet`.
    - Retorna `true`.

### 2.4 Reset / Falha
- `resetStack` (linha 294–300): define cooldown **10 minutos** (`TimeHelper.tickFromMinute(10)`), remove `ENCHANTED`, `LOST_TABLET_TYPE`, `LOST_TABLET_ID`, `LOCATION`.
- Chamado em `doEffects` quando validação falha (localização inválida, dimensão bloqueada, spawn não encontrado).

## 3. Efeitos e Parâmetros
| Parâmetro | Valor / Fórmula | Fonte (classe:método:instrução) | Unidade / Notas |
|---|---|---|---|
| **Roll base** | `RANDOM.nextInt(100)` → 0–99 | `ItemLostTablet.inventoryTick:73` | Inteiro |
| **Bônus Archaeologist** | `perkLevel * 10` | `ItemLostTablet.inventoryTick:73` | +10 por nível |
| **Roll efetivo** | `base + bônus` (clamp implícito pelo `Type.get`) | `Type.get:0–27` | 0–99+ → mapeia para tipo |
| **Mapeamento Roll→Tipo** | `<40: EXPLORATION`, `40–69: VILLAGE`, `≥70: TREASURE` | `Type.get` bytecode offsets 1–24 | Limites hardcoded |
| **Cooldown inicial** | `500 + RANDOM.nextInt(301)` segundos | `ItemLostTablet.inventoryTick:79` | Ticks (20/tick) |
| **Cooldown re-tentativa** | `1500 + RANDOM.nextInt(301)` segundos | `ItemLostTablet.inventoryTick:84` | Ticks |
| **Cooldown reset falha uso** | `10` minutos | `ItemLostTablet.resetStack:295` | Ticks |
| **Cooldown global pós-uso** | `10` ticks | `ItemLostTablet.doEffects:276` | Ticks (0.5s) |
| **Custo de encantamento** | `1` alma | `ItemLostTablet.setEnchant:242` | Unidade de alma |
| **Grave Dust em quebra** | `2–5` (`nextInt(4)+2`) | `ItemLostTablet.inventoryTick:88` | Item count |
| **Offset EXPLORATION** | `nextGaussian()*5000 + 500` blocos X/Z | `ItemLostTablet.wakeUpMagic:116` | Blocos (aprox. ±5k) |
| **Offset VILLAGE/TREASURE** | `nextGaussian()*2000` blocos X/Z | `ItemLostTablet.wakeUpMagic:158` | Blocos (aprox. ±2k) |
| **Chance cross-world (TREASURE)** | `30%` (`nextFloat() < 0.3F`) | `ItemLostTablet.wakeUpMagic:152` | Probabilidade |
| **Chance falha definitiva wake-up** | `20%` (`nextInt(5) == 0`) | `ItemLostTablet.inventoryTick:83` | Probabilidade |

## 4. Alvos, Área e Forma
- **Alvo do teleporte**: o próprio jogador (`ServerPlayer` que ativou o uso).
- **Seleção de destino** (em `wakeUpMagic`):
  - **EXPLORATION**: posição aleatória gaussiana ~5000 blocos do jogador; bioma mais próximo vira alvo (`WorldHelper.getCloserValidPos` + `level.getBiome`).
  - **VILLAGE**: estrutura `VanillaStructures.VILLAGE` mais próxima de offset gaussiano ~2000 blocos (`WorldHelper.findNearestStructure`).
  - **TREASURE**: estrutura aleatória (vanilla ou modded conforme config) ≠ VILLAGE, não em `deniedStructures`, mais próxima de offset ~2000 blocos. Fallback para VILLAGE se nenhuma encontrada.
  - **Cross-world**: se `lostTabletSearchOutsideWorld` e (estrutura não existe no mundo atual OU 30% chance), sorteia dimensão válida via `getPossibleWorlds` (filtra ChunkByChunk, deniedWorlds, e mundos que contenham a estrutura/biomas).
- **Validação de spawn**: `SpawnHelper.findStructurePlace(structureRL)` — busca posição válida dentro/perto da estrutura alvo.
- **Sem área de efeito, projétil ou raio** — efeito é teleporte puntual do jogador.

## 5. Custos, Cooldowns e Recursos
| Recurso | Valor | Tipo | Evidência |
|---|---|---|---|
| **Alma (encantamento)** | 1 | Consumível (ISoulConsumer) | `setEnchant:242` → `ConsumeResult.success(1)` |
| **Durabilidade do item** | Não consome durabilidade no uso; consome 1 stack na falha definitiva de wake-up | ItemStack | `stack.shrink(1)` linha 87 |
| **Cooldown global (pós-teleporte)** | 10 ticks (0.5s) | Item cooldown | `EntityHelper.setGlobalItemCooldown(player, this, 10)` |
| **Cooldown interno wake-up** | 500–800s (inicial), 1500–1800s (re-tentativa), 600s (reset falha uso) | Timestamp global (`COOLDOWN_TIME_NO_SYNC`) | `TimeHelper.tickFromSecond/Minute` |
| **Roll persistido** | Short em `LOST_TABLET_ROLL_NO_SYNC` (não sincronizado cliente) | DataComponent | Linha 71–75, removido linha 170 |

## 6. Produtores e Consumidores (Cadeia Causal)
### 6.1 Produtores (quem cria/define estado)
- **Registro**: `ModItems.LOST_TABLET` → `ItemLostTablet()` construtor.
- **Roll inicial**: `inventoryTick` (server) → `Helper.RANDOM` + `EntityHelper.getPerkLevelWithBonus(player, ModPerks.archaeologist)`.
- **Tipo e localização**: `wakeUpMagic` → `Type.get(roll)`, `WorldHelper.getCloserValidPos` / `findNearestStructure`, `level.getBiome` / `VanillaStructures` / `WorldHelper.getRandomStructure`.
- **DataComponents escritos**:
  - `LOST_TABLET_TYPE` (Short ordinal) — linha 167
  - `LOST_TABLET_ID` (String RL) — linha 168
  - `LOCATION` (GlobalPos via `ModDataComponents.setLocation`) — linha 169
  - `ENCHANTED` (Boolean) — linha 241
  - `COOLDOWN_TIME_NO_SYNC` (Long timestamp) — linha 102, 295
- **Advancements**: `ModTriggers.find_lost_tablet_*` (linhas 173, 176, 179), `use_lost_tablet` (linha 289), `grave_dust_from_breaking_tablet` (linha 90).
- **Mensagens**: `LangKey.MESSAGE_LOST_TABLET_WAKE_UP_SUCCESS/FAILED`, `MESSAGE_TELEPORT_SUCCESS/FAILED/SAME_DIMENSION`, `MESSAGE_NO_SPAWN`.

### 6.2 Consumidores (quem lê/usa estado)
- **`isWakeUp`** (linha 223–225): lê `LOST_TABLET_TYPE` → `Type.byId` → `isUnknown()`.
- **`canEnchant`** (linha 227–229): exige `isWakeUp == true`.
- **`doEffects`** (linha 248–292): lê `LOST_TABLET_ID`, `LOCATION`, `ENCHANTED`, `LOST_TABLET_TYPE`.
- **`getLocationId`** (linha 212–221): lê `LOST_TABLET_ID` para tooltip.
- **`addTooltipInfo`** (linha 55–66): lê tipo, `LOST_TABLET_ID`, `LOCATION`, `ENCHANTED` para descrição.
- **`getType`** (linha 310–312): lê `LOST_TABLET_TYPE` → `Type.byId`.
- **`isEnchanted` / `isFoil`** (linha 231–237): lê `ENCHANTED`.
- **`SpawnHelper.findStructurePlace`** (linha 269): consome `LOST_TABLET_ID` (RL da estrutura/bioma).
- **`Helper.teleport`** (linha 287): consome `LOCATION` (GlobalPos) e dimensão alvo.

### 6.3 Integrações Externas Confirmadas
- **Perk Archaeologist** (`ModPerks.archaeologist`): bônus linear +10/nível no roll.
- **ConfigTombstone** (4 chaves magic_item + `general.teleportDim`): gates de comportamento.
- **VanillaStructures / WorldHelper**: resolução de estruturas e biomas vanilla e modded.
- **SpawnHelper**: posicionamento seguro dentro da estrutura.
- **GlobalClock**: timestamp unificado para cooldowns (`GlobalClock.INSTANCE.getTime(level)`).
- **CallbackHandler**: teleporte assíncrono via `addFastCallback`.
- **ISoulConsumer**: contrato de custo de alma (1) para encantamento em túmulo.
- **Advancements/Triggers**: 5 triggers stateless registrados em `ModTriggers`.

## 7. Autoria, Estado e Evidências
| Item | Detalhe |
|---|---|
| **Autor do mod** | Corail (ovh.corail.tombstone) |
| **Versão analisada** | 9.5.6 (neoforge-1.21.1) |
| **JAR físico** | `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **SHA-256 JAR** | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **SHA-256 classe principal** | `4D426BF59541B633AB2039D9A8D9381C72F2403EB07FEBFFD5420A7872945541` |
| **Ferramentas** | JDK 21 `javap -p -s -c`, Vineflower (apoio), Get-FileHash |
| **Data da auditoria** | 2026-12-17 |
| **Nível de certificação** | **Nível 2 — Contrato técnico estático** |
| **Estado** | ✅ **CERTIFICADO** — todas as 8 categorias preenchidas com evidência SHA-exata; cadeia causal mapeada até fronteira funcional (teleporte, estrutura, perk, config). |
| **Lacunas declaradas** | Nenhuma material para nível 2. Comportamento de `SpawnHelper.findStructurePlace` e `WorldHelper.getRandomStructure` tratado como caixa-preta de provider (chamada confirmada, implementação interna não auditada). Networking/pacotes de sincronização de DataComponents não auditados (fora do escopo estático). |

## 8. Interoperabilidade e Pontos de Extensão Observados
| Ponto | Tipo | Descrição | Evidência |
|---|---|---|---|
| `allowLostTablet` | Config gate | Habilita/desabilita registro do item | `SharedConfigTombstone$AllowedMagicItems.allowLostTablet` |
| `lostTabletSearchOutsideWorld` | Config boolean | Permite buscar estruturas cross-dimension | `ConfigTombstone$MagicItem.lostTabletSearchOutsideWorld` |
| `lostTabletSearchModdedStructure` | Config boolean | Inclui estruturas de mods no pool TREASURE | `ConfigTombstone$MagicItem.lostTabletSearchModdedStructure` |
| `lostTabletDeniedStructures` | Config List<String> | Blocklist de RL de estruturas para TREASURE | `ConfigTombstone$MagicItem.lostTabletDeniedStructures` |
| `lostTabletDeniedWorlds` | Config List<String> | Blocklist de namespaces de dimensão | `ConfigTombstone$MagicItem.lostTabletDeniedWorlds` |
| `ModPerks.archaeologist` | Perk (nível) | +10 no roll por nível | `EntityHelper.getPerkLevelWithBonus` linha 73 |
| `ModTriggers.*_lost_tablet_*` | Advancement trigger | 4 triggers: use, exploration, village, treasure | `ModTriggers` campos estáticos |
| `grave_dust_from_breaking_tablet` | Advancement trigger | Disparado na quebra definitiva (20%) | Linha 90 |
| `ISoulConsumer.setEnchant` | API de custo | 1 alma para encantar em túmulo | `setEnchant` linha 239–246 |
| `GlobalClock` | Timestamp unificado | Base de tempo para cooldowns cross-dimension | `GlobalClock.INSTANCE.getTime(level)` |
| `CallbackHandler.addFastCallback` | Assincronismo | Teleporte deferred para next tick | Linha 286–290 |

---
**Observação de contabilidade semântica**: Os 4 modos (`EXPLORATION`, `VILLAGE`, `TREASURE`, `UNKNOWN`) são **estados mutuamente exclusivos de uma única identidade semântica** (`lost_tablet`), não itens ou ações separadas. A ficha cobre a família completa. Contribuição para o universo do provider: **+1 objeto certificado** (5/22 no provider, 5/22 no total geral).