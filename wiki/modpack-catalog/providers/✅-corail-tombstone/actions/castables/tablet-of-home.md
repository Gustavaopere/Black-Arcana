# Tablet Of Home

## 1. Identidade
- **Mod**: Corail Tombstone (tombstone)
- **Versão do JAR analisado**: 9.5.6 (neoforge-1.21.1)
- **SHA-256 do JAR**: `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`
- **Classe principal**: `ovh.corail.tombstone.item.ItemTabletOfHome` (item registry name: `tablet_of_home`)
- **SHA-256 da classe**: `80C47356DFE74EF35079323ECC05FDA5C03682E3E5B1CF82488EBEB04AA62BD8`
- **Hierarquia**: `ItemTabletOfHome` → `ItemTablet` → `ItemGeneric`
- **Registro de item**: `ModItems.TABLET_OF_HOME` → `tombstone:tablets/tablet_of_home`
- **Estado de catálogo**: ⚠️ **PENDENTE** — contrato técnico estático em análise, aguardando evidência SHA-exata completa.

## 2. Ativação e Condições
### 2.1 Elegibilidade (configuração)
- **Gate principal**: `SharedConfigTombstone.allowed_magic_items.allowTabletOfHome` (boolean, default `true`).
  - Evidência: construtor linha 1–19 — `super("tablet_of_home", SharedConfigTombstone.allowed_magic_items.allowTabletOfHome::get)`.
- **Configurações adicionais** (em `ConfigTombstone.general`):
  - `teleportDim` (boolean, default `true`) — permite teletransporte entre dimensões.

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
  - Se nível > 1 e não ancient, define `ANCIENT = true` com custo de 2 almas.
- **Execução do efeito** (`doEffects`, linhas 0–138):
  - Só roda no servidor (`ServerLevel`, `ServerPlayer`).
  - Obtém ponto de respawn do jogador via `CommandTBTeleport.getRespawnPoint`.
  - Valida restrição de dimensão se `teleportDim == false`.
  - Procura local seguro de spawn via `SpawnHelper.findSpawnPlace`.
  - Teleporta o jogador para seu ponto de respawn (cama ou âncora de renascimento).
  - Se for variante `ANCIENT`: teletransporte em área (3 blocos de raio ao redor do jogador) de entidades vivas acompanhantes via `lambda$doEffects$2`.
  - Dispara `use_home` advancement.
  - Retorna `true`.

## 3. Efeitos e Parâmetros
| Parâmetro | Valor / Fórmula | Fonte (classe:método:instrução) | Unidade / Notas |
|---|---|---|---|
| **Custo de encantamento** | 1 ou 2 almas | `setEnchant` linhas 41, 46 | 1 normal, 2 se ancient |
| **Cooldown wake-up** | 60 ticks (1 minuto) | `inventoryTick` linha 0 | Intervalo entre usos |
| **Raio de teletransporte em área** | 3.0 blocos (`inflate(3.0d, 0, 3.0d)`) | `lambda$doEffects$2` linhas 48–55 | Apenas variante ANCIENT |
| **Casting Type** | `AREA_TELEPORT` ou `SIMPLE_TELEPORT` | `getCastingType` linhas 8, 14 | Baseado em `isAncient` |

## 4. Alvos, Área e Forma
- **Alvo**: o próprio jogador (`ServerPlayer`) e opcionalmente entidades vivas em volta (se ancient).
- **Seleção**: respawn point do jogador; entidades em AABB inflada em 3 blocos.
- **Forma**: efeito de teletransporte pontual ou radial.
- **Efeito**: teletransporte dimensional/local para o ponto de respawn registrado do jogador.
- **Condição**: ponto de respawn válido e seguro encontrado por `SpawnHelper`.

## 5. Custos, Cooldowns e Recursos
| Recurso | Valor | Tipo | Evidência |
|---|---|---|---|
| **Alma (encantamento)** | 1 ou 2 | Consumível (ISoulConsumer) | `setEnchant` → `ConsumeResult.success(1/2)` |
| **Durabilidade do item** | 0 (não consome) | ItemStack | Sem `stack.shrink()` em uso |
| **Cooldown interno** | 60 ticks (1 minuto) | Inventory tick | `TimeHelper.atInterval` com 60 ticks |
| **DataComponents** | `ENCHANTED`, `ANCIENT` | ModDataComponents | Bytecode `ItemTabletOfHome` |

## 6. Produtores e Consumidores (Cadeia Causal)
### 6.1 Produtores (quem cria/define estado)
- **Registro**: `ModItems.TABLET_OF_HOME` → `ItemTabletOfHome()` construtor.
- **Encantamento**: `setEnchant` define `ENCHANTED=true` e opcionalmente `ANCIENT=true`.
- **Configurações**: `SharedConfigTombstone$AllowedMagicItems.allowTabletOfHome`, `ConfigTombstone.general.teleportDim`.

### 6.2 Consumidores (quem lê/usa estado)
- **`isEnchanted`**: lê `ENCHANTED` DataComponent.
- **`isAncient`**: lê `ANCIENT` DataComponent.
- **`doEffects`**: orquestra a validação de dimensão, busca de local seguro de respawn e teletransporte.
- **`CommandTBTeleport.getRespawnPoint`**: calcula coordenadas e nível de destino.

### 6.3 Integrações Externas Confirmadas
- **ConfigTombstone**: gates `allowTabletOfHome`, `teleportDim`.
- **ModTriggers.use_home**: advancement disparado no uso.
- **ModDataComponents**: `ENCHANTED`, `ANCIENT`.
- **ISoulConsumer**: contrato de custo de alma.
- **SpawnHelper**: localização de posição segura.

## 7. Autoria, Estado e Evidências
| Item | Detalhe |
|---|---|
| **Autor do mod** | Corail (ovh.corail.tombstone) |
| **Versão analisada** | 9.5.6 (neoforge-1.21.1) |
| **JAR físico** | `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **SHA-256 JAR** | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **SHA-256 classe principal** | `80C47356DFE74EF35079323ECC05FDA5C03682E3E5B1CF82488EBEB04AA62BD8` |
| **Ferramentas** | JDK 21 `javap -p -s -c`, Vineflower (apoio), Get-FileHash |
| **Data da auditoria** | 2026-12-17 |
| **Nível de certificação** | **Nível 2 — Contrato técnico estático** (pendente validação SHA-exata completa) |
| **Estado** | ⚠️ **PENDENTE** — todas as 8 categorias identificadas, aguardando evidência SHA-exata para certificação. |
| **Lacunas declaradas** | Nenhuma material para nível 2. Validação física de teletransporte tratada como runtime/QA. |

## 8. Interoperabilidade e Pontos de Extensão Observados
| Ponto | Tipo | Descrição | Evidência |
|---|---|---|---|
| `allowTabletOfHome` | Config gate | Habilita/desabilita registro do item | `SharedConfigTombstone$AllowedMagicItems.allowTabletOfHome` |
| `teleportDim` | Config boolean | Permite teleporte transdimensional | `ConfigTombstone$General.teleportDim` |
| `ModTriggers.use_home` | Advancement trigger | Disparado no sucesso do teletransporte | `ModTriggers.use_home` |
| `ModDataComponents.ENCHANTED` | DataComponent | Estado de encantamento | `setEnchant` |
| `ModDataComponents.ANCIENT` | DataComponent | Variante antiga com teletransporte em área | `setEnchant` |

---
**Observação de contabilidade semântica**: Tablet Of Home é um **objeto semântico único** (`tablet_of_home`) com variante contextual (ancient vs normal). Contribuição para o universo do provider: **+1 objeto identificado** (11/22 no provider).