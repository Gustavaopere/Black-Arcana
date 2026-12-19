# Tablet Of Recall

## 1. Identidade
- **Mod**: Corail Tombstone (tombstone)
- **Versão do JAR analisado**: 9.5.6 (neoforge-1.21.1)
- **SHA-256 do JAR**: `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`
- **Classe principal**: `ovh.corail.tombstone.item.ItemTabletOfRecall` (item registry name: `tablet_of_recall`)
- **SHA-256 da classe**: `781B1217A7295409F1BC24D9DD1448CB239A431DFE82DDF9DF6AF96704738555`
- **Hierarquia**: `ItemTabletOfRecall` → `ItemTablet` → `ItemGeneric`
- **Registro de item**: `ModItems.TABLET_OF_RECALL` → `tombstone:tablets/tablet_of_recall`
- **Estado de catálogo**: ⚠️ **PENDENTE** — contrato técnico estático em análise, aguardando evidência SHA-exata completa.

## 2. Ativação e Condições
### 2.1 Elegibilidade (configuração)
- **Gate principal**: `SharedConfigTombstone.allowed_magic_items.allowTabletOfRecall` (boolean, default `true`).
  - Evidência: construtor linha 1–19 — `super("tablet_of_recall", SharedConfigTombstone.allowed_magic_items.allowTabletOfRecall::get)`.
- **Configurações adicionais** (em `ConfigTombstone.general`):
  - `teleportDim` (boolean, default `true`) — permite teletransporte entre dimensões.

### 2.2 Despertar (\"wake-up\") — mecanismo passivo automático
- **Trigger**: `inventoryTick` a cada minuto enquanto item está no inventário de `ServerPlayer`.
- **Pré-condições**: item não está \"desperto\" (`IS_LOOT_NO_SYNC == false`).
- **Roll**: sempre — não há roll aleatório; efeito é sempre aplicado.
- **Cooldown**: 1 minuto (`TimeHelper.tickFromMinute(1)`).

### 2.3 Vinculação a túmulo (\"enchant\")
- **Ação**: `onSneakGrave` (override) — chamado ao interagir com túmulo com shift pressionado.
- **Pré-condições**:
  - Item já \"desperto\" (`isEnchanted == true`, ou seja, tem posição de túmulo válida).
  - Sem cooldown global (`EntityHelper.noGlobalItemCooldown`).
- **Efeito**: atualiza posição do túmulo para o atual, define cooldown global de 100 ticks, envia mensagem `MESSAGE_ITEM_BOUND_TO_PLACE`.
- **Retorno**: `true` se vinculou, `false` caso contrário.

### 2.4 Encantamento em túmulo (`setEnchant` em `ISoulConsumer`)
- **Pré-condição**: `isWakeUp == true`.
- **Ação**: armazena a posição do túmulo (`Location`) no item via `LOCATION` DataComponent.
- **Custo**: **1 alma** normal; **2 almas** se nível > 1 e item não for ancient (define `ANCIENT = true`).
- **Mensagem**: `MESSAGE_ITEM_BOUND_TO_PLACE`.

### 2.5 Uso ativo (após \"desperto\" e vinculado)
- **Ação**: `use` (override) — se shift pressionado, não faz nada (pass-through); senão delega para `ItemTablet.use` (casting padrão).
- **Pré-condição**: `canEnchant` exige `isEnchanted(stack) == true` (posição de túmulo válida).
- **Execução do efeito** (`doEffects`, linhas 0–182):
  - Só roda no servidor (`ServerLevel`, `ServerPlayer`).
  - Obtém posição armazenada via `getTombPos` (DataComponent `LOCATION`).
  - Valida: posição não pode ser origem (inválida).
  - Valida restrição de dimensão se `teleportDim == false`.
  - Procura local seguro de spawn via `SpawnHelper.findSpawnPlace` (posição + 1 bloco UP).
  - Agenda teletransporte via `CallbackHandler.addFastCallback` → `Helper.teleport`.
  - Se variante `ANCIENT`: teletransporta entidades vivas em raio 3 blocos (AABB inflado) junto com jogador (`lambda$doEffects$2`).
  - Dispara `use_recall` advancement.
  - Retorna `true`.

## 3. Efeitos e Parâmetros
| Parâmetro | Valor / Fórmula | Fonte (classe:método:instrução) | Unidade / Notas |
|---|---|---|---|
| **Custo de encantamento** | 1 ou 2 almas | `setEnchant` linhas 53, 68 | 1 normal, 2 se ancient |
| **Cooldown wake-up** | 60 ticks (1 minuto) | `inventoryTick` (herdado) | Intervalo entre usos |
| **Cooldown global (sneak grave)** | 100 ticks | `onSneakGrave` linha 35 | `EntityHelper.setGlobalItemCooldown` |
| **Raio de teletransporte em área** | 3.0 blocos (`inflate(3.0d, 0, 3.0d)`) | `lambda$doEffects$2` linhas 42–52 | Apenas variante ANCIENT |
| **Casting Type** | `AREA_TELEPORT` ou `SIMPLE_TELEPORT` | `getCastingType` linhas 8, 14 | Baseado em `isAncient` |

