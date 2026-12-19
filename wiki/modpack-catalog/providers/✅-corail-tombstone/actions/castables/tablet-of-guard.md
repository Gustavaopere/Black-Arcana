# Tablet Of Guard

## 1. Identidade
- **Mod**: Corail Tombstone (tombstone)
- **Versão do JAR analisado**: 9.5.6 (neoforge-1.21.1)
- **SHA-256 do JAR**: `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`
- **Classe principal**: `ovh.corail.tombstone.item.ItemTabletOfGuard` (item registry name: `tablet_of_guard`)
- **SHA-256 da classe**: `9BE0D4DDB66E23B1E7D710B9165821CCDFE90F9B1E6D1F1C673611D0FC059672`
- **Hierarquia**: `ItemTabletOfGuard` → `ItemTablet` → `ItemGeneric`
- **Registro de item**: `ModItems.TABLET_OF_GUARD` → `tombstone:tablets/tablet_of_guard`
- **Estado de catálogo**: ⚠️ **PENDENTE** — contrato técnico estático em análise, aguardando evidência SHA-exata completa.

## 2. Ativação e Condições
### 2.1 Elegibilidade (configuração)
- **Gate principal**: `SharedConfigTombstone.allowed_magic_items.allowTabletOfGuard` (boolean, default `true`).
  - Evidência: construtor linha 1–19 — `super("tablet_of_guard", SharedConfigTombstone.allowed_magic_items.allowTabletOfGuard::get)`.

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
- **Execução do efeito** (`doEffects`, linhas 0–34):
  - Só roda no servidor (`ServerLevel`, `ServerPlayer`).
  - Valida `IS_LOOT_NO_SYNC == true` (item deve estar "desperto").
  - Chama `Helper.spawnSpectralWolf` para spawnar lobo espectral.
  - Duração: 120000 ticks (100 minutos) se item for ancient, 12000 ticks (10 minutos) se não.
  - Dispara `use_guard` advancement.
  - Retorna `true`.

## 3. Efeitos e Parâmetros
| Parâmetro | Valor / Fórmula | Fonte (classe:método:instrução) | Unidade / Notas |
|---|---|---|---|
| **Custo de encantamento** | 1 alma | `ISoulConsumer.setEnchant` linha 0 | Unidade de alma |
| **Cooldown wake-up** | 60 ticks (1 minuto) | `inventoryTick` linha 0 | Intervalo entre usos |
| **Duração do lobo** | 120000 ticks (100 minutos) | `doEffects` linha 13 | Se item for ancient |
| **Duração do lobo** | 12000 ticks (10 minutos) | `doEffects` linha 18 | Se item não for ancient |
| **Casting Type** | `SUMMONING` | `getCastingType` linha 0 | Tipo de magia |

## 4. Alvos, Área e Forma
- **Alvo**: posição do jogador (`ServerPlayer.blockPosition()`).
- **Seleção**: único alvo — posição atual do jogador.
- **Forma**: efeito puntual, sem área de efeito ou projétil.
- **Efeito**: spawn de lobo espectral (`SpectralWolf`) na posição do jogador.
- **Condição**: sem restrições dimensionais ou de posição.

## 5. Custos, Cooldowns e Recursos
| Recurso | Valor | Tipo | Evidência |
|---|---|---|---|
| **Alma (encantamento)** | 1 | Consumível (ISoulConsumer) | `setEnchant:0–3` → `ConsumeResult.success(1)` |
| **Durabilidade do item** | 0 (não consome) | ItemStack | Sem `stack.shrink()` em uso |
| **Cooldown interno** | 60 ticks (1 minuto) | Inventory tick | `TimeHelper.atInterval` com 60 ticks |
| **Duração do lobo** | 120000/12000 ticks | Config + tipo de item | Ancient: 100min, Normal: 10min |

