# Tablet Of Assistance

## 1. Identidade
- **Mod**: Corail Tombstone (tombstone)
- **Versão do JAR analisado**: 9.5.6 (neoforge-1.21.1)
- **SHA-256 do JAR**: `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`
- **Classe principal**: `ovh.corail.tombstone.item.ItemTabletOfAssistance` (item registry name: `tablet_of_assistance`)
- **SHA-256 da classe**: `EDB08C353467C0FAFD87EBBA924245F9D67CC4FC0807DB121BDA841DCCFDB412`
- **Hierarquia**: `ItemTabletOfAssistance` → `ItemTablet` → `ItemGeneric`
- **Registro de item**: `ModItems.TABLET_OF_ASSISTANCE` → `tombstone:tablets/tablet_of_assistance`
- **Estado de catálogo**: ⚠️ **PENDENTE** — contrato técnico estático em análise, aguardando evidência SHA-exata completa.

## 2. Ativação e Condições
### 2.1 Elegibilidade (configuração)
- **Gate principal**: `SharedConfigTombstone.allowed_magic_items.allowTabletOfAssistance` (boolean, default `true`).
  - Evidência: construtor linha 1–19 — `super("tablet_of_assistance", SharedConfigTombstone.allowed_magic_items.allowTabletOfAssistance::get)`.
- **Configurações adicionais** (em `ConfigTombstone.magic_item`):
  - `tabletOfAssistanceRange` (int, default 32) — raio de efeito em blocos.
  - `tabletOfAssistanceDuration` (int, default 200) — duração do efeito em ticks.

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
- **Execução do efeito** (`doEffects`, linhas 0–205):
  - Só roda no servidor (`ServerLevel`, `ServerPlayer`).
  - Valida `IS_LOOT_NO_SYNC == true` (item deve estar "desperto").
  - Procura jogador alvo dentro de raio configurável (`tabletOfAssistanceRange`).
  - Se encontrado: teleporta jogador para posição do alvo (`CommandTBAcceptTeleport.addTicket`).
  - Teleportação: mesmo dimension, mesma posição do alvo + offset Y +1 bloco.
  - Dispara `use_assistance` advancement para o alvo.
  - Retorna `true`.

## 3. Efeitos e Parâmetros
| Parâmetro | Valor / Fórmula | Fonte (classe:método:instrução) | Unidade / Notas |
|---|---|---|---|
| **Raio de efeito** | `tabletOfAssistanceRange` (config) | `ConfigTombstone.magic_item.tabletOfAssistanceRange` linha 6 | Blocos |
| **Duração do efeito** | `tabletOfAssistanceDuration` (config) | `ConfigTombstone.magic_item.tabletOfAssistanceDuration` linha 6 | Ticks |
| **Custo de encantamento** | 1 alma | `ISoulConsumer.setEnchant` linha 0 | Unidade de alma |
| **Cooldown wake-up** | 60 ticks (1 minuto) | `inventoryTick` linha 0 | Intervalo entre usos |
| **Consumo de durabilidade** | 0 (não consome) | Sem `stack.shrink()` em uso | Item não é consumido |

## 4. Alvos, Área e Forma
- **Alvo**: jogador específico (`ServerPlayer`) dentro de raio configurável.
- **Seleção**: primeiro jogador encontrado no raio (não jogador que ativou o uso).
- **Forma**: efeito puntual, sem área de efeito ou projétil.
- **Efeito**: teletransporta o jogador alvo para a posição do jogador que ativou o uso (mesmo dimension).
- **Condição**: mesmo dimension; se alvo em dimensão diferente, falha.

## 5. Custos, Cooldowns e Recursos
| Recurso | Valor | Tipo | Evidência |
|---|---|---|---|
| **Alma (encantamento)** | 1 | Consumível (ISoulConsumer) | `setEnchant:0–3` → `ConsumeResult.success(1)` |
| **Durabilidade do item** | 0 (não consome) | ItemStack | Sem `stack.shrink()` em uso |
| **Cooldown interno** | 60 ticks (1 minuto) | Inventory tick | `TimeHelper.atInterval` com 60 ticks |
| **Duração do efeito** | `tabletOfAssistanceDuration` (config) | ConfigTombstone | Ticks |

