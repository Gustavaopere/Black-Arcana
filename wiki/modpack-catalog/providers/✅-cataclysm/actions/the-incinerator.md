# The Incinerator — Charged Bow (Right-Click Charge + Release Flame Strike Spiral)

## 1. Identidade
- **Provider**: Cataclysm (`cataclysm`)
- **Versão do provider**: 3.33 (MC 1.21.1, NeoForge)
- **Artefato exato**: `L_Ender's Cataclysm 1.21.1-3.33.jar` — SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Classe principal**: `com.github.L_Ender.cataclysm.items.The_Incinerator`
- **Registro**: `ModItems.THE_INCINERATOR` (DeferredItem)
- **Tipo**: Item arma estendendo `Cataclysm_Weapon` (que estende `SwordItem`), mas com `UseAnim.BOW`
- **Estado no catálogo**: ✅ catalogado (contrato técnico estático nível 2)
- **Raiz semântica**: `the-incinerator` — identidade única com ativação por uso direito carregado (bow charge + espiral de Flame Strike)

## 2. Ativação
- **Gatilho principal**: `use(Level, Player, InteractionHand)` → `Player.startUsingItem(hand)` inicia uso contínuo.
- **Animação**: `UseAnim.BOW` (arco).
- **Duração máxima**: `getUseDuration = 72000` ticks (efetivamente ilimitado; controle real via `releaseUsing`).
- **Liberação**: `releaseUsing(ItemStack, Level, LivingEntity, int timeLeft)` — chamado ao soltar botão ou duração acabar.
- **Condição de disparo**: `timeCharged = getUseDuration - timeLeft >= 60` ticks (mínimo 3s de carga).
- **Efeito**: se carregado ≥ 60t, executa **duas** sequências de spawn de `Flame_Strike_Entity`:
  1. **Espiral interna**: 10 iterações (`i=0..9`), raio `2.25 * (i+1)`, ângulo `yRot + 90° + i * 1.5°`.
  2. **Espiral externa**: 8 iterações (`i=0..7`), raio `1.25 * (i+1)`, ângulo `yRot + i * 45° + 72°` (offset 1.2566 rad).
- **Tick sonoro**: `onUseTick` toca `ModSounds.FLAME_BURST` (pitch 1.0, volume 1.0) exatamente quando `remainingUseTicks == 60`.
- **Cooldown**: `CMCommonConfig$Incinerator.cooldown` (config) aplicado via `ItemCooldowns.addCooldown` apenas server-side se pelo menos um Flame Strike spawnou.
- **Som final**: `ModSounds.SWORD_STOMP` (pitch 1.0, volume 1.0) ao completar carga ≥ 60t.
- **Screen shake**: `ScreenShake_Entity.ScreenShake(level, player.position(), 30.0f, 0.15f, 0, 30)` server-side.

### 2.1 Interação com escudo (off-hand)
- `use` verifica se o jogador tem um escudo na mão oposta (`ItemAbilities.SHIELD_BLOCK`) e se esse escudo **não** está em cooldown.
- Se escudo em off-hand com bloqueio disponível → `InteractionResultHolder.fail(stack)` (cancela uso do Incinerator).
- Caso contrário → inicia uso normal (`startUsingItem` + `consume`).

## 3. Condições
- Requer `living instanceof Player` e não client-side para spawn/cooldown/shake/som.
- Carga mínima: 60 ticks (3s).
- Validação de posição para cada Flame Strike (método privado `spawnFlameStrike`): checa bloco sólido abaixo (`isFaceSturdy UP`) e espaço vazio no bloco alvo (`isEmptyBlock` ou `collisionShape` vazio no eixo Y); faz raycast para baixo até Y alvo ≥ Y jogador.
- Escudo em off-hand com `SHIELD_BLOCK` disponível e sem cooldown bloqueia a ativação.

## 4. Efeitos
### 4.1 Right-click carregado (≥60t) → duas espirais de Flame Strike
**Espiral interna (10 strikes)**:
- Para `i = 0..9`:
  - `radius = 2.25 * (i+1)`
  - `angle = yRot + 90° + i * 1.5°` (em radianos: `toRadians(yRot + 90 + i*1.5)`)
  - `x = player.getX() + cos(angle) * radius`
  - `z = player.getZ() + sin(angle) * radius`
  - `y = floor(player.getY()) - 2` (base), ajustado para cima se bloco sólido
  - Spawna `Flame_Strike_Entity` via `spawnFlameStrike(x, y+heightOffset, z, yRot, 1.5f, i, i, level, 1.0f, player)`:
    - Parâmetros: `damage = 1.5f`, `unk1=i`, `unk2=i`, `unk3=0`, `piercing=false` (último parâmetro `0` = false)

**Espiral externa (8 strikes)**:
- Para `i = 0..7`:
  - `radius = 1.25 * (i+1)` — **NOTA**: bytecode usa `ldc2_w 1.25d` multiplicado por `(i+1)`; o raio base parece ser 1.25, não 2.5 como no Immolator.
  - `angle = yRot + i * 45° + 72°` (em radianos: `i * 2π/8 + 1.2566371f`)
  - `x, z` calculados igual acima
  - `y = floor(player.getY()) - 2` (base), ajustado
  - Spawna `Flame_Strike_Entity` via `spawnFlameStrike(x, y+heightOffset, z, yRot, 3, i, level, 1.0f, player)`:
    - Parâmetros: `damage = 3.0f` (terceiro parâmetro numérico = 3), `unk1=i`, `unk2=0`, `piercing=false`