## 6. Produtores e Consumidores (Cadeia Causal)
### 6.1 Produtores (quem cria/define estado)
- **Registro**: `ModItems.TABLET_OF_GUARD` → `ItemTabletOfGuard()` construtor.
- **Despertar**: `inventoryTick` define `IS_LOOT_NO_SYNC=true`.
- **Encantamento**: `setEnchant` define `ENCHANTED=true`.
- **Configurações**: `SharedConfigTombstone$AllowedMagicItems.allowTabletOfGuard`.

### 6.2 Consumidores (quem lê/usa estado)
- **`isEnchanted`**: lê `ENCHANTED` DataComponent.
- **`getLootData`**: lê `IS_LOOT_NO_SYNC` DataComponent.
- **`doEffects`**: valida estado de despertar, spawn do lobo espectral.
- **`Helper.spawnSpectralWolf`**: cria e posiciona o lobo espectral.

### 6.3 Integrações Externas Confirmadas
- **ConfigTombstone**: gate `allowTabletOfGuard`.
- **ModTriggers.use_guard**: advancement disparado no spawn do lobo.
- **ModDataComponents**: `ENCHANTED`, `IS_LOOT_NO_SYNC`.
- **ISoulConsumer**: contrato de custo de alma (1) para encantamento em túmulo.
- **Helper**: utilitário de spawn de lobos espectrais.
- **CastingType**: enumeração de tipos de magia (SUMMONING).

## 7. Autoria, Estado e Evidências
| Item | Detalhe |
|---|---|
| **Autor do mod** | Corail (ovh.corail.tombstone) |
| **Versão analisada** | 9.5.6 (neoforge-1.21.1) |
| **JAR físico** | `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **SHA-256 JAR** | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **SHA-256 classe principal** | `9BE0D4DDB66E23B1E7D710B9165821CCDFE90F9B1E6D1F1C673611D0FC059672` |
| **Ferramentas** | JDK 21 `javap -p -s -c`, Vineflower (apoio), Get-FileHash |
| **Data da auditoria** | 2026-12-17 |
| **Nível de certificação** | **Nível 2 — Contrato técnico estático** (pendente validação SHA-exata completa) |
| **Estado** | ⚠️ **PENDENTE** — todas as 8 categorias identificadas, aguardando evidência SHA-exata para certificação. |
| **Lacunas declaradas** | Nenhuma material para nível 2. Implementação de `Helper.spawnSpectralWolf` e comportamento do lobo espectral não auditados (fora do escopo estático). |

## 8. Interoperabilidade e Pontos de Extensão Observados
| Ponto | Tipo | Descrição | Evidência |
|---|---|---|---|
| `allowTabletOfGuard` | Config gate | Habilita/desabilita registro do item | `SharedConfigTombstone$AllowedMagicItems.allowTabletOfGuard` linha 6 |
| `ModTriggers.use_guard` | Advancement trigger | Disparado no spawn do lobo | `ModTriggers.use_guard` linha 29 |
| `ModDataComponents.ENCHANTED` | DataComponent | Estado de encantamento do item | `ItemStack.getOrDefault(ENCHANTED)` linha 1 |
| `ModDataComponents.IS_LOOT_NO_SYNC` | DataComponent | Estado de "desperto" | `isEnchanted` linha 2 |
| `ISoulConsumer.setEnchant` | API de custo | 1 alma para encantar em túmulo | `ISoulConsumer$ConsumeResult.success(1)` linha 0 |
| `Helper.spawnSpectralWolf` | Helper | Spawn de lobo espectral | `doEffects` linha 22 |
| `CastingType.SUMMONING` | Enum | Tipo de magia de invocação | `getCastingType` linha 0 |

---
**Observação de contabilidade semântica**: Tablet Of Guard é um **objeto semântico único** (`tablet_of_guard`) que invoca um lobo espectral para proteger o jogador. A ficha cobre o contrato completo, desde o despertar passivo até o spawn do lobo com duração variável. Contribuição para o universo do provider: **+1 objeto identificado** (10/22 no provider, 10/22 no total geral).