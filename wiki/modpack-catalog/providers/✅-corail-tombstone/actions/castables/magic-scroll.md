# Magic Scroll

## 1. Identidade
- **Mod**: Corail Tombstone (tombstone)
- **Versão do JAR analisado**: 9.5.6 (neoforge-1.21.1)
- **SHA-256 do JAR**: `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`
- **Classe principal**: `ovh.corail.tombstone.item.ItemMagicScroll` (item registry name: `magic_scroll`)
- **SHA-256 da classe**: `4BA7A5C72F209B613BC4D54EDDDDD8A7AB7B4EED2F8CFDCE3550E2DC1759F7D5`
- **Hierarquia**: `ItemMagicScroll` → `ItemScroll` → `ItemGeneric`
- **Registro de item**: `ModItems.MAGIC_SCROLL` → `tombstone:magic_scroll`
- **Estado de catálogo**: ⚠️ **PENDENTE** — contrato técnico estático em análise, aguardando evidência SHA-exata completa.

## 2. Ativação e Condições
### 2.1 Elegibilidade (configuração)
- **Gate principal**: `SharedConfigTombstone.allowed_magic_items.allowMagicScroll` (boolean, default `true`).
  - Evidência: construtor linha 21–32 — `super("magic_scroll", SharedConfigTombstone.allowed_magic_items.allowMagicScroll::get)`.
- **Configurações adicionais** (em `ConfigTombstone.magic_item`):
  - `levelMaxMagicScrolls` (int, default 255) — limite máximo de nível de efeito.
  - `scrollDuration` (int, default 180) — duração do efeito em ticks.

### 2.2 Despertar ("wake-up") — mecanismo passivo automático
- **Trigger**: `inventoryTick` a cada minuto enquanto item está no inventário de `ServerPlayer`.
- **Pré-condições**: item não está "desperto" (`getMagicEffect` retorna `Optional.empty`).
- **Roll**: `RANDOM.nextInt(levelMaxMagicScrolls + 1)` (0–255).
  - Armazenado em `ModDataComponents.EFFECT_ID` (String ResourceLocation).
- **Cooldown**: 1 minuto (`TimeHelper.tickFromMinute(1)`).
- **Sucesso**: sempre — qualquer efeito é permitido.

### 2.3 Uso ativo (após "desperto")
- **Ação**: `use` (herdado de `ItemScroll`) — inicia "casting" padrão.
- **Pré-condição**: `canEnchant` exige `isEnchanted(stack) == true`.
- **Encantamento em túmulo** (`setEnchant` em `ISoulConsumer`):
  - Requer `isWakeUp == true`.
  - Custo: **1 alma** (`ConsumeResult.success(1)`).
  - Define `ENCHANTED = true` (DataComponent boolean).
- **Execução do efeito** (`doEffects`, linhas 12–85):
  - Só roda no servidor (`ServerLevel`, `ServerPlayer`).
  - Valida `EFFECT_ID` presente.
  - Aplica efeito a entidades vivas dentro de raio 3 blocos do jogador.
  - Configura duração: `duration + glyphographer_level × 0.1f` (floor).
  - Dispara `cast_on_ally` advancement para cada entidade afetada.
  - Retorna `true`.

## 3. Efeitos e Parâmetros
| Parâmetro | Valor / Fórmula | Fonte (classe:método:instrução) | Unidade / Notas |
|---|---|---|---|
| **Roll máximo** | `RANDOM.nextInt(levelMaxMagicScrolls + 1)` | `getAmplifier:12` (usa config `levelMaxMagicScrolls`) | 0–255 |
| **Duração base** | `scrollDuration` (config) | `ConfigTombstone.magic_item.scrollDuration` | Ticks |
| **Bônus Glyphographer** | `glyphographer_level × 0.1f` | `EntityHelper.getPerkLevelWithBonus` linha 67 | Adiciona a duração |
| **Raio de aplicação** | 3.0 blocos | `getBoundingBox.inflate(3.0d, 0, 3.0d)` | Área de efeito |
| **Custo de encantamento** | 1 alma | `ISoulConsumer.setEnchant` linha 0 | Unidade de alma |
| **Cooldown wake-up** | 60 ticks (1 minuto) | `TimeHelper.tickFromMinute(1)` | Intervalo entre rolls |
| **Consumo de durabilidade** | Nenhum (usa NBT, não consome stack) | Sem `stack.shrink()` em uso | Item não é consumido |

## 4. Alvos, Área e Forma
- **Alvo**: entidades vivas dentro de raio 3 blocos do jogador (`ServerPlayer` que ativou o uso).
- **Seleção**: todas as entidades (`getEntities`) dentro do raio, filtradas por `isAlive()` e `canBeAffected()`.
- **Forma**: efeito de área radial, sem projétil ou linha de visão.
- **Efeito**: aplica `MobEffectInstance` com efeito aleatório do pool configurado.
- **Exclusão**: entidades mortas (`!isAlive()`) e jogadores que não podem ser afetados pelo efeito (`!canBeAffected()`).

