# Tablet Of Cupidity

## 1. Identidade
- **Mod**: Corail Tombstone (tombstone)
- **Versão do JAR analisado**: 9.5.6 (neoforge-1.21.1)
- **SHA-256 do JAR**: `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`
- **Classe principal**: `ovh.corail.tombstone.item.ItemTabletOfCupidity` (item registry name: `tablet_of_cupidity`)
- **SHA-256 da classe**: `00BD953A3BED3ECD627AE3809AB9FEF5A3AFC21B3F13954FDFA81DF31C738CA8`
- **Hierarquia**: `ItemTabletOfCupidity` → `ItemTablet` → `ItemGeneric`
- **Registro de item**: `ModItems.TABLET_OF_CUPIDITY` → `tombstone:tablets/tablet_of_cupidity`
- **Estado de catálogo**: ⚠️ **PENDENTE** — contrato técnico estático em análise, aguardando evidência SHA-exata completa.

## 2. Ativação e Condições
### 2.1 Elegibilidade (configuração)
- **Gate principal**: `SharedConfigTombstone.allowed_magic_items.allowTabletOfCupidity` (boolean, default `true`).
  - Evidência: construtor linha 1–19 — `super("tablet_of_cupidity", SharedConfigTombstone.allowed_magic_items.allowTabletOfCupidity::get)`.
- **Configurações adicionais** (em `ConfigTombstone.alignment`):
  - `pointsTabletOfCupidity` (int, default 5) — pontos de alinhamento concedidos.

### 2.2 Despertar ("wake-up") — mecanismo passivo automático
- **Trigger**: `inventoryTick` a cada minuto enquanto item está no inventário de `ServerPlayer`.
- **Pré-condições**: item não está "desperto" (`IS_LOOT_NO_SYNC == false`).
- **Roll**: sempre — não há roll aleatório; efeito é sempre aplicado.
- **Cooldown**: 1 minuto (`TimeHelper.tickFromMinute(1)`).

### 2.3 Uso ativo (após "desperto")
- **Ação**: `use` (herdado de `ItemTablet`) — inicia "casting" padrão.
- **Pré-condição**: `canEnchant` exige `isEnchanted(stack) == true`.
- **Encantamento em túmulo** (`setEnchant` em `ISoulConsumer`):
  - Requer `isWakeUp == true`.
  - Custo: **1 alma** (`ConsumeResult.success(1)`).
  - Define `ENCHANTED = true` (DataComponent boolean).
- **Execução do efeito** (`doEffects`, linhas 0–132):
  - Só roda no servidor (`ServerLevel`, `ServerPlayer`).
  - Valida `IS_LOOT_NO_SYNC == true` (item deve estar "desperto").
  - Procura blocos de loot (spawners ou chests) no chunk do jogador.
  - Seleciona aleatoriamente um loot válido via `Helper.getRandomInList`.
  - Teleporta o jogador para posição do loot via `Helper.teleport`.
  - Se loot for spawner: concede 6000 ticks de efeito aleatório.
  - Se loot for chest: concede 1200 ticks de efeito aleatório + pontos de alinhamento.
  - 20% de chance (5/25) de spawnar mobs aleatórios ao redor.
  - Dispara `use_cupidity` advancement.
  - Retorna `true`.

## 3. Efeitos e Parâmetros
| Parâmetro | Valor / Fórmula | Fonte (classe:método:instrução) | Unidade / Notas |
|---|---|---|---|
| **Custo de encantamento** | 1 alma | `ISoulConsumer.setEnchant` linha 0 | Unidade de alma |
| **Cooldown wake-up** | 60 ticks (1 minuto) | `inventoryTick` linha 0 | Intervalo entre usos |
| **Efeito spawner** | 6000 ticks (5 minutos) | `lambda$doEffects$2` linha 29 | Efeito aleatório |
| **Efeito chest** | 1200 ticks (2 minutos) | `lambda$doEffects$2` linha 63 | Efeito aleatório + alinhamento |
| **Pontos de alinhamento** | `pointsTabletOfCupidity` (config) | `ConfigTombstone.alignment.pointsTabletOfCupidity` linha 55 | Unidade de ponto |
| **Chance de spawn** | 20% (5/25) | `Helper.RANDOM.nextInt(5)` linha 75 | Probabilidade |

## 4. Alvos, Área e Forma
- **Alvo**: blocos de loot (spawners ou chests) no chunk do jogador.
- **Seleção**: primeiro loot válido encontrado, filtrado por tipo e compatibilidade (LootR chests).
- **Forma**: efeito puntual, sem área de efeito ou projétil.
- **Efeito**: teletransporta o jogador para posição do loot e concede benefícios.
- **Condição**: loot deve ser válido (spawner válido ou chest com loot table).

## 5. Custos, Cooldowns e Recursos
| Recurso | Valor | Tipo | Evidência |
|---|---|---|---|
| **Alma (encantamento)** | 1 | Consumível (ISoulConsumer) | `setEnchant:0–3` → `ConsumeResult.success(1)` |
| **Durabilidade do item** | 0 (não consome) | ItemStack | Sem `stack.shrink()` em uso |
| **Cooldown interno** | 60 ticks (1 minuto) | Inventory tick | `TimeHelper.atInterval` com 60 ticks |
| **Duração do efeito** | 6000/1200 ticks | Config + tipo de loot | Spawner: 5min, Chest: 2min |
| **Alinhamento** | `pointsTabletOfCupidity` (config) | ConfigTombstone | Unidade de ponto |

