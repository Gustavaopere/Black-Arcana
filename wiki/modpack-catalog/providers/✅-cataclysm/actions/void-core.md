# Void Core — Right-Click Instant Void Rune Spiral (Conditional on Pitch)

## 1. Identidade
- **Provider**: Cataclysm (`cataclysm`)
- **Versão do provider**: 3.33 (MC 1.21.1, NeoForge)
- **Artefato exato**: `L_Ender's Cataclysm 1.21.1-3.33.jar` — SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`
- **Classe principal**: `com.github.L_Ender.cataclysm.items.Void_core`
- **Registro**: `ModItems.VOID_CORE` (DeferredItem)
- **Tipo**: Item base estendendo `net.minecraft.world.item.Item` (não arma, não ferramenta)
- **Estado no catálogo**: ✅ catalogado (contrato técnico estático nível 2)
- **Raiz semântica**: `void-core` — identidade única com ativação por uso direito instantâneo (sem carga, condicional ao pitch do jogador)

## 2. Ativação
- **Gatilho**: `use(Level, Player, InteractionHand)` — chamado ao clicar direito com o item.
- **Condição de disparo**: `player.getXRot() > 70.0f` (olhando para cima, pitch > 70°).
  - Se pitch ≤ 70° → retorna `InteractionResultHolder.pass(stack)` (sem efeito, sem cooldown).
- **Execução**: imediata (não usa `startUsingItem`, não há animação de carga, não há `releaseUsing`).
- **Efeito**: se pitch > 70°, executa **três** sequências de spawn de `Void_Rune_Entity`:
  1. **Espiral superior (5 runas)**: `i=0..4`, raio `1.5`, ângulo `baseAngle + i * (π * 0.4)` onde `baseAngle = yRot + 90°` (em radianos).
  2. **Espiral média (8 runas)**: `i=0..7`, raio `2.5`, ângulo `baseAngle + i * (2π/8) + 1.2566371f` (45° step + 72° offset).
  3. **Espiral inferior (10 runas)**: `i=0..9`, raio `1.25 * (i+1)`, ângulo `baseAngle` (yRot + 90°), todas no mesmo ângulo (linha reta?).
- **Cooldown**: `CMCommonConfig$VoidCore.cooldown` (config) aplicado via `ItemCooldowns.addCooldown` apenas server-side se **pelo menos uma** runa spawnou (`spawnFangs` retornou true em qualquer iteração).
- **Retorno**: `success(stack)` se pelo menos 1 spawnou; `pass(stack)` se pitch ≤ 70° ou nenhum spawnou.

## 3. Condições
- Requer `player.getXRot() > 70.0f` (olhando suficientemente para cima).
- Server-side para cooldown (`!level.isClientSide` implícito no bloco de cooldown).
- Validação de posição para cada runa (método privado `spawnFangs`): checa bloco sólido abaixo (`isFaceSturdy UP`) e espaço vazio no bloco alvo (`isEmptyBlock` ou `collisionShape` vazio no eixo Y); faz raycast para baixo até Y alvo ≥ Y jogador (floor(player.getY()) - 1).

## 4. Efeitos
### 4.1 Three spiral sequences (total 23 runas máximo)
**Sequência 1 — Espiral superior (5 runas, raio fixo 1.5)**:
- `baseAngle = toRadians(yRot + 90.0f)`
- Para `i = 0..4`:
  - `angle = baseAngle + i * (π * 0.4)` ≈ `i * 72°`
  - `radius = 1.5`
  - `x = player.getX() + cos(angle) * radius`
  - `z = player.getZ() + sin(angle) * radius`
  - `y = floor(player.getY()) + 1` (base elevada)
  - Spawna via `spawnFangs(x, y, z, floorY, angle, 0, level, player)` → `unk1=0`

**Sequência 2 — Espiral média (8 runas, raio fixo 2.5)**:
- `baseAngle` igual acima
- Para `i = 0..7`:
  - `angle = baseAngle + i * (2π/8) + 1.2566371f` (45° step + 72° offset)
  - `radius = 2.5`
  - `x, z` calculados igual
  - `y = floor(player.getY()) + 1`
  - Spawna via `spawnFangs(x, y, z, floorY, angle, 3, level, player)` → `unk1=3`

**Sequência 3 — Espiral inferior / linha (10 runas, raio crescente 1.25*(i+1))**:
- `baseAngle` igual acima
- Para `i = 0..9`:
  - `radius = 1.25 * (i+1)`
  - `angle = baseAngle` (todas no mesmo ângulo — linha radial)
  - `x, z` calculados igual
  - `y = floor(player.getY()) + 1`
  - Spawna via `spawnFangs(x, y, z, floorY, angle, i, level, player)` → `unk1=i` (índice)

### 4.2 `spawnFangs` → `Void_Rune_Entity`
- Método privado: `spawnFangs(double x, double y, double z, int floorY, float angle, int unk1, Level level, Player player)`
- Validação de chão: `BlockPos.containing(x, y, z)` → `below()` → checa `isFaceSturdy(UP)` + `isEmptyBlock` ou `collisionShape.max(Y)`.
- Se válido: spawna `Void_Rune_Entity(level, x, y+heightOffset, z, angle, unk1, damage, player)`:
  - `damage = CMCommonConfig$VoidCore.runeDamage` (double → float, config)
  - `unk1` = parâmetro variável por sequência (0, 3, ou i)
- Retorna `true` se spawnou, `false` caso contrário.

### 4.3 `Void_Rune_Entity` (entidade projetil)
- Classe: `com.github.L_Ender.cataclysm.entity.projectile.Void_Rune_Entity`
- Construtor: `(Level, double x, double y, double z, float angle, int unk1, float damage, LivingEntity owner)`
- Comportamento: projétil de vazio que causa dano; definido na classe da entidade.

## 5. Parâmetros e Fórmulas
| Parâmetro | Fonte | Valor/Expressão |
|-----------|-------|-----------------|
| Condição de pitch | bytecode `use` | `player.getXRot() > 70.0f` |
| Ângulo base (yRot + 90°) | bytecode | `toRadians(yRot + 90.0f)` |
| Seq 1: contagem | bytecode | `5` (i=0..4) |
| Seq 1: raio | bytecode | `1.5` (fixo) |
| Seq 1: step angular | bytecode | `π * 0.4` ≈ 72° |
| Seq 1: unk1 | bytecode | `0` |
| Seq 2: contagem | bytecode | `8` (i=0..7) |
| Seq 2: raio | bytecode | `2.5` (fixo) |
| Seq 2: step angular | bytecode | `2π/8` (45°) + offset `1.2566371f` (72°) |
| Seq 2: unk1 | bytecode | `3` |
| Seq 3: contagem | bytecode | `10` (i=0..9) |
| Seq 3: raio | bytecode | `1.25 * (i+1)` (crescente) |
| Seq 3: ângulo | bytecode | `baseAngle` (fixo, todas alinhadas) |
| Seq 3: unk1 | bytecode | `i` (índice) |
| Y base spawn | bytecode | `floor(player.getY()) + 1` |
| Dano runa | `CMCommonConfig$VoidCore.runeDamage` | config (double → float) |
| Cooldown item | `CMCommonConfig$VoidCore.cooldown` | config |
| Encantabilidade | `getEnchantmentValue` | `16` |
| `isEnchantable` | bytecode | `true` |

## 6. Produtores e Consumidores
### Produtores (esta ficha)
- `Void_Rune_Entity` — até 23 spawnadas (5 + 8 + 10) se pitch > 70° e chão válido.
- Cooldown de item (`ItemCooldowns`) — server-side se ≥1 spawnou.

### Consumidores (outras fichas / sistemas)
- `Void_Rune_Entity` consumida pelo motor de entidades/projéteis.
- Config `CMCommonConfig$VoidCore` (cooldown, runeDamage) — definido em `CMCommonConfig`, consumido aqui.
- `ModEntities.VOID_RUNE` — tipo de entidade registrado, consumido aqui.
- `ItemCooldowns` — sistema vanilla/NeoForge.

## 7. Autoria e Cadeia de Custódia
- **Bytecode analisado**: `javap -c -p -s -cp scratch/cat-checkout/classes com.github.L_Ender.cataclysm.items.Void_core` (artefato exato SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`).
- **Arquivo de evidência**: `scratch/cat-analyses/void-core-full.txt` (saída completa do `javap -c`).
- **Classe-fonte original**: `Void_core.java` (compilado no JAR do provider).
- **Data da análise**: 2026-12-15.
- **Responsável**: Catalogador (Big Pickle Zen) — OpenCode.
- **Observação**: Não há mixins, hooks mutadores ou overrides de runtime nesta classe; contrato puramente estático nível 2. Item simples (não arma/ferramenta).

## 8. Interoperabilidade Observável
- **Contrato mutador**: **NÃO** — esta ficha documenta apenas comportamento estático do item. Nenhum hook de API pública, capability, attachment ou evento exposto para terceiros.
- **Pontos de extensão passivos**:
  - `CMCommonConfig$VoidCore` (config) — altera cooldown e dano sem recompilar.
  - `Void_Rune_Entity` — entidade registrada em `ModEntities`; comportamento definido na classe da entidade.
- **Integração futura (sem implementação)**: se Black Arcana / RPG Skill Tree adicionar perk de "Void Core Mastery", parâmetros alvo seriam `cooldown`, `runeDamage`, `pitchThreshold`, `spiral1Count`, `spiral2Count`, `spiral3Count`, `spiralRadii`, `spiralAngleSteps`.
- **Clean-room**: nenhuma implementação copiada; apenas descritores, bytecode e constantes extraídos do JAR original.