# The Immolator — Charged Spear (Right-Click Charge + Release Fire Ring)

## 1. Identidade
- **Provider**: Cataclysm (`cataclysm`)
- **Versão do provider**: 3.33 (MC 1.21.1, NeoForge)
- **Artefato exato**: `L_Ender's Cataclysm 1.21.1-3.33.jar` — SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Classe principal**: `com.github.L_Ender.cataclysm.items.The_Immolator`
- **Registro**: `ModItems.THE_IMMOLATOR` (DeferredItem)
- **Tipo**: Item arma estendendo `Cataclysm_Weapon` (que estende `SwordItem`)
- **Estado no catálogo**: ✅ catalogado (contrato técnico estático nível 2)
- **Raiz semântica**: `the-immolator` — identidade única com ativação por uso direito carregado (spear charge + anel de fogo)

## 2. Ativação
- **Gatilho principal**: `use(Level, Player, InteractionHand)` → `Player.startUsingItem(hand)` inicia uso contínuo.
- **Animação**: `UseAnim.SPEAR` (lança).
- **Duração máxima**: `getUseDuration = 72000` ticks (efetivamente ilimitado; controle real via `releaseUsing`).
- **Liberação**: `releaseUsing(ItemStack, Level, LivingEntity, int timeLeft)` — chamado ao soltar botão ou duração acabar.
- **Condição de disparo**: `timeCharged = getUseDuration - timeLeft >= 10` ticks (mínimo 0.5s de carga).
- **Efeito**: se carregado ≥ 10t, executa **duas** sequências de spawn:
  1. **Anel interno**: 5 iterações (`i=0..4`), raio `1.5 * (i+1)`, ângulo `yRot + i * 180°` (i * PI radianos), spawnando `Flame_Strike_Entity`.
  2. **Anel externo**: 8 iterações (`i=0..7`), raio `2.5 * (i+1)`, ângulo `yRot + i * 90° + 72°` (i * 2*PI/8 + 1.2566 rad), spawnando `Flame_Strike_Entity`.
- **Tick sonoro**: `onUseTick` toca `ModSounds.FLAME_BURST` (pitch 1.0, volume 1.0) exatamente quando `remainingUseTicks == 60` (ou seja, 60 ticks antes do fim da duração máxima — na prática, aviso sonoro durante a carga).
- **Cooldown**: `CMCommonConfig$Immolator.cooldown` (config) aplicado via `ItemCooldowns.addCooldown` apenas server-side se pelo menos um Flame Strike spawnou.
- **Som final**: `ModSounds.SWORD_STOMP` (pitch 1.0, volume 1.0) ao completar carga ≥ 10t.
- **Screen shake**: `ScreenShake_Entity.ScreenShake(level, player.position(), 30.0f, 0.15f, 0, 30)` server-side.

## 3. Condições
- Requer `living instanceof Player` e não client-side para spawn/cooldown/shake/som.
- Carga mínima: 10 ticks (0.5s).
- Validação de posição para cada Flame Strike (método privado `spawnFlameStrike`): checa bloco sólido abaixo (`isFaceSturdy UP`) e espaço vazio no bloco alvo (`isEmptyBlock` ou `collisionShape` vazio no eixo Y); faz raycast para baixo até Y alvo ≥ Y jogador.

## 4. Efeitos
### 4.1 Right-click carregado (≥10t) → dois anéis de Flame Strike
**Anel interno (5 strikes)**:
- Para `i = 0..4`:
  - `radius = 1.5 * (i+1)`
  - `angle = yRot + i * π` (180° por step — alterna lados opostos)
  - `x = player.getX() + cos(angle) * radius`
  - `z = player.getZ() + sin(angle) * radius`
  - `y = floor(player.getY()) + 1` (base elevada 1 bloco)
  - Spawna `Flame_Strike_Entity` via `spawnFlameStrike(x, y, z, yRot, 0, 0, 0, level, 6.0f, player)`:
    - Parâmetros: `damage = 6.0f`, `unk1=0`, `unk2=0`, `unk3=0`, `piercing=false` (último parâmetro `false` = 0 no bytecode)

**Anel externo (8 strikes)**:
- Para `i = 0..7`:
  - `radius = 2.5 * (i+1)`
  - `angle = yRot + i * (2π/8) + 1.2566371f` (45° por step + offset 72°)
  - `x, z` calculados igual acima
  - `y = floor(player.getY()) + 1`
  - Spawna `Flame_Strike_Entity` com `spawnFlameStrike(x, y, z, yRot, 3, i, level, 6.0f, player)`:
    - Parâmetros: `damage = 6.0f`, `unk1=3`, `unk2=i` (índice), `unk3=0`, `piercing=false`

### 4.2 `Flame_Strike_Entity` (entidade de efeito)
- Classe: `com.github.L_Ender.cataclysm.entity.effect.Flame_Strike_Entity`
- Construtor observado: `(Level, double x, double y, double z, float yRot, int unk1, int unk2, int unk3, float damage, float unk4, float unk5, boolean piercing, LivingEntity owner)`
- Comportamento: efeito visual de coluna de fogo + dano em área; definido na classe da entidade (fora deste contrato).