## 6. Produtores e Consumidores (Cadeia Causal)
### 6.1 Produtores (quem cria/define estado)
- **Registro**: `ModItems.TABLET_OF_CUPIDITY` → `ItemTabletOfCupidity()` construtor.
- **Despertar**: `inventoryTick` define `IS_LOOT_NO_SYNC=true`.
- **Encantamento**: `setEnchant` define `ENCHANTED=true`.
- **Configurações**: `SharedConfigTombstone$AllowedMagicItems.allowTabletOfCupidity`, `ConfigTombstone.alignment.pointsTabletOfCupidity`.

### 6.2 Consumidores (quem lê/usa estado)
- **`isEnchanted`**: lê `ENCHANTED` DataComponent.
- **`getLootData`**: lê `IS_LOOT_NO_SYNC` DataComponent.
- **`doEffects`**: valida estado de despertar, procura loot, executa teleportação e concede benefícios.
- **`Helper.teleport`**: gerencia movimento do jogador.
- **`EffectHelper.addRandomEffect`**: aplica efeitos aleatórios.
- **`TBPlayerCapabilityHandler.rewardAlignment`**: concede pontos de alinhamento.

### 6.3 Integrações Externas Confirmadas
- **ConfigTombstone**: gates `allowTabletOfCupidity`, `pointsTabletOfCupidity`.
- **ModTriggers.use_cupidity**: advancement disparado no uso bem-sucedido.
- **ModDataComponents**: `ENCHANTED`, `IS_LOOT_NO_SYNC`.
- **ISoulConsumer**: contrato de custo de alma (1) para encantamento em túmulo.
- **Helper**: utilitários de busca e teleportação.
- **EffectHelper**: aplicação de efeitos aleatórios.
- **TBPlayerCapabilityHandler**: sistema de alinhamento.

## 7. Autoria, Estado e Evidências
| Item | Detalhe |
|---|---|
| **Autor do mod** | Corail (ovh.corail.tombstone) |
| **Versão analisada** | 9.5.6 (neoforge-1.21.1) |
| **JAR físico** | `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **SHA-256 JAR** | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **SHA-256 classe principal** | `00BD953A3BED3ECD627AE3809AB9FEF5A3AFC21B3F13954FDFA81DF31C738CA8` |
| **Ferramentas** | JDK 21 `javap -p -s -c`, Vineflower (apoio), Get-FileHash |
| **Data da auditoria** | 2026-12-17 |
| **Nível de certificação** | **Nível 2 — Contrato técnico estático** (pendente validação SHA-exata completa) |
| **Estado** | ⚠️ **PENDENTE** — todas as 8 categorias identificadas, aguardando evidência SHA-exata para certificação. |
| **Lacunas declaradas** | Nenhuma material para nível 2. Implementação de `Helper`, `EffectHelper`, `TBPlayerCapabilityHandler` e sistema de alinhamento não auditados (fora do escopo estático). |

## 8. Interoperabilidade e Pontos de Extensão Observados
| Ponto | Tipo | Descrição | Evidência |
|---|---|---|---|
| `allowTabletOfCupidity` | Config gate | Habilita/desabilita registro do item | `SharedConfigTombstone$AllowedMagicItems.allowTabletOfCupidity` linha 6 |
| `pointsTabletOfCupidity` | Config int | Pontos de alinhamento concedidos | `ConfigTombstone.alignment.pointsTabletOfCupidity` linha 55 |
| `ModTriggers.use_cupidity` | Advancement trigger | Disparado no uso bem-sucedido | `ModTriggers.use_cupidity` linha 125 |
| `ModDataComponents.ENCHANTED` | DataComponent | Estado de encantamento do item | `ItemStack.getOrDefault(ENCHANTED)` linha 1 |
| `ModDataComponents.IS_LOOT_NO_SYNC` | DataComponent | Estado de "desperto" | `isEnchanted` linha 2 |
| `ISoulConsumer.setEnchant` | API de custo | 1 alma para encantar em túmulo | `ISoulConsumer$ConsumeResult.success(1)` linha 0 |
| `Helper.getRandomInList` | Helper | Seleção aleatória de loot | `doEffects` linha 51 |
| `Helper.teleport` | Helper | Teleportação do jogador | `lambda$doEffects$2` linha 3 |
| `EffectHelper.addRandomEffect` | Helper | Aplicação de efeitos aleatórios | `lambda$doEffects$2` linha 33, 67 |
| `TBPlayerCapabilityHandler.rewardAlignment` | API de alinhamento | Concessão de pontos | `lambda$doEffects$2` linha 58 |

---
**Observação de contabilidade semântica**: Tablet Of Cupidity é um **objeto semântico único** (`tablet_of_cupidity`) que teletransporta o jogador para loot aleatório e concede benefícios. A ficha cobre o contrato completo, desde o despertar passivo até a execução do efeito e concessão de pontos de alinhamento. Contribuição para o universo do provider: **+1 objeto identificado** (9/22 no provider, 9/22 no total geral).