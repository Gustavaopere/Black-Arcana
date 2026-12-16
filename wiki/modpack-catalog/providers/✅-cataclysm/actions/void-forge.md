# Void Forge — Pickaxe + Right-Click on Block (7-Direction Void Rune Burst)

## 1. Identidade
- **Provider**: Cataclysm (`cataclysm`)
- **Versão do provider**: 3.33 (MC 1.21.1, NeoForge)
- **Artefato exato**: `L_Ender's Cataclysm 1.21.1-3.33.jar` — SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Classe principal**: `com.github.L_Ender.cataclysm.items.Void_forge`
- **Registro**: `ModItems.VOID_FORGE` (DeferredItem)
- **Tipo**: Ferramenta estendendo `PickaxeItem` (Tier custom, propriedades de item)
- **Estado no catálogo**: ✅ catalogado (contrato técnico estático nível 2)
- **Raiz semântica**: `void-forge` — identidade única com dois comportamentos: melee (hurtEnemy knockback+sound) e useOn (clique direito em bloco → 7 direções de Void Rune)

## 2. Ativação
### 2.1 Melee (hurtEnemy)
- **Gatilho**: `hurtEnemy(ItemStack, LivingEntity target, LivingEntity attacker)` — chamado automaticamente ao acertar entidade viva.
- **Condição**: `!level.isClientSide` (apenas server-side).
- **Efeito**:
  - Toca `ModSounds.HAMMERTIME` no `target` (pitch 0.5, volume 0.5).
  - Aplica knockback no `target`: vetor `(attacker.getX() - target.getX(), 1.0, attacker.getZ() - target.getZ())` → `target.knockback(1.0, dx, dz)`.
- **Retorno**: `true` (processou).

### 2.2 UseOn (clique direito em bloco)
- **Gatilho**: `useOn(UseOnContext)` — chamado ao clicar direito em bloco com o item.
- **Condição de ativação especial**: 
  - `context.getItemInHand() == player.getMainHandItem()` (item na mão principal).
  - Se não → delega para `super.useOn` (comportamento padrão de picareta).
- **Execução**: imediata (não usa `startUsingItem`, sem animação de carga).
- **Efeito**: se condição atendida, executa:
  1. **Som + Screen Shake**: `ModSounds.EXPLOSION` no player (sound source PLAYERS, pitch 1.5, volume `1.0 / (0.4 + random.nextFloat() * 0.8)` → range ~0.83 a 2.5). `ScreenShake_Entity.ScreenShake(level, player.position(), 30.0f, 0.1f, 0, 30)`.
  2. **7 direções baseadas no lookAngle**: cria array de 7 `Vec3`:
     - `[0]` = `lookAngle` (direção exata do olhar)
     - `[1]` = `lookAngle.yRot(0.3f)` (rotacionado +0.3 rad ≈ +17° no yaw)
     - `[2]` = `lookAngle.yRot(-0.3f)` (-17°)
     - `[3]` = `lookAngle.yRot(0.6f)` (+34°)
     - `[4]` = `lookAngle.yRot(-0.6f)` (-34°)
     - `[5]` = `lookAngle.yRot(0.9f)` (+52°)
     - `[6]` = `lookAngle.yRot(-0.9f)` (-52°)
  3. **Para cada direção (7 iterações)**, spawna 5 runas em linha radial:
     - Cooldown aplicado **uma vez por direção** (7x cooldown total!): `ItemCooldowns.addCooldown(this, CMCommonConfig$VoidForge.cooldown)` dentro do loop das 7 direções.
     - Para `j = 0..4` (5 runas por direção):
       - `radius = 1.75 * (j+1)`
       - `unk2 = j * (j+1)` (0, 2, 6, 12, 20)
       - `x = player.getX() + cos(atan2(dir.z, dir.x)) * radius`
       - `y = player.getY() + 1` (base elevada 1 bloco)
       - `z = player.getZ() + sin(atan2(dir.z, dir.x)) * radius`
       - Spawna via `spawnFangs(x, y, z, floorY-3, angle, unk2, level, player)` → `floorY = floor(player.getY()) - 3`
