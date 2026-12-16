# Tidal Claws — Dual-Action Claws (Left-Click Charged Tendon Launch + Right-Click Tidal Hook)

## 1. Identidade
- **Provider**: Cataclysm (`cataclysm`)
- **Versão do provider**: 3.33 (MC 1.21.1, NeoForge)
- **Artefato exato**: `L_Ender's Cataclysm 1.21.1-3.33.jar` — SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Classe principal**: `com.github.L_Ender.cataclysm.items.Tidal_Claws`
- **Registro**: `ModItems.TIDAL_CLAWS` (DeferredItem)
- **Tipo**: Item arma estendendo `Cataclysm_Weapon` e implementando `ILeftClick`
- **Estado no catálogo**: ✅ catalogado (contrato técnico estático nível 2)
- **Raiz semântica**: `tidal-claws` — identidade única com dois modos de ativação independentes (left-click carregado + right-click hook)

## 2. Ativação
### 2.1 Left-click carregado (melee + tendon launch)
- **Gatilho**: `onLeftClick(ItemStack, LivingEntity)` — chamado via interface `ILeftClick` quando jogador ataca com botão esquerdo.
- **Condição de carga**: `isCharged(player, stack)` → `player.getAttackStrengthScale(0.5f) >= 0.9f` (mesma lógica do Soul Render).
- **Requisitos**: item na mão principal (`stack.is(ModItems.TIDAL_CLAWS)`), `attacker instanceof Player`, carga ≥ 0.9.
- **Alvo**: raycast 16 blocos (`ClipContext` VISUAL, NONE fluid) → se `EntityHitResult` em mob hostil não aliado com line of sight → alvo = essa entidade; senão busca em AABB 16 blocos ao redor do jogador o mob hostil não aliado mais próximo com line of sight.
- **Efeito**: se alvo encontrado, invoca `launchTendonsAt(stack, attacker, target)`.
- **Cooldown**: nenhum cooldown de item nativo no left-click; limitação natural pelo attackStrengthScale.

### 2.2 Right-click (tidal hook projetil)
- **Gatilho**: `use(Level, Player, InteractionHand)` → inicia uso contínuo.
- **Animação**: `UseAnim.BOW` (herdado de `Cataclysm_Weapon.use` via `super.use`).
- **Duração máxima**: `getUseDuration = 72000` ticks (efetivamente ilimitado).
- **Condição de disparo imediato**: no `use` (não no release), se:
  - Server-side (`!level.isClientSide`)
  - `HOOK_FALLING` data attachment no player == `false` (não está caindo/usando hook ativo)
- **Efeito imediato**: spawna **1** `Tidal_Hook_Entity` com propriedades:
  - `setProperties(stack, 30.0, 12.0, player.getXRot(), player.getYRot(), 0.0, 1.5, 10.0/12.0 ≈ 0.8333)`
  - Anexa ao jogador (`copyPosition` implícito no construtor)
  - `creatorEntityUUID = player.getUUID()` (via `setFromEntityID` interno)
- **Data attachment**: seta `HOOK_FALLING = true` no player (marca hook ativo).
- **Liberação**: `releaseUsing` / `finishUsingItem` apenas reseta `HOOK_FALLING = false` (limpeza).
- **Cooldown**: nenhum cooldown de item explícito no right-click (controle via `HOOK_FALLING` attachment — só permite 1 hook ativo por vez).

## 3. Condições
### Left-click
- `attacker instanceof Player`
- `stack.is(ModItems.TIDAL_CLAWS)` (mão principal)
- `isCharged(player, stack) == true` (attackStrengthScale ≥ 0.9 em 0.5f)
- Alvo válido: mob hostil (`instanceof Mob`), não aliado (`!isAlliedTo` bilateral), line of sight, dentro de 16 blocos (raycast ou AABB search).

### Right-click
- `!level.isClientSide` (apenas server-side para spawn)
- `player.getData(HOOK_FALLING) == false` (não tem hook ativo)
- `player` válido

### `launchTendonsAt` (usado por ambos os modos)
- `level` não client-side para spawn
- `target != null`
- `TidalTentacleAttachment` no attacker não tem tentáculo ativo (`!hasTentacle()`)
- `TidalTentacleUtil.canLaunchTentacles(level, attacker) == true`
- Se condições falham → retorna `false` sem spawnar.

## 4. Efeitos
### 4.1 Left-click carregado → `launchTendonsAt` → `Tidal_Tentacle_Entity`
- Spawna **1** `Tidal_Tentacle_Entity`:
  - `copyPosition(attacker)`
  - `setCreatorEntityUUID(attacker.getUUID())`
  - `setFromEntityID(attacker.getId())`
  - `setToEntityID(target.getId())`
  - `setProgress(0.0f)`
  - Registra no attachment: `TidalTentacleUtil.setLastTentacle(attacker, tentacle)`
- Retorna `true` se spawnou, `false` caso contrário.

### 4.2 Right-click → `Tidal_Hook_Entity`
- Spawna **1** `Tidal_Hook_Entity` com `setProperties(stack, 30.0, 12.0, xRot, yRot, 0.0, 1.5, 0.8333)`:
  - Parâmetros: `maxDistance=30.0`, `maxLength=12.0`, `xRot`, `yRot`, `unk1=0.0`, `unk2=1.5`, `unk3=10.0/12.0`
- Seta `HOOK_FALLING = true` no player (previne segundo hook simultâneo).
- `startUsingItem` chamado (inicia animação de arco contínua).
- `finishUsingItem` / `releaseUsing` resetam `HOOK_FALLING = false`.