## 4. Alvos, Área e Forma
- **Alvo**: o próprio jogador (`ServerPlayer`) e opcionalmente entidades vivas em volta (se ancient).
- **Seleção**: posição de túmulo armazenada no item (`LOCATION` DataComponent); entidades em AABB inflada em 3 blocos.
- **Forma**: efeito de teletransporte pontual ou radial para posição de túmulo vinculada.
- **Efeito**: teletransporte dimensional/local para o túmulo vinculado.
- **Condição**: posição de túmulo válida, segura (`WorldHelper.isValidPos` + `SpawnHelper`), mesma dimensão se config exigir.

## 5. Custos, Cooldowns e Recursos
| Recurso | Valor | Tipo | Evidência |
|---|---|---|---|
| **Alma (encantamento)** | 1 ou 2 | Consumível (ISoulConsumer) | `setEnchant` → `ConsumeResult.success(1/2)` |
| **Durabilidade do item** | 0 (não consome) | ItemStack | Sem `stack.shrink()` em uso |
| **Cooldown wake-up** | 60 ticks (1 minuto) | Inventory tick | `TimeHelper.atInterval` com 60 ticks |
| **Cooldown global** | 100 ticks | Sneak-grave | `EntityHelper.setGlobalItemCooldown` |
| **DataComponents** | `LOCATION`, `ENCHANTED`, `ANCIENT` | ModDataComponents | Bytecode `ItemTabletOfRecall` |

## 6. Produtores e Consumidores (Cadeia Causal)
### 6.1 Produtores (quem cria/define estado)
- **Registro**: `ModItems.TABLET_OF_RECALL` → `ItemTabletOfRecall()` construtor.
- **Vinculação sneak-grave**: `onSneakGrave` atualiza `LOCATION`.
- **Encantamento**: `setEnchant` define `LOCATION` e opcionalmente `ANCIENT=true`.
- **Configurações**: `SharedConfigTombstone$AllowedMagicItems.allowTabletOfRecall`, `ConfigTombstone.general.teleportDim`.

### 6.2 Consumidores (quem lê/usa estado)
- **`isEnchanted`**: lê `LOCATION` — retorna `true` se não for origem.
- **`isAncient`**: lê `ANCIENT` DataComponent.
- **`getTombPos`**: lê `LOCATION` DataComponent.
- **`doEffects`**: orquestra validação, busca de local seguro e teletransporte agendado.
- **`onSneakGrave`**: valida estado e cooldown antes de vincular novo túmulo.

### 6.3 Integrações Externas Confirmadas
- **ConfigTombstone**: gates `allowTabletOfRecall`, `teleportDim`.
- **ModTriggers.use_recall**: advancement disparado no sucesso do teletransporte.
- **ModDataComponents**: `LOCATION`, `ENCHANTED`, `ANCIENT`.
- **ISoulConsumer**: contrato de custo de alma.
- **EntityHelper**: cooldown global e verificação.
- **SpawnHelper**: localização de posição segura.
- **Helper.teleport**: execução do teletransporte.
- **CallbackHandler**: agendamento assíncrono do teletransporte.

## 7. Autoria, Estado e Evidências
| Item | Detalhe |
|---|---|
| **Autor do mod** | Corail (ovh.corail.tombstone) |
| **Versão analisada** | 9.5.6 (neoforge-1.21.1) |
| **JAR físico** | `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **SHA-256 JAR** | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **SHA-256 classe principal** | `781B1217A7295409F1BC24D9DD1448CB239A431DFE82DDF9DF6AF96704738555` |
| **Ferramentas** | JDK 21 `javap -p -s -c`, Vineflower (apoio), Get-FileHash |
| **Data da auditoria** | 2026-12-17 |
| **Nível de certificação** | **Nível 2 — Contrato técnico estático** (pendente validação SHA-exata completa) |
| **Estado** | ⚠️ **PENDENTE** — todas as 8 categorias identificadas, aguardando evidência SHA-exata para certificação. |
| **Lacunas declaradas** | Nenhuma material para nível 2. Validação física de teletransporte tratada como runtime/QA. |

## 8. Interoperabilidade e Pontos de Extensão Observados
| Ponto | Tipo | Descrição | Evidência |
|---|---|---|---|
| `allowTabletOfRecall` | Config gate | Habilita/desabilita registro do item | `SharedConfigTombstone$AllowedMagicItems.allowTabletOfRecall` |
| `teleportDim` | Config boolean | Permite teleporte transdimensional | `ConfigTombstone$General.teleportDim` |
| `ModTriggers.use_recall` | Advancement trigger | Disparado no sucesso do teletransporte | `ModTriggers.use_recall` linha 91 |
| `ModDataComponents.LOCATION` | DataComponent | Posição de túmulo vinculada | `setTombPos`/`getTombPos` |
| `ModDataComponents.ANCIENT` | DataComponent | Variante antiga com teletransporte em área | `setEnchant` linha 30–42 |
| `onSneakGrave` | Override | Vinculação manual a túmulo com shift | `onSneakGrave` linhas 0–58 |
| `EntityHelper.setGlobalItemCooldown` | Helper | Cooldown global pós-vinculação | `onSneakGrave` linha 35 |

---

**Observação de contabilidade semântica**: Tablet Of Recall é um **objeto semântico único** (`tablet_of_recall`) com variante contextual (ancient vs normal). Diferencia-se do Tablet Of Home por usar posição de túmulo armazenada (vinculação manual) em vez de ponto de respawn do jogador. Contribuição para o universo do provider: **+1 objeto identificado** (12/22 no provider).