### 4.3 Tick sonoro (`onUseTick`)
- Quando `remainingUseTicks == 60`: toca `ModSounds.FLAME_BURST` no `LivingEntity` (pitch 1.0, volume 1.0).

## 5. Parâmetros e Fórmulas
| Parâmetro | Fonte | Valor/Expressão |
|-----------|-------|-----------------|
| Animação uso | `getUseAnimation` | `UseAnim.SPEAR` |
| Duração máxima uso | `getUseDuration` | `72000` ticks |
| Carga mínima | bytecode `releaseUsing` | `≥ 10` ticks (0.5s) |
| Cooldown item | `CMCommonConfig$Immolator.cooldown` | config |
| Anel interno: iterações | bytecode `releaseUsing` | `5` (i=0..4) |
| Anel interno: raio | bytecode | `1.5 * (i+1)` |
| Anel interno: ângulo step | bytecode | `π` rad (180°) por iteração |
| Anel externo: iterações | bytecode `releaseUsing` | `8` (i=0..7) |
| Anel externo: raio | bytecode | `2.5 * (i+1)` |
| Anel externo: ângulo step | bytecode | `2π/8` (45°) + offset `1.2566371f` (72°) |
| Y base spawn | bytecode | `floor(player.getY()) + 1` |
| Dano Flame Strike | bytecode `spawnFlameStrike` call | `6.0f` (hardcoded no call) |
| Tick sonoro aviso | `onUseTick` | `remainingUseTicks == 60` → `ModSounds.FLAME_BURST` |
| Som final | `releaseUsing` sucesso | `ModSounds.SWORD_STOMP` (pitch 1.0, vol 1.0) |
| Screen shake | `releaseUsing` sucesso | magnitude 30.0f, freq 0.15f, delay 0, duration 30t |
| Encantabilidade | `getEnchantmentValue` | `16` |
| `isEnchantable` | bytecode | `true` |
| `canDisableShield` | bytecode | `true` (sempre) |
| `canAttackBlock` / `getDestroySpeed` / `isCorrectToolForDrops` | bytecode | padrão de espada |

## 6. Produtores e Consumidores
### Produtores (esta ficha)
- `Flame_Strike_Entity` — 13 spawnados no release (5 interno + 8 externo).
- Cooldown de item (`ItemCooldowns`) — server-side.
- Screen shake + sons (FLAME_BURST durante carga, SWORD_STOMP no release) — server-side.

### Consumidores (outras fichas / sistemas)
- `Flame_Strike_Entity` consumida pelo motor de entidades/efeitos.
- Config `CMCommonConfig$Immolator` (cooldown) — definido em `CMCommonConfig`, consumido aqui.
- `ModSounds.FLAME_BURST`, `ModSounds.SWORD_STOMP` — registrados em `ModSounds`, consumidos aqui.
- `ScreenShake_Entity` — entidade de efeito visual, consumida aqui.
- `ItemCooldowns` — sistema vanilla/NeoForge.

## 7. Autoria e Cadeia de Custódia
- **Bytecode analisado**: `javap -c -p -s -cp scratch/cat-checkout/classes com.github.L_Ender.cataclysm.items.The_Immolator` (artefato exato SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`).
- **Arquivo de evidência**: `scratch/cat-analyses/the-immolator-full.txt` (saída completa do `javap -c`).
- **Classe-fonte original**: `The_Immolator.java` (compilado no JAR do provider).
- **Data da análise**: 2026-12-15.
- **Responsável**: Catalogador (Big Pickle Zen) — OpenCode.
- **Observação**: Não há mixins, hooks mutadores ou overrides de runtime nesta classe; contrato puramente estático nível 2.

## 8. Interoperabilidade Observável
- **Contrato mutador**: **NÃO** — esta ficha documenta apenas comportamento estático do item. Nenhum hook de API pública, capability, attachment ou evento exposto para terceiros.
- **Pontos de extensão passivos**:
  - `CMCommonConfig$Immolator` (config) — altera cooldown sem recompilar.
  - `ModSounds.FLAME_BURST`, `ModSounds.SWORD_STOMP` — resource pack pode substituir sons.
  - `Flame_Strike_Entity` — entidade registrada em `ModEntities`; comportamento definido na classe da entidade.
- **Integração futura (sem implementação)**: se Black Arcana / RPG Skill Tree adicionar perk de "Immolator Mastery", parâmetros alvo seriam `cooldown`, `innerRingCount`, `outerRingCount`, `innerRadiusMultiplier`, `outerRadiusMultiplier`, `flameStrikeDamage`, `minChargeTicks`.
- **Clean-room**: nenhuma implementação copiada; apenas descritores, bytecode e constantes extraídos do JAR original.