### 4.2 `Flame_Strike_Entity` (entidade de efeito)
- Classe: `com.github.L_Ender.cataclysm.entity.effect.Flame_Strike_Entity`
- Construtor: `(Level, double x, double y, double z, float yRot, int unk1, int unk2, int unk3, float damage, float unk4, float unk5, boolean piercing, LivingEntity owner)`
- Comportamento: coluna de fogo + dano em área; definido na classe da entidade.

### 4.3 Tick sonoro (`onUseTick`)
- Quando `remainingUseTicks == 60`: toca `ModSounds.FLAME_BURST` no `LivingEntity` (pitch 1.0, volume 1.0).

### 4.4 Escudo
- `canDisableShield` retorna `true` sempre — o Incinerator pode desativar escudos ao atacar.
- `canPerformAction` permite `DEFAULT_SWORD_ACTIONS` (ações padrão de espada).

## 5. Parâmetros e Fórmulas
| Parâmetro | Fonte | Valor/Expressão |
|-----------|-------|-----------------|
| Animação uso | `getUseAnimation` | `UseAnim.BOW` |
| Duração máxima uso | `getUseDuration` | `72000` ticks |
| Carga mínima | bytecode `releaseUsing` | `≥ 60` ticks (3s) |
| Cooldown item | `CMCommonConfig$Incinerator.cooldown` | config |
| Espiral interna: iterações | bytecode `releaseUsing` | `10` (i=0..9) |
| Espiral interna: raio | bytecode | `2.25 * (i+1)` |
| Espiral interna: ângulo base | bytecode | `yRot + 90°` |
| Espiral interna: step angular | bytecode | `1.5°` por iteração |
| Espiral externa: iterações | bytecode `releaseUsing` | `8` (i=0..7) |
| Espiral externa: raio | bytecode | `1.25 * (i+1)` |
| Espiral externa: ângulo step | bytecode | `45°` (2π/8) + offset `72°` (1.2566 rad) |
| Y base spawn | bytecode | `floor(player.getY()) - 2` |
| Dano espiral interna | bytecode call | `1.5f` |
| Dano espiral externa | bytecode call | `3.0f` (parâmetro `3`) |
| Tick sonoro aviso | `onUseTick` | `remainingUseTicks == 60` → `ModSounds.FLAME_BURST` |
| Som final | `releaseUsing` sucesso | `ModSounds.SWORD_STOMP` (pitch 1.0, vol 1.0) |
| Screen shake | `releaseUsing` sucesso | magnitude 30.0f, freq 0.15f, delay 0, duration 30t |
| Encantabilidade | `getEnchantmentValue` | `16` |
| `isEnchantable` | bytecode | `true` |
| `canDisableShield` | bytecode | `true` (sempre) |
| `canPerformAction` | bytecode | `DEFAULT_SWORD_ACTIONS` |
| `canAttackBlock` / `getDestroySpeed` / `isCorrectToolForDrops` | bytecode | padrão de espada (teia 15.0f, SWORD_EFFICIENT 1.5f) |

## 6. Produtores e Consumidores
### Produtores (esta ficha)
- `Flame_Strike_Entity` — 18 spawnados no release (10 interna + 8 externa).
- Cooldown de item (`ItemCooldowns`) — server-side.
- Screen shake + sons (FLAME_BURST durante carga, SWORD_STOMP no release) — server-side.

### Consumidores (outras fichas / sistemas)
- `Flame_Strike_Entity` consumida pelo motor de entidades/efeitos.
- Config `CMCommonConfig$Incinerator` (cooldown) — definido em `CMCommonConfig`, consumido aqui.
- `ModSounds.FLAME_BURST`, `ModSounds.SWORD_STOMP` — registrados em `ModSounds`, consumidos aqui.
- `ScreenShake_Entity` — entidade de efeito visual, consumida aqui.
- `ItemCooldowns` — sistema vanilla/NeoForge.
- Escudo (off-hand) — verifica `ItemAbilities.SHIELD_BLOCK` e cooldown do escudo.

## 7. Autoria e Cadeia de Custódia
- **Bytecode analisado**: `javap -c -p -s -cp scratch/cat-checkout/classes com.github.L_Ender.cataclysm.items.The_Incinerator` (artefato exato SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`).
- **Arquivo de evidência**: `scratch/cat-analyses/the-incinerator-full.txt` (saída completa do `javap -c`).
- **Classe-fonte original**: `The_Incinerator.java` (compilado no JAR do provider).
- **Data da análise**: 2026-12-15.
- **Responsável**: Catalogador (Big Pickle Zen) — OpenCode.
- **Observação**: Não há mixins, hooks mutadores ou overrides de runtime nesta classe; contrato puramente estático nível 2.

## 8. Interoperabilidade Observável
- **Contrato mutador**: **NÃO** — esta ficha documenta apenas comportamento estático do item. Nenhum hook de API pública, capability, attachment ou evento exposto para terceiros.
- **Pontos de extensão passivos**:
  - `CMCommonConfig$Incinerator` (config) — altera cooldown sem recompilar.
  - `ModSounds.FLAME_BURST`, `ModSounds.SWORD_STOMP` — resource pack pode substituir sons.
  - `Flame_Strike_Entity` — entidade registrada em `ModEntities`; comportamento definido na classe da entidade.
- **Integração futura (sem implementação)**: se Black Arcana / RPG Skill Tree adicionar perk de "Incinerator Mastery", parâmetros alvo seriam `cooldown`, `innerSpiralCount`, `outerSpiralCount`, `innerRadiusMultiplier`, `outerRadiusMultiplier`, `innerDamage`, `outerDamage`, `minChargeTicks`.
- **Clean-room**: nenhuma implementação copiada; apenas descritores, bytecode e constantes extraídos do JAR original.