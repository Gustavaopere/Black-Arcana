# Aeromancy Additions 1.2.8 — Dossiê de Contratos Estáticos de Spells

Este dossiê consolida a investigação de nível 2 (contrato técnico estático) das dez magias ativas de **SnackPirate's Aeromancy Additions** (`aero_additions`) versão `1.2.8`, baseada no JAR oficial publisher (`aero_additions-1.2.8.jar`, 753,884 bytes; SHA-1 `dee32c9fa84a9b3796e39846608f8f77591ea56f`; SHA-256 `b2dad354467a2cf1a92519ba68c8e2c32807a976d7b235132d625b7f0f90eea8`).

## 1. Proveniência e Metodologia

- **Artefato inspecionado:** `aero_additions-1.2.8.jar` (CurseForge file `8251034`).
- **Ferramentas:** `javap -p -s -c`. O PR histórico #1319 declarou 102 checks PASS via `verify_spells.py`, mas o script/dumps não integram seu diff. A [auditoria focada #47710999763](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47710999763) verificou os hashes do publisher e imprimiu construtores/defaults e cast type das dez spells, além de janelas disputadas. Os resultados diretamente conferidos abaixo substituem as transcrições conflitantes.
- **Escopo:** Identidade, ativação, parâmetros/fórmulas, targeting, custos e integração estática para cada uma das 10 magias.
- **Limitações:** `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`. Clean-room e fail-closed preservados.

## 2. Inventário e Contratos Individuais das 10 Magias

### 1. Airblast (`aero_additions:airblast` / `AirblastSpell`)
- **Cast stats:** INSTANT, level 1–5, cooldown 0.75s, cast time 0, mana base/per-level 30/4, power base/per-level 5/1.
- **Geometria / Targeting:** Raio `2 + level` (3..7 blocos) via `AABB.inflate(radius)`, filtra `Projectile` com owner != caster e não `REFLECTION_IMMUNE`. Ângulo semi-circular com semi-ângulo `getArc(level) = 20 + 5 * level` (25°..45°) usando `Math.acos(dot) * 57.295776f`.
- **Efeito:** Para cada projétil elegível, `deflect` define owner=caster e `setDeltaMovement` com vetor normalizado do look do caster escalado por `0.15 * getSpellPower` (se Player) ou unit vector (se não Player), com `hasImpulse = true`. Partículas `ParticleTypes.GUST` a 3 blocos à frente.

### 2. Airstep (`aero_additions:airstep` / `AirstepSpell`)
- **Cast stats:** LONG, level 1–7, cooldown 90s, mana base/per-level 60/10, power base/per-level 30/10, cast time 30 ticks.
- **Comportamento:** Aplica efeito `AIRSTEPPING` por `getDuration(level) = spellPower * 30.0f` ticks, com amplificador `level - 1`. Inicializa `airStepHitsRemaining = 1 + level` (2..8).
- **Eventos (AirstepPacket / LivingFallEvent):** `airstepJump` calcula vetor horizontal rotacionado por `-atan2(look.z, look.x)`, escala `0.5`, adiciona `JUMP_STRENGTH` + `getJumpBoostPower()`, reseta fall distance, toca `BREEZE_JUMP`, partículas `SPIT`, decrementa saltos. `protectFall` zera o multiplicador de dano de queda se `distance >= SAFE_FALL_DISTANCE && hasJumps`; o contador é recarregado para `1 + level` no fim do handler com efeito ativo, independentemente desse gate.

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
- **Targeting / Área:** `preCastTargetHelper(32, 0.35f, false)` com fallback para self. Área de efeito com `inflate(3)` e filtro de distância `< 9` e `Utils.shouldHealEntity`, até `MAX_TARGETS = 5`.
- **Efeito:** Aplica efeito `FLIGHT` por `power * 20` ticks. `FlightEffect` ajusta atributos (`WATER_MOVEMENT_EFFICIENCY +1`, `MOVEMENT_SPEED +0.15`) e modula gravidade conforme o peso do equipamento (`weightScore`).

### 6. Flush (`aero_additions:flush` / `FlushSpell`)
- **Cast stats:** LONG, level 1–3, cooldown 15s, mana base/per-level 50/15, power base/per-level 30/5, cast time 40.
- **BFS Water Removal:** `removeWaterBreadthFirstSearch(world, pos, n)` com `n=2*spellLevel`. Chama `BlockPos.breadthFirstTraversal(pos, 6+n, 40+25*n, ...)`, profundidades 8/10/12 e caps de posições aceitas 90/140/190; não equivalem a blocos removidos. Remove liguidos, waterlogged blocks e coleta com bucket.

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
- **Projétil / Explosão:** Spawns `MagicWindCharge` (`speed = 1.5f`). `explode` usa `SimpleExplosionDamageCalculator(true, false, Optional.of(1.22 * D), tag)` com raio `1.5f` e interaction `TRIGGER`. O override local tenta dano direto `1.0F` e seta proteção de queda por impulso no owner se Player. O callback começa por `super.onHitEntity`; a cadeia herdada foi fechada no §5: duas tentativas diretas de 1.0 e duas chamadas de explosão do addon no impacto em entidade, sem inferir dano aceito. A explosão local não tenta dano de HP pelo calculator vanilla; D escala knockback.

### 10. Wind Shield (`aero_additions:wind_shield` / `WindShieldSpell`)
- **Cast stats:** LONG, level 1–5, cooldown 140s, mana base/per-level 130/30, power base/per-level 30/8, cast time 60.
- **Duração:** `durationSeconds = 10 + 5 * level + (int)Math.sqrt(10 * power)`.
- **Dodge e Deflexão:** Registra atributo `DODGE_CHANCE` com bônus `+0.03 * level`. `chanceToDeflect = 0.3 + amplifier / 10.0f`. `ProjectileImpactEvent` intercepta projéteis e executa `Projectile.deflect(REVERSE, ...)` com som `BREEZE_DEFLECT`.

## 3. Garantias de Integração e Validação

- Todos os 10 spells estão registrados no `AASpells` e integrados ao Iron's Spellbooks.
- O relato histórico de 102 asserts não é reatribuído ao presente lote. Evidência diretamente reaberta no run #47710999763: os 10 construtores/defaults/cast types e janelas dos métodos indicados abaixo. Demais contratos conservam as evidências fonte/artefato prévias.
- Estado de conformidade: `NO_MUTATION`, `STATIC_TECHNICAL_CATALOG_ONLY`, sem alteração de runtime ou lógica de gameplay.

## 4. Reconciliação SHA-exata das divergências — 06/12/2026

Prova: [run 47710999763 / job 146276384201](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47710999763/job/146276384201), HEAD `dd531a5384ad10906be86a09a283c75c0b687525`. O job baixou o publisher via CurseMaven e verificou tamanho 753884, SHA-1 e SHA-256 acima, além do client e mappings Mojang 1.21.1 fixados no workflow. A leitura das janelas confirma:

| Classe / SHA-256 | Método / offsets | Resultado |
|---|---|---|
| AirblastSpell / `eb22e70fa9141386db39c399b70a439faa9b7ea1fd0746b3a48d8c1fa57d88c0` | construtor 12–19, 41–63; getCastType 0 | 0.75s, max 5, mana 30/4, power 5/1, castTime 0, INSTANT; coincide com ficha. |
| AirstepSpell / `28995deea20d36ac4972e3646db743cdc0efcaa15c15078985dece86cdb77563` | construtor 24–68; getCastType 0; onCast 24–31; protectFall 130–137; getDuration 6 | LONG, max 7, cooldown 90s, mana 60/10, power 30/10, castTime 30, contador 1+L no cast e no final do handler de queda; duração truncada de 30×power. Corrige dossiê histórico, ficha já correta. |
| FeatherFallSpell / `bfc56d55c51c9e60f2943d3a3dc8b9363045ea67c934fb667b1f64ac08a06dc9` | checkPreCastConditions 5–10 | range 32, tolerância 0.35, boolean false (iconst_0). Corrige dossiê histórico, ficha já correta. |
| FlushSpell / `e94f5867fcee208487ff29a62969e4e1fc2b980305afae61be8dca83cc1dd28b` | onCast 46–49; helper 35–60 | n=2L; depth=6+n, cap=40+25n. Confirma ficha e valores numéricos; corrige nome ambíguo do argumento no dossiê. |
| MagicWindCharge / `5b4426d128d9881c44e3935e39fb31df867822b6bc7fea2fa9ceaf32de3c92ed` | onHitEntity 2, 76, 95–96, 128, 136; onHitBlock 2, 27–45, 53, 57; onHit 2, 16; explode 6–13, 28–43 | Super é chamado antes dos efeitos locais; dano local 1.0, explosão local 1.5 e K=1.22×D, descarte. Superclass não fechado pelo primeiro run; resolvido pelo §5. |

Os defaults/cast type lidos das dez classes coincidem com a fonte fixada, após as correções acima. Os hashes das dez fichas de spells, Magic Wind Charge e Wind Jewelry Material foram recalculados no HEAD e coincidem 12/12 com SOURCE-CATALOG-MANIFEST-1.2.8.json. Isso é integridade documental, não teste de gameplay nem prova de todos os corpos compilados. O primeiro job não imprimiu corpos do host (linhas HOST_MAPPING vazias); a captura foi corrigida para falhar quando faltar mapeamento/janela, e o segundo run forneceu a evidência efetiva do §5. `NO_MUTATION`, `fail-closed`, `physical_qa=NOT_TESTED`, `installed_artifact_identity=NOT_VERIFIED`.

## 5. Fechamento do consumidor herdado de Wind Charge — 06/12/2026

[Run 47713898319 / job 146285623045](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47713898319/job/146285623045) SUCCESS, HEAD `66077dd097aa826d2d34ed0639334efe0cc18916`, publisher e host SHA-exatos. Ao contrário do primeiro run, o log contém as linhas de mappings oficiais, os descritores, hashes de classes e corpos de AbstractWindCharge, WindCharge, Projectile e AbstractHurtingProjectile. [Ficha individual Magic Wind Charge](entities/magic-wind-charge.md#cadeia-herdada-verificada--minecraft-1211) preserva hashes, offsets e semântica. A chamada herdada de explode é virtual, logo também executa MagicWindCharge.explode com raio 1.5 e K=1.22×D. Em impacto de entidade server normal, a tentativa herdada de 1.0 e a tentativa local de 1.0 são separadas e cada pós-ataque depende de seu próprio retorno de hurt; são duas chamadas de explosão sem dano de HP pelo calculator vanilla. No bloco, a chamada herdada e a local usam o offset 0.25 e podem solicitar duas explosões apesar do primeiro discard. Não inferir duas aplicações físicas aceitas. O fechamento não altera ownership, denominador de dez magias, configuração, runtime ou hooks.
