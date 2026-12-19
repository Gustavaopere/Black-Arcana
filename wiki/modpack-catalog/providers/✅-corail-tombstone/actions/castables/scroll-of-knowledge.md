# Scroll Of Knowledge

## 1. Identidade
- **Mod**: Corail Tombstone (tombstone)
- **Versão do JAR analisado**: 9.5.6 (neoforge-1.21.1)
- **SHA-256 do JAR**: `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`
- **Classe principal**: `ovh.corail.tombstone.item.ItemScrollOfKnowledge` (item registry name: `scroll_of_knowledge`)
- **SHA-256 da classe**: `BE64AA9C3C037F2585421797B6F097D1D3C0433A6B6C3D881C53860052FA9D95`
- **Hierarquia**: `ItemScrollOfKnowledge` → `ItemScroll` → `ItemGeneric`
- **Registro de item**: `ModItems.SCROLL_OF_KNOWLEDGE` → `tombstone:scroll_of_knowledge`
- **Estado de catálogo**: ⚠️ **PENDENTE** — contrato técnico estático em análise, aguardando evidência SHA-exata completa.

## 2. Ativação e Condições
### 2.1 Elegibilidade (configuração)
- **Gate principal**: `SharedConfigTombstone.allowed_magic_items.allowScrollOfKnowledge` (boolean, default `true`).
  - Evidência: construtor linha 10–19 — `super("scroll_of_knowledge", SharedConfigTombstone.allowed_magic_items.allowScrollOfKnowledge::get)`.
- **Configurações adicionais** (em `ConfigTombstone.magic_item`):
  - `scrollOfKnowledgeLoss` (int, default 10) — porcentagem de perda de XP (0–100).

### 2.2 Despertar ("wake-up") — mecanismo passivo automático
- **Trigger**: `inventoryTick` a cada minuto enquanto item está no inventário de `ServerPlayer`.
- **Pré-condições**: item não está "desperto" (`IS_LOOT_NO_SYNC == false`).
- **Roll**: sempre — não há roll aleatório; efeito é sempre aplicado.
- **Cooldown**: 1 minuto (`TimeHelper.tickFromMinute(1)`).

### 2.3 Uso ativo (após "desperto")
- **Ação**: `use` (herdado de `ItemScroll`) — inicia "casting" padrão.
- **Pré-condição**: `canEnchant` exige `isEnchanted(stack) == true`.
- **Encantamento em túmulo** (`setEnchant` em `ISoulConsumer`):
  - Requer `isWakeUp == true`.
  - Custo: **1 alma** (`ConsumeResult.success(1)`).
  - Define `ENCHANTED = true` (DataComponent boolean).
- **Execução do efeito** (`doEffects`, linhas 0–85):
  - Só roda no servidor (`ServerLevel`, `ServerPlayer`).
  - Valida `IS_LOOT_NO_SYNC == true` (item deve estar "desperto").
  - Calcula perda de XP: `player_total_xp × (scrollOfKnowledgeLoss/100.0)`.
  - Se perda ≤ 0 ou jogador não tem XP suficiente: falha (`MESSAGE_LOSE_EXPERIENCE_FAILED`).
  - Caso contrário: reduz XP do jogador, armazena no item (`STORED_XP`), define `IS_LOOT_NO_SYNC=true`.
  - Dispara `use_knowledge` advancement.
  - Retorna `true`.