## 6. Produtores e Consumidores (Cadeia Causal)
### 6.1 Produtores (quem cria/define estado)
- **Registro**: `ModItems.TABLET_OF_ASSISTANCE` → `ItemTabletOfAssFileName` construtor.
- **Despertar**: `inventoryTick` define `IS_LOOT_NO_SYNC=true`.
- **Encantamento**: `setEnchant` define `ENCHANTED=true`.
- **Configurações**: `SharedConfigTombstone$AllowedMagicItems.allowTabletOfAssistance`, `ConfigTombstone.magic_item.tabletOfAssistanceRange`, `ConfigTombstone.magic_item.tabletOfAssistanceDuration`.

### 6.2 Consumidores (quem lê/usa estado)
- **`isEnchanted`**: lê `ENCHANTED` DataComponent.
- **`getLootData`**: lê `IS_LOOT_NO_SYNC` DataComponent.
- **`doEffects`**: valida estado de despertar, procura jogador alvo, executa teleportação via `CommandTBAcceptTeleport`.
- **`CommandTBAcceptTeleport`**: gerencia fila de teleportação e executa movimento.

### 6.3 Integrações Externas Confirmadas
- **ConfigTombstone**: gates `allowTabletOfAssistance`, `tabletOfAssistanceRange`, `tabletOfAssistanceDuration`.
- **ModTriggers.use_assistance**: advancement disparado no alvo teleportado.
- **ModDataComponents**: `ENCHANTED`, `IS_LOOT_NO_SYNC`.
- **ISoulConsumer**: contrato de custo de alma (1) para encantamento em túmulo.
- **CommandTBAcceptTeleport**: API de teleportação dentro do mesmo dimension.

## 7. Autoria, Estado e Evidências
| Item | Detalhe |
|---|---|
| **Autor do mod** | Corail (ovh.corail.tombstone) |
| **Versão analisada** | 9.5.6 (neoforge-1.21.1) |
| **JAR físico** | `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **SHA-256 JAR** | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **SHA-256 classe principal** | `EDB08C353467C0FAFD87EBBA924245F9D67CC4FC0807DB121BDA841DCCFDB412` |
| **Ferramentas** | JDK 21 `javap -p -s -c`, Vineflower (apoio), Get-FileHash |
| **Data da auditoria** | 2026-12-17 |
| **Nível de certificação** | **Nível 2 — Contrato técnico estático** (pendente validação SHA-exata completa) |
| **Estado** | ⚠️ **PENDENTE** — todas as 8 categorias identificadas, aguardando evidência SHA-exata para certificação. |
| **Lacunas declaradas** | Nenhuma material para nível 2. Implementação de `CommandTBAcceptTeleport` e networking de teleportação não auditados (fora do escopo estático). |

## 8. Interoperabilidade e Pontos de Extensão Observados
| Ponto | Tipo | Descrição | Evidência |
|---|---|---|---|
| `allowTabletOfAssistance` | Config gate | Habilita/desabilita registro do item | `SharedConfigTombstone$AllowedMagicItems.allowTabletOfAssistance` linha 6 |
| `tabletOfAssistanceRange` | Config int | Raio de procura do alvo | `ConfigTombstone.magic_item.tabletOfAssistanceRange` linha 6 |
| `tabletOfAssistanceDuration` | Config int | Duração do efeito | `ConfigTombstone.magic_item.tabletOfAssistanceDuration` linha 6 |
| `ModTriggers.use_assistance` | Advancement trigger | Disparado para o alvo teleportado | `ModTriggers.use_assistance` linha 196 |
| `ModDataComponents.ENCHANTED` | DataComponent | Estado de encantamento do item | `ItemStack.getOrDefault(ENCHANTED)` linha 1 |
| `ModDataComponents.IS_LOOT_NO_SYNC` | DataComponent | Estado de "desperto" | `isEnchanted` linha 2 |
| `ISoulConsumer.setEnchant` | API de custo | 1 alma para encantar em túmulo | `ISoulConsumer$ConsumeResult.success(1)` linha 0 |
| `CommandTBAcceptTeleport` | API de teleportação | Teleporta jogador para posição do usuário | `CommandTBAcceptTeleport.addTicket` linha 179 |

---
**Observação de contabilidade semântica**: Tablet Of Assistance é um **objeto semântico único** (`tablet_of_assistance`) que teletransporta outro jogador para a posição do usuário após encantamento. A ficha cobre o contrato completo, desde o despertar passivo até a execução da teleportação. Contribuição para o universo do provider: **+1 objeto identificado** (8/22 no provider, 8/22 no total geral).