- **Retorno**: `InteractionResult.SUCCESS` se condição especial atendida; senão `super.useOn`.

## 3. Condições
### Melee
- `!level.isClientSide` (server-side only).

### UseOn especial
- `context.getItemInHand() == player.getMainHandItem()` (item na mão principal ativa).
- Server-side para spawn/cooldown/shake/som (bloco executado sem checar `isClientSide` explicitamente, mas `level` do context é server-level no uso normal).

### `spawnFangs` (válido para Void Forge e Void Core — lógica idêntica)
- Validação de chão: `BlockPos.containing(x, y, z)` → `below()` → checa `isFaceSturdy(UP)` + `isEmptyBlock` ou `collisionShape.max(Y)`.
- Se válido: spawna `Void_Rune_Entity(level, x, y+heightOffset, z, angle, unk2, damage, player)`.
- `damage = CMCommonConfig$VoidForge.runeDamage` (config, double → float).
- Retorna `true` se spawnou, `false` caso contrário.

## 4. Efeitos
### 4.1 Melee hit
- Som `HAMMERTIME` no alvo (pitch 0.5, vol 0.5).
- Knockback 1.0 no vetor attacker→target (horizontal) + up 1.0.

### 4.2 UseOn especial → 35 Void Runas (7 direções × 5 runas)
**Por direção (7 total)**:
- Ângulo base = `atan2(dir.z, dir.x)` da direção rotacionada.
- Para `j = 0..4`:
  - `radius = 1.75 * (j+1)` → 1.75, 3.5, 5.25, 7.0, 8.75 blocos
  - `unk2 = j * (j+1)` → 0, 2, 6, 12, 20
  - `x = player.getX() + cos(angle) * radius`
  - `z = player.getZ() + sin(angle) * radius`
  - `y = player.getY() + 1`
  - `floorY = floor(player.getY()) - 3`
  - Spawna `Void_Rune_Entity` com `damage = CMCommonConfig$VoidForge.runeDamage`, `unk2` variável.

**Cooldown**: aplicado **7 vezes** (uma por direção) → efetivamente `7 * cooldown` ticks de espera antes de poder usar novamente (cada `addCooldown` sobrescreve/estende o cooldown do item).

### 4.3 `Void_Rune_Entity`
- Classe: `com.github.L_Ender.cataclysm.entity.projectile.Void_Rune_Entity`
- Construtor: `(Level, double x, double y, double z, float angle, int unk2, float damage, LivingEntity owner)`
- Comportamento: projétil de vazio; definido na classe da entidade.

### 4.4 Som + Shake no UseOn
- `ModSounds.EXPLOSION` no player (PLAYERS, pitch 1.5, volume aleatório `1.0/(0.4+rand*0.8)`).
- `ScreenShake_Entity.ScreenShake(level, player.position(), 30.0f, 0.1f, 0, 30)`.

## 5. Parâmetros e Fórmulas
| Parâmetro | Fonte | Valor/Expressão |
|-----------|-------|-----------------|
| Melee: som | `hurtEnemy` | `ModSounds.HAMMERTIME` (pitch 0.5, vol 0.5) |
| Melee: knockback strength | `hurtEnemy` | `1.0` (horizontal + vertical) |
| UseOn: condição mão principal | `useOn` | `stack == player.getMainHandItem()` |
| UseOn: direções | bytecode | `7` (lookAngle + ±0.3, ±0.6, ±0.9 rad) |
| UseOn: runas por direção | bytecode | `5` (j=0..4) |
| UseOn: raio por runa j | bytecode | `1.75 * (j+1)` |
| UseOn: unk2 por runa j | bytecode | `j * (j+1)` |
| UseOn: Y base spawn | bytecode | `player.getY() + 1` |
| UseOn: floorY validação | bytecode | `floor(player.getY()) - 3` |
| UseOn: cooldown por direção | bytecode loop | `CMCommonConfig$VoidForge.cooldown` (aplicado 7x) |
| UseOn: som | bytecode | `ModSounds.EXPLOSION` (PLAYERS, pitch 1.5, vol `1/(0.4+rand*0.8)`) |
| UseOn: screen shake | bytecode | magnitude 30.0f, freq 0.1f, delay 0, duration 30t |
| Dano runa | `CMCommonConfig$VoidForge.runeDamage` | config (double → float) |
| Cooldown base (por direção) | `CMCommonConfig$VoidForge.cooldown` | config |
| Encantabilidade | `getEnchantmentValue` | `16` |
| `isValidRepairItem` | bytecode | `false` (não reparável em bigorna) |
| `setDamage` | bytecode | `super.setDamage(stack, 0)` — **dano sempre zerado** (item não gasta durabilidade) |
| `canDisableShield` | bytecode | `true` (sempre) |
| `canAttackBlock` / `getDestroySpeed` / `isCorrectToolForDrops` | bytecode | herdados de `PickaxeItem` (padrão vanilla) |