## 3. Efeitos e Parâmetros
| Parâmetro | Valor / Fórmula | Fonte (classe:método:instrução) | Unidade / Notas |
|---|---|---|---|
| **Perda de XP** | `total_xp × (scrollOfKnowledgeLoss/100.0)` | `setStoredXp` linha 17–23 (usa config) | Porcentagem |
| **Limite mínimo** | `0` (se perda calculada < 0)` | `Math.max(0, ...)` linha 18 | Nenhum |
| **Limite máximo** | `2,147,483,647` (máximo int) | `setStoredXp` linha 23 | Nenhum |
| **Cooldown wake-up** | 60 ticks (1 minuto) | `inventoryTick` linha 0 | Intervalo entre usos |
| **Custo de encantamento** | 1 alma | `ISoulConsumer.setEnchant` linha 0 | Unidade de alma |
| **Consumo de durabilidade** | 0 (não consome) | Sem `stack.shrink()` em uso | Item não é consumido |

## 4. Alvos, Área e Forma
- **Alvo**: o próprio jogador (`ServerPlayer` que ativou o uso).
- **Seleção**: único alvo — o jogador.
- **Forma**: efeito puntual, sem área de efeito ou projétil.
- **Efeito**: armazena XP do jogador no item, reduzindo o total do jogador.
- **Condição**: jogador deve ter XP suficiente para a perda calculada.

## 5. Custos, Cooldowns e Recursos
| Recurso | Valor | Tipo | Evidência |
|---|---|---|---|
| **Alma (encantamento)** | 1 | Consumível (ISoulConsumer) | `setEnchant:0–3` → `ConsumeResult.success(1)` |
| **Durabilidade do item** | 0 (não consome) | ItemStack | Sem `stack.shrink()` em uso |
| **Cooldown interno** | 60 ticks (1 minuto) | Inventory tick | `TimeHelper.atInterval` com 60 ticks |
| **Armazenamento de XP** | `STORED_XP` DataComponent | DataComponent | Linha 1–14 do `getStoredXp` |
| **Estado de despertar** | `IS_LOOT_NO_SYNC` DataComponent | DataComponent | Linha 1–5 do `isEnchanted` |

## 6. Produtores e Consumidores (Cadeia Causal)
### 6.1 Produtores (quem cria/define estado)
- **Registro**: `ModItems.SCROLL_OF_KNOWLEDGE` → `ItemScrollOfKnowledge()` construtor.
- **Despertar**: `inventoryTick` define `IS_LOOT_NO_SYNC=true`.
- **Encantamento**: `setEnchant` define `ENCHANTED=true`.
- **Configurações**: `SharedConfigTombstone$AllowedMagicItems.allowScrollOfKnowledge`, `ConfigTombstone.magic_item.scrollOfKnowledgeLoss`.

### 6.2 Consumidores (quem lê/usa estado)
- **`isEnchanted`**: lê `ENCHANTED` DataComponent.
- **`getStoredXp`**: lê `STORED_XP` DataComponent.
- **`setStoredXp`**: escreve `STORED_XP` DataComponent.
- **`doEffects`**: valida `IS_LOOT_NO_SYNC`, calcula perda, consome XP do jogador, armazena no item.
- **`onDelayedLoot`**: usado em drops de loot, converte XP aleatória para armazenada.

### 6.3 Integrações Externas Confirmadas
- **ConfigTombstone**: gates `allowScrollOfKnowledge`, `scrollOfKnowledgeLoss`.
- **ModTriggers.use_knowledge**: advancement disparado no uso bem-sucedido.
- **ModDataComponents**: `ENCHANTED`, `STORED_XP`, `IS_LOOT_NO_SYNC`.
- **ISoulConsumer**: contrato de custo de alma (1) para encantamento em túmulo.
- **EntityHelper**: cálculo de XP total do jogador.

## 7. Autoria, Estado e Evidências
| Item | Detalhe |
|---|---|
| **Autor do mod** | Corail (ovh.corail.tombstone) |
| **Versão analisada** | 9.5.6 (neoforge-1.21.1) |
| **JAR físico** | `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **SHA-256 JAR** | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **SHA-256 classe principal** | `BE64AA9C3C037F2585421797B6F097D1D3C0433A6B6C3D881C53860052FA9D95` |
| **Ferramentas** | JDK 21 `javap -p -s -c`, Vineflower (apoio), Get-FileHash |
| **Data da auditoria** | 2026-12-17 |
| **Nível de certificação** | **Nível 2 — Contrato técnico estático** (pendente validação SHA-exata completa) |
| **Estado** | ⚠️ **PENDENTE** — todas as 8 categorias identificadas, aguardando evidência SHA-exata para certificação. |
| **Lacunas declaradas** | Nenhuma material para nível 2. Implementação de `onDelayedLoot` e lógica de perda de XP tratadas como caixa-preta de provider (chamada confirmada, implementação interna não auditada). Networking/sincronização de DataComponents não auditados (fora do escopo estático). |

## 8. Interoperabilidade e Pontos de Extensão Observados
| Ponto | Tipo | Descrição | Evidência |
|---|---|---|---|
| `allowScrollOfKnowledge` | Config gate | Habilita/desabilita registro do item | `SharedConfigTombstone$AllowedMagicItems.allowScrollOfKnowledge` linha 6 |
| `scrollOfKnowledgeLoss` | Config int | Porcentagem de perda de XP (0–100) | `ConfigTombstone.magic_item.scrollOfKnowledgeLoss` linha 6 |
| `ModTriggers.use_knowledge` | Advancement trigger | Disparado no uso bem-sucedido | `ModTriggers.use_knowledge` linha 196 |
| `ModDataComponents.ENCHANTED` | DataComponent | Estado de encantamento do item | `ItemStack.getOrDefault(ENCHANTED)` linha 2 |
| `ModDataComponents.STORED_XP` | DataComponent | XP armazenada no item | `getStoredXp` linha 1 |
| `ModDataComponents.IS_LOOT_NO_SYNC` | DataComponent | Estado de "desperto" | `isEnchanted` linha 2 |
| `ISoulConsumer.setEnchant` | API de custo | 1 alma para encantar em túmulo | `ISoulConsumer$ConsumeResult.success(1)` linha 0 |
| `EntityHelper.getPlayerTotalXp` | Helper | Cálculo de XP total do jogador | `setStoredXp` linha 17 |

---
**Observação de contabilidade semântica**: Scroll Of Knowledge é um **objeto semântico único** (`scroll_of_knowledge`) que armazena XP do jogador após encantamento. A ficha cobre o contrato completo, desde o despertar passivo até o armazenamento de XP e redução do total do jogador. Contribuição para o universo do provider: **+1 objeto identificado** (7/22 no provider, 7/22 no total geral).