## 5. Custos, Cooldowns e Recursos
| Recurso | Valor | Tipo | Evidência |
|---|---|---|---|
| **Alma (encantamento)** | 1 | Consumível (ISoulConsumer) | `setEnchant:0–3` → `ConsumeResult.success(1)` |
| **Durabilidade do item** | 0 (não consome) | ItemStack | Sem `stack.shrink()` em uso |
| **Cooldown interno** | 60 ticks (1 minuto) | Inventory tick | `TimeHelper.atInterval` com 60 ticks |
| **Duração do efeito** | `scrollDuration + glyphographer_level×0.1f` | Config + perk | Floor aplicado |
| **Roll persistido** | String em `ModDataComponents.EFFECT_ID` | DataComponent | Sem sincronização cliente |

## 6. Produtores e Consumidores (Cadeia Causal)
### 6.1 Produtores (quem cria/define estado)
- **Registro**: `ModItems.MAGIC_SCROLL` → `ItemMagicScroll()` construtor.
- **Roll aleatório**: `inventoryTick` (server) → `RANDOM.nextInt(levelMax+1)`.
- **Efeito**: `setRandomMagicEffect` escreve `EFFECT_ID` (ResourceLocation) em DataComponent.
- **Encantamento**: `setEnchant` define `ENCHANTED=true`.
- **Configurações**: `SharedConfigTombstone$AllowedMagicItems.allowMagicScroll` e `ConfigTombstone.magic_item.levelMaxMagicScrolls`.

### 6.2 Consumidores (quem lê/usa estado)
- **`getMagicEffect`** (método privado): lê `EFFECT_ID` → `RegistryHelper.getEffect` → retorna `MobEffect`.
- **`getMagicEffectInstance`**: cria `MobEffectInstance` com duração configurada.
- **`doEffects`**: aplica efeito a entidades, dispara advancement, adiciona tooltip.
- **`isEnchanted`/`canEnchant`**: lê `ENCHANTED` DataComponent.
- **`inventoryTick`**: chama `setRandomMagicEffect` se não `ENCHANTED`.

### 6.3 Integrações Externas Confirmadas
- **ConfigTombstone**: gates `allowMagicScroll`, `levelMaxMagicScrolls`, `scrollDuration`.
- **ModPerks.glyphographer**: bônus +10% duração por nível.
- **ModTriggers.cast_on_ally**: advancement para cada entidade afetada.
- **ModDataComponents**: `ENCHANTED`, `EFFECT_ID`.
- **ISoulConsumer**: contrato de custo de alma (1) para encantamento.
- **RegistryHelper**: resolução de efeitos via ResourceLocation.
- **EffectHelper**: adição de efeitos ao jogador.

## 7. Autoria, Estado e Evidências
| Item | Detalhe |
|---|---|
| **Autor do mod** | Corail (ovh.corail.tombstone) |
| **Versão analisada** | 9.5.6 (neoforge-1.21.1) |
| **JAR físico** | `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **SHA-256 JAR** | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **SHA-256 classe principal** | `4BA7A5C72F209B613BC4D54EDDDDD8A7AB7B4EED2F8CFDCE3550E2DC1759F7D5` |
| **Ferramentas** | JDK 21 `javap -p -s -c`, Vineflower (apoio), Get-FileHash |
| **Data da auditoria** | 2026-12-17 |
| **Nível de certificação** | **Nível 2 — Contrato técnico estático** (pendente validação SHA-exata completa) |
| **Estado** | ⚠️ **PENDENTE** — todas as 8 categorias identificadas, aguardando evidência SHA-exata para certificação. |
| **Lacunas declaradas** | Nenhuma material para nível 2. Implementação de `getMagicEffect` usa `RegistryHelper.getEffect` (chamada confirmada, implementação interna não auditada). Networking/sincronização de DataComponents não auditados (fora do escopo estático). |

## 8. Interoperabilidade e Pontos de Extensão Observados
| Ponto | Tipo | Descrição | Evidência |
|---|---|---|---|
| `allowMagicScroll` | Config gate | Habilita/desabilita registro do item | `SharedConfigTombstone$AllowedMagicItems.allowMagicScroll` linha 24 |
| `levelMaxMagicScrolls` | Config int | Limite máximo de nível de efeito | `ConfigTombstone.magic_item.levelMaxMagicScrolls` linha 6 |
| `scrollDuration` | Config int | Duração base do efeito | `ConfigTombstone.magic_item.scrollDuration` linha 6 |
| `ModPerks.glyphographer` | Perk (nível) | +10% duração por nível | `EntityHelper.getPerkLevelWithBonus` linha 67 |
| `ModTriggers.cast_on_ally` | Advancement trigger | Disparado para cada entidade afetada | `ModTriggers.cast_on_ally` linha 65 |
| `ModDataComponents.ENCHANTED` | DataComponent | Estado de encantamento do item | `ItemStack.getOrDefault(ENCHANTED)` linha 1 |
| `ModDataComponents.EFFECT_ID` | DataComponent | ResourceLocation do efeito aleatório | `setRandomMagicEffect` linha 9 |
| `ISoulConsumer.setEnchant` | API de custo | 1 alma para encantar em túmulo | `ISoulConsumer$ConsumeResult.success(1)` linha 0 |

---
**Observação de contabilidade semântica**: Magic Scroll é um **objeto semântico único** (`magic_scroll`) com comportamento determinístico após wake-up: efeito aleatório de curta duração aplicado a entidades próximas. A ficha cobre o contrato completo do item, desde o roll passivo até a aplicação do efeito. Contribuição para o universo do provider: **+1 objeto identificado** (6/22 no provider, 6/22 no total geral).