## 6. Produtores e Consumidores
### Produtores (esta ficha)
- `Void_Rune_Entity` — 35 spawnadas no UseOn especial (7 dirs × 5), 0 no melee.
- Cooldown de item (`ItemCooldowns`) — 7x por UseOn especial (server-side).
- Screen shake + som `EXPLOSION` — no UseOn especial.
- Som `HAMMERTIME` + knockback — no melee hit.

### Consumidores (outras fichas / sistemas)
- `Void_Rune_Entity` consumida pelo motor de entidades.
- Config `CMCommonConfig$VoidForge` (cooldown, runeDamage) — definido em `CMCommonConfig`, consumido aqui.
- `ModSounds.HAMMERTIME`, `ModSounds.EXPLOSION` — registrados em `ModSounds`, consumidos aqui.
- `ScreenShake_Entity` — entidade de efeito visual, consumida aqui.
- `ItemCooldowns` — sistema vanilla/NeoForge (aplicado 7x por ativação).
- `PickaxeItem` vanilla — comportamento padrão de mineração (delegado se não mão principal).

## 7. Autoria e Cadeia de Custódia
- **Bytecode analisado**: `javap -c -p -s -cp scratch/cat-checkout/classes com.github.L_Ender.cataclysm.items.Void_forge` (artefato exato SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`).
- **Arquivo de evidência**: `scratch/cat-analyses/void-forge-full.txt` (saída completa do `javap -c`).
- **Classe-fonte original**: `Void_forge.java` (compilado no JAR do provider).
- **Data da análise**: 2026-12-15.
- **Responsável**: Catalogador (Big Pickle Zen) — OpenCode.
- **Observação**: Não há mixins, hooks mutadores ou overrides de runtime nesta classe; contrato puramente estático nível 2. Estende `PickaxeItem` vanilla, não `Cataclysm_Weapon`.

## 8. Interoperabilidade Observável
- **Contrato mutador**: **NÃO** — esta ficha documenta apenas comportamento estático do item. Nenhum hook de API pública, capability, attachment ou evento exposto para terceiros.
- **Pontos de extensão passivos**:
  - `CMCommonConfig$VoidForge` (config) — altera cooldown e dano sem recompilar.
  - `ModSounds.HAMMERTIME`, `ModSounds.EXPLOSION` — resource pack pode substituir sons.
  - `Void_Rune_Entity` — entidade registrada em `ModEntities`; comportamento definido na classe da entidade (compartilhada com Void Core).
  - Tier da picareta — definido no registro do item (fora desta classe), afeta velocidade de mineração, durabilidade base, nível de colheita.
- **Integração futura (sem implementação)**: se Black Arcana / RPG Skill Tree adicionar perk de "Void Forge Mastery", parâmetros alvo seriam `cooldown`, `runeDamage`, `directionsCount`, `runesPerDirection`, `radiusMultiplier`, `unk2Formula`, `explosionSoundPitch`, `screenShakeParams`, `knockbackStrength`, `durabilityBehavior` (atualmente `setDamage` zera dano).
- **Clean-room**: nenhuma implementação copiada; apenas descritores, bytecode e constantes extraídos do JAR original.