### 4.3 `Tidal_Tentacle_Entity` (entidade projetil)
- Classe: `com.github.L_Ender.cataclysm.entity.projectile.Tidal_Tentacle_Entity`
- Construtor: `(Level, LivingEntity owner, ItemStack stack)` — cria em posição do owner.
- Comportamento: conecta `fromEntity` (attacker) a `toEntity` (target); progress 0→1; definido na classe da entidade.

### 4.4 `Tidal_Hook_Entity` (entidade projetil)
- Classe: `com.github.L_Ender.cataclysm.entity.projectile.Tidal_Hook_Entity`
- Construtor: `(Level, LivingEntity owner, ItemStack stack)`
- `setProperties(stack, double maxDist, double maxLen, float xRot, float yRot, float unk1, float unk2, float unk3)`
- Comportamento: gancho projetil que puxa jogador ou entidade; definido na classe da entidade.

### 4.5 Attachments / Data
- `ModDataAttachments.TIDAL_TENTACLE_ATTACHMENT` → `TidalTentacleAttachment` (no attacker): rastreia tentáculo ativo (`hasTentacle`, `setLastTentacle`).
- `ModDataAttachments.HOOK_FALLING` → `Boolean` (no player): flag de hook ativo (true = hook voando/preso).

## 5. Parâmetros e Fórmulas
| Parâmetro | Fonte | Valor/Expressão |
|-----------|-------|-----------------|
| Left-click: carga mínima | `isCharged` | `getAttackStrengthScale(0.5f) >= 0.9f` |
| Left-click: raycast distance | bytecode `onLeftClick` | `16.0` blocos |
| Left-click: AABB search radius | bytecode `onLeftClick` | `16.0` blocos (inflate) |
| Right-click: animação | `getUseAnimation` (herdado) | `UseAnim.BOW` |
| Right-click: duração máxima | `getUseDuration` (herdado) | `72000` ticks |
| Hook: maxDistance | `setProperties` call | `30.0` |
| Hook: maxLength | `setProperties` call | `12.0` |
| Hook: unk2 (velocidade?) | `setProperties` call | `1.5f` |
| Hook: unk3 (ratio?) | `setProperties` call | `10.0/12.0 ≈ 0.8333f` |
| Tentacle: progress inicial | `launchTendonsAt` | `0.0f` |
| Encantabilidade | `getEnchantmentValue` | `16` |
| `isEnchantable` | bytecode | `true` |
| `canAttackBlock` / `getDestroySpeed` / `isCorrectToolForDrops` | bytecode | padrão de espada |

## 6. Produtores e Consumidores
### Produtores (esta ficha)
- `Tidal_Tentacle_Entity` — 1 spawnado no left-click carregado (se condições).
- `Tidal_Hook_Entity` — 1 spawnado no right-click (se sem hook ativo).
- Data attachments: `TIDAL_TENTACLE_ATTACHMENT` (tentáculo ativo), `HOOK_FALLING` (hook ativo).

### Consumidores (outras fichas / sistemas)
- `Tidal_Tentacle_Entity`, `Tidal_Hook_Entity` — consumidas pelo motor de entidades.
- `TidalTentacleAttachment` — capability/attachment no attacker, gerenciado por `TidalTentacleUtil`.
- `TidalTentacleUtil.canLaunchTentacles`, `retractFarTentacles`, `setLastTentacle` — utilitários estáticos consumidos aqui.
- `ModDataAttachments.TIDAL_TENTACLE_ATTACHMENT`, `HOOK_FALLING` — registrados em `ModDataAttachments`, consumidos aqui.
- `ModEntities.TIDAL_TENTACLE`, `TIDAL_HOOK` — tipos de entidade registrados, consumidos aqui.
- `ItemCooldowns` — não usado diretamente (controle via attachments).

## 7. Autoria e Cadeia de Custódia
- **Bytecode analisado**: `javap -c -p -s -cp scratch/cat-checkout/classes com.github.L_Ender.cataclysm.items.Tidal_Claws` (artefato exato SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`).
- **Arquivo de evidência**: `scratch/cat-analyses/tidal-claws-full.txt` (saída completa do `javap -c`).
- **Classe-fonte original**: `Tidal_Claws.java` (compilado no JAR do provider).
- **Data da análise**: 2026-12-15.
- **Responsável**: Catalogador (Big Pickle Zen) — OpenCode.
- **Observação**: Não há mixins, hooks mutadores ou overrides de runtime nesta classe; contrato puramente estático nível 2. Implementa interface `ILeftClick` do próprio mod.

## 8. Interoperabilidade Observável
- **Contrato mutador**: **NÃO** — esta ficha documenta apenas comportamento estático do item. Nenhum hook de API pública, capability, attachment ou evento exposto para terceiros.
- **Pontos de extensão passivos**:
  - `ModDataAttachments.TIDAL_TENTACLE_ATTACHMENT`, `HOOK_FALLING` — attachments de dados do mod; outros mods poderiam ler (read-only) via `LivingEntity.getData`.
  - `TidalTentacleUtil` — utilitários estáticos; não são API pública estável.
  - `ModEntities.TIDAL_TENTACLE`, `TIDAL_HOOK` — tipos de entidade registrados; behavior definido nas classes das entidades.
- **Integração futura (sem implementação)**: se Black Arcana / RPG Skill Tree adicionar perk de "Tidal Claws Mastery", parâmetros alvo seriam `hookMaxDistance`, `hookMaxLength`, `hookSpeed`, `tentacleRange`, `chargeThreshold`, `tentacleCooldown` (se adicionado).
- **Clean-room**: nenhuma implementação copiada; apenas descritores, bytecode e constantes extraídos do JAR original.