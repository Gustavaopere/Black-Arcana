# Gaze Greater Wicked Corrupt Rite — gaze:corrupt_gaze_greater_wicked_rite

Spirit Rite do Malum (Greater, família Wicked, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:corrupt_gaze_greater_wicked_rite`
- Effect Type ID: `gaze:corrupt_gaze_greater_wicked_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterWickedCorruptedRiteEffect`
- Rite Tags: `GREATER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.GREATER_RITE})`)
- Family: **Wicked**
- Tier: **Greater**
- Corrupt variant: **Yes**
- Spirit Cost: 2× Eldritch + 1× Arcane + 1× Wicked (JSON: `GazeRiteRegistry.GAZE_GREATER_CORRUPT_WICKED_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Greater) | Malum framework |
| Entry Point | `applyEffect(ServerLevel, BlockRiteEffectActivatorEntity, BlockState, BlockPos, float v)` | Override em `SpiritRiteBlockEffect` |
| Effect Bounds | Cubo centrado no ativador: raio `v` (AABB `x±v, y±v, z±v`) | `new AABB(x-v, y-v, z-v, x+v, y+v, z+v)` |
| Block Target | `SpawnerBlockEntity` (spawner vanilla) na área | `level.getBlockEntity(blockPos) instanceof SpawnerBlockEntity` |
| Activation Chance | **50%** por ativação (`!random.nextBoolean()`) | `if (!random.nextBoolean()) return;` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Greater, corrupt) com espíritos requeridos (2 Eldritch + 1 Arcane + 1 Wicked).
2. Malum chama `applyEffect(level, activator, state, pos, v)`.
3. **50% chance** de abortar silenciosamente (`random.nextBoolean()` → true = não executa).
4. Se prossegue: calcula bounds cúbicos raio `v` no ativador.
5. Itera todos blocos no cubo (`BlockPos.betweenClosedStream`).
6. Para cada `SpawnerBlockEntity` encontrado:
   - Obtém `BaseSpawner` do block entity.
   - Obtém entidade de display via `spawner.getOrCreateDisplayEntity(level, blockPos)`.
   - Se display entity não nulo: spawna `v` cópias dessa entidade ao redor do spawner.
   - Posição aleatória: raio horizontal 4.0, Y offset `random.nextInt(3) - 1` (-1 a +1).
   - Se spawna `Mob`: chama `mob.spawnAnim()`.
7. Emite partículas **BLOCK_RITE_EFFECT** no bloco do ativador (centro do rite).

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
RandomSource random = level.random;
if (!random.nextBoolean()) {
    return; // 50% chance de não fazer nada
}

double x = activator.getX();
double y = activator.getY();
double z = activator.getZ();
AABB area = new AABB(x - v, y - v, z - v, x + v, y + v, z + v);
BlockPos.betweenClosedStream(area).forEach(blockPos -> {
    if (level.getBlockEntity(blockPos) instanceof SpawnerBlockEntity spawnerEntity) {
        BaseSpawner spawner = spawnerEntity.getSpawner();
        Entity toSpawn = spawner.getOrCreateDisplayEntity(level, blockPos);
        if (toSpawn == null) {
            return;
        }

        for (int i = 0; i < v; i++) {
            EntityType<?> type = toSpawn.getType();
            toSpawn = type.create(level);
            if (toSpawn != null) {
                double range = 4.0;
                double sx = blockPos.getX() + (random.nextDouble() - random.nextDouble()) * range + 0.5;
                double sy = blockPos.getY() + random.nextInt(3) - 1;
                double sz = blockPos.getZ() + (random.nextDouble() - random.nextDouble()) * range + 0.5;
                toSpawn.moveTo(sx, sy, sz, random.nextFloat() * 360.0F, 0.0F);
                level.addFreshEntity(toSpawn);
                if (toSpawn instanceof Mob mob) {
                    mob.spawnAnim();
                }
            }
        }
    }
});

