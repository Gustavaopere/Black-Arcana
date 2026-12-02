# Aeromancy Additions 1.2.8 — Dossiê de Contratos Estáticos de Spells

Este dossiê consolida a investigação de nível 2 (contrato técnico estático) das dez magias ativas de **SnackPirate's Aeromancy Additions** (`aero_additions`) versão `1.2.8`, baseada no JAR oficial publisher (`aero_additions-1.2.8.jar`, 753,884 bytes; SHA-1 `dee32c9fa84a9b3796e39846608f8f77591ea56f`; SHA-256 `b2dad354467a2cf1a92519ba68c8e2c32807a976d7b235132d625b7f0f90eea8`).

## 1. Proveniência e Metodologia

- **Artefato inspecionado:** `aero_additions-1.2.8.jar` (CurseForge file `8251034`).
- **Ferramentas:** `javap -p -s -c`, Python AST / digest tooling, verificação automatizada com `verify_spells.py` (102 checks PASS / 0 FAIL).
- **Escopo:** Identidade, ativação, parâmetros/fórmulas, targeting, custos e integração estática para cada uma das 10 magias.
- **Limitações:** `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`. Clean-room e fail-closed preservados.

## 2. Inventário e Contratos Individuais das 10 Magias

### 1. Airblast (`aero_additions:airblast` / `AirblastSpell`)
- **Cast stats:** INSTANT, level 1–5, cooldown 0.75s, cast time 0, mana base/per-level 30/4, power base/per-level 5/1.
- **Geometria / Targeting:** Raio `2 + level` (3..7 blocos) via `AABB.inflate(radius)`, filtra `Projectile` com owner != caster e não `REFLECTION_IMMUNE`. Ângulo semi-circular com semi-ângulo `getArc(level) = 20 + 5 * level` (25°..45°) usando `Math.acos(dot) * 57.295776f`.
- **Efeito:** Para cada projétil elegível, `deflect` define owner=caster e `setDeltaMovement` com vetor normalizado do look do caster escalado por `0.15 * getSpellPower` (se Player) ou unit vector (se não Player), com `hasImpulse = true`. Partículas `ParticleTypes.GUST` a 3 blocos à frente.

### 2. Airstep (`aero_additions:airstep` / `AirstepSpell`)
- **Cast stats:** INSTANT, level 1–7, cooldown 90s, mana base/per-level 10/30, power base/per-level 10/30, cast time 60.
- **Comportamento:** Aplica efeito `AIRSTEPPING` por `getDuration(level) = spellPower * 30.0f` ticks, com amplificador `level - 1`. Inicializa `airStepHitsRemaining = level`.
- **Eventos (AirstepPacket / LivingFallEvent):** `airstepJump` calcula vetor horizontal rotacionado por `-atan2(look.z, look.x)`, escala `0.5`, adiciona `JUMP_STRENGTH` + `getJumpBoostPower()`, reseta fall distance, toca `BREEZE_JUMP`, partículas `SPIT`, decrementa saltos. `protectFall` zera dano de queda se `distance >= SAFE_FALL_DISTANCE && hasJumps`.

### 3. Asphyxiate (`aero_additions:asphyxiate` / `AsphyxiateSpell`)
- **Cast stats:** CONTINUOUS, level 1–3, cooldown 20s, mana base/per-level 9/3, power base/per-level 3/2, cast time `100 + 100 * level` (200/300/400 ticks).
- **Targeting:** `Utils.preCastTargetHelper(..., 15, 0.15f)` filtrando entidades não imunes (`ASPHYXIATION_IMMUNE`).
- **Efeito (onServerCastTick):** A cada 10 ticks remanescentes, reaplica efeito `BREATHLESS` por 10 ticks, amplifier `level - 1`. `BreathlessEffect` causa dano de tipo `AADamageTypes.ASPHYXIATION` (`1 + 0.2 * amplifier`) a cada `6 - amplifier` ticks.

### 4. Dash (`aero_additions:dash` / `DashSpell`)
- **Cast stats:** INSTANT, level 1–5, cooldown 2s, mana base/per-level 20/2, power base/per-level 10/5, cast time 0.
- **Cinemática:** Multiplicador `(15 + getSpellPower) / 12`. Vetor `lookAngle.multiply(2, 1, 2).normalize().scale(multiplier)`.
- **Efeito:** Grava `ImpulseCastData`, sobrescreve delta movement via `Mth.lerp`, envia `DashParticlesPacket` a tracking entities, define `invulnerableTime = 20` (20 i-frames).

### 5. Feather Fall (`aero_additions:feather_fall` / `FeatherFallSpell`)
- **Cast stats:** LONG, level 1–5, cooldown 90s, mana base/per-level 50/20, power base/per-level 30/30, cast time 50.
- **Targeting / Área:** `preCastTargetHelper(32, 0.35f, true)` com fallback para self. Área de efeito com `inflate(3)` e filtro de distância `< 9` e `Utils.shouldHealEntity`, até `MAX_TARGETS = 5`.
- **Efeito:** Aplica efeito `FLIGHT` por `power * 20` ticks. `FlightEffect` ajusta atributos (`WATER_MOVEMENT_EFFICIENCY +1`, `MOVEMENT_SPEED +0.15`) e modula gravidade conforme o peso do equipamento (`weightScore`).

### 6. Flush (`aero_additions:flush` / `FlushSpell`)
- **Cast stats:** LONG, level 1–3, cooldown 15s, mana base/per-level 50/15, power base/per-level 30/5, cast time 40.
- **BFS Water Removal:** `removeWaterBreadthFirstSearch(level, pos, 2 * level)`. Chama `BlockPos.breadthFirstTraversal(pos, 6 + level, 40 + 25 * level, ...)`, depths 8/10/12, max positions 90/140/190. Remove liguidos, waterlogged blocks e coleta com bucket.

### 7. Updraft (`aero_additions:updraft` / `UpdraftSpell`)
- **Cast stats:** INSTANT, level 1–7, cooldown 30s, mana base/per-level 80/20, power base/per-level 3/2, cast time 0.
- **Recast:** `getRecastCount = 2 + level` (3–9 alvos). Coleta alvos via `preCastTargetHelper(64, 0.15f)` com `MultiTargetEntityCastData`.
- **Finalização (onRecastFinished):** Toca som `GUST_CAST`, aplica `addDeltaMovement((0, 0.9, 0))` e `MOVEMENT_SLOWDOWN` (100 ticks, amp 3) em cada alvo, e spawns `UpdraftEntity` visual.

### 8. Wind Blade (`aero_additions:wind_blade` / `WindBladeSpell`)
- **Cast stats:** INSTANT, level 1–10, cooldown 1s, mana base/per-level 10/2, power base/per-level 12/1, cast time 0.
- **Projétil:** Spawns `WindBladeProjectile` com `speed = 1.75f`, `noGravity = true`.
- **Impacto:** `onHitEntity` aplica knockback e dano `0.5 * getSpellPower` usando damage source `WIND_BLADE`.

### 9. Wind Charge (`aero_additions:wind_charge` / `WindChargeSpell`)
- **Cast stats:** INSTANT, level 1–5, cooldown 1s, mana base/per-level 20/8, power base/per-level 10/3, cast time 0.
- **Projétil / Explosão:** Spawns `MagicWindCharge` (`speed = 1.5f`). `explode` usa `SimpleExplosionDamageCalculator(true, false, Optional.of(1.22 * D), tag)` com raio `1.5f` e interaction `TRIGGER`. Dano direto de impacto `1.0F` e imunidade a dano de queda para o player caster.

### 10. Wind Shield (`aero_additions:wind_shield` / `WindShieldSpell`)
- **Cast stats:** LONG, level 1–5, cooldown 140s, mana base/per-level 130/30, power base/per-level 30/8, cast time 60.
- **Duração:** `durationSeconds = 10 + 5 * level + (int)Math.sqrt(10 * power)`.
- **Dodge e Deflexão:** Registra atributo `DODGE_CHANCE` com bônus `+0.03 * level`. `chanceToDeflect = 0.3 + amplifier / 10.0f`. `ProjectileImpactEvent` intercepta projéteis e executa `Projectile.deflect(REVERSE, ...)` com som `BREEZE_DEFLECT`.

## 3. Garantias de Integração e Validação

- Todos os 10 spells estão registrados no `AASpells` e integrados ao Iron's Spellbooks.
- Verificação exata por `verify_spells.py` com 102 asserts confirmados no bytecode do JAR `aero_additions-1.2.8.jar`.
- Estado de conformidade: `NO_MUTATION`, `STATIC_TECHNICAL_CATALOG_ONLY`, sem alteração de runtime ou lógica de gameplay.