this.createEffect(
    level,
    MalumParticleEffectTypes.BLOCK_RITE_EFFECT,
    activator.blockPosition(),
    List.of(MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.ARCANE_SPIRIT, MalumSpiritTypes.WICKED_SPIRIT)
);
```

- **Efeito primário:** **Spawn de entidades de spawners** na área cúbica raio `v` do ativador.
- **Chance global:** 50% por ativação do rite (não por spawner).
- **Por spawner encontrado:** Spawna `v` entidades (potency = quantidade).
- **Entidade spawnada:** A mesma que o spawner está configurado para spawnar (`getOrCreateDisplayEntity` → `type.create(level)`).
- **Posição de spawn:** Ao redor do spawner (não do ativador):
  - X/Z: raio 4.0 blocos do centro do spawner (`blockPos.getX() + 0.5 ± 4.0`).
  - Y: `blockPos.getY() + [-1, 0, +1]` (3 posições possíveis).
  - Rotação: yaw aleatório 0–360°, pitch 0.
- **Spawn animation:** Se for `Mob`, chama `spawnAnim()` (partículas de spawn vanilla).
- **Partículas do rite:** `BLOCK_RITE_EFFECT` no **bloco do ativador** (centro do rite), 2 Eldritch + 1 Arcane + 1 Wicked.
- **Nenhum dano, cura, status effect, modificação de bloco, projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo (blocos) | `SpawnerBlockEntity` em cubo raio `v` do ativador. |
| Raio/área (busca) | Cubo `AABB(x±v, y±v, z±v)` centrado no ativador. |
| Raio/área (spawn) | Raio 4.0 horizontal ao redor de **cada spawner** encontrado. |
| Quantidade por spawner | `v` entidades (potency = float `v`, cast para int no loop `i < v`). |
| Chance ativação | 50% global (`!random.nextBoolean()`). |
| Entidade spawnada | A configurada no spawner (`getOrCreateDisplayEntity` → `type.create`). |
| Spirit Cost | 2 Eldritch + 1 Arcane + 1 Wicked (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 50% rite ativa; se ativa, 100% por spawner na área. |
| Fórmula numérica | `v` cópias por spawner; spawn offset ±4.0 X/Z, Y ±1; 50% chance. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterWickedCorruptedRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base block-based Greater.
- `SpiritRiteEffectTag.GREATER_RITE` — tag.
- `BlockRiteEffectActivatorEntity` — ativador (posição X,Y,Z para bounds).
- `SpawnerBlockEntity`, `BaseSpawner` — vanilla spawner tile entity + logic.
- `BaseSpawner.getOrCreateDisplayEntity(Level, BlockPos)` — vanilla: obtém entity de display do spawner.
- `EntityType.create(Level)` — vanilla entity factory.
- `ServerLevel.addFreshEntity(Entity)` — vanilla spawn.
- `Mob.spawnAnim()` — vanilla spawn animation (partículas).
- `BlockPos.betweenClosedStream(AABB)` — vanilla iteração cúbica.
- `MalumParticleEffectTypes.BLOCK_RITE_EFFECT` — Malum particle type para block rites.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `ARCANE_SPIRIT`, `WICKED_SPIRIT`.
- `createEffect(level, ParticleType, BlockPos, List<SpiritLike>)` — partículas no ativador.

**Registro:** Código em `GazeRiteRegistry.GAZE_GREATER_CORRUPT_WICKED_RITE` (ID `corrupt_gaze_greater_wicked_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterWickedCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Entidades spawnadas persistem no chunk (entidades normais). Partículas client-side.
- **Validade pós-reload:** Entidades spawnadas permanecem. Spawners inalterados. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Greater corrupt block-based (50% chance: para cada spawner em cubo raio `v`, spawna `v` cópias da entidade do spawner em raio 4 ao redor do spawner). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (50% gate → iteração cúbica → por spawner: `v` spawns em raio 4 + spawnAnim + partículas no ativador).
- **Não hooks mutadores homologados:** `addFreshEntity`, `spawnAnim` vanilla; spawner não modificado. Não há API para interceptar spawn de rite.
- **Dependências:** Requer Malum (obrigatório — `SpiritRiteBlockEffect`, `MalumParticleEffectTypes`, `MalumSpiritTypes`).
- **NO_MUTATION / fail-closed:**
  - Não alterar chance 50% (hardcoded `!random.nextBoolean()`).
  - Não alterar quantidade `v` por spawner (loop `i < v`).
  - Não alterar raio spawn 4.0 (hardcoded `double range = 4.0`).
  - Não alterar Y offset ±1 (hardcoded `random.nextInt(3) - 1`).
  - Não assumir que spawna apenas mobs hostis (spawna o que o spawner tiver configurado).
  - Partículas no **ativador** (não nos spawners, não nas entidades spawnadas).
  - Não verificar se spawner está ativo/desativado (vanilla `getOrCreateDisplayEntity` retorna null se vazio).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterWickedCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterWickedCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect completo com 50% gate, iteração cúbica, spawner detection, v spawns por spawner, offset ±4/±1, spawnAnim, partículas BLOCK_RITE_EFFECT no ativador confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de chance 50%, cubo raio v, spawners múltiplos, v cópias cada, offset spawn, spawnAnim, partículas ativador) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.