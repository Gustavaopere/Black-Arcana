# Gaze Greater Sacred Corrupt Rite — gaze:corrupt_gaze_greater_sacred_rite

Spirit Rite do Malum (Greater, família Sacred, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:corrupt_gaze_greater_sacred_rite`
- Effect Type ID: `gaze:corrupt_gaze_greater_sacred_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterSacredCorruptedRiteEffect`
- Rite Tags: (nenhum — construtor vazio `super(new SpiritRiteEffectTag[0])`)
- Family: **Sacred**
- Tier: **Greater**
- Corrupt variant: **Yes**
- Spirit Cost: 2× Eldritch + 2× Sacred (JSON: `GazeRiteRegistry.GAZE_GREATER_CORRUPT_SACRED_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted, radial) | Malum framework + `SpiritRiteEntityEffect` |
| Target Type | `Player` (jogadores) | `getTargetClass() → Player.class` |
| Effect Range | `getEffectRange()` herdado (potency `v` do rite) | `SpiritRiteEntityEffect` base |
| Target Filter | Nenhum adicional (herda `canApplyEffect` padrão = true) | Não sobrescrito |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Greater, corrupt) com espíritos requeridos (2 Eldritch + 2 Sacred).
2. Malum resolve rite entity-targeted radial → `findNearbyTargets` padrão (players no raio).
3. Para cada `Player` no raio: `applyEffect` chamado.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
player.addEffect(new MobEffectInstance(GazeMod.JOYFUL, 100, 0, true, true, true));
BlockPos center = player.blockPosition();
int radius = this.getEffectRange();
BlockPos.betweenClosedStream(center.offset(-radius, -radius, -radius), center.offset(radius, radius, radius)).forEach(pos -> {
    BlockState state = level.getBlockState(pos);
    if (state.getBlock() instanceof CakeBlock cake && state.hasProperty(CakeBlock.BITES) && level.random.nextFloat() <= 0.2F) {
        int bites = (Integer)state.getValue(CakeBlock.BITES);
        int maxBites = CakeBlock.BITES.getPossibleValues().stream().max(Integer::compareTo).orElse(0);
        if (bites > 0 && bites <= maxBites) {
            level.setBlock(pos, (BlockState)state.setValue(CakeBlock.BITES, bites - 1), 3);
        }
    }
});
this.createEffect(
    level,
    player,
    new SpiritLike[]{MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.SACRED_SPIRIT, MalumSpiritTypes.SACRED_SPIRIT}
);
```

- **Efeito primário (Player):** Aplica **Joyful** (custom effect do Gaze) — `MobEffectInstance(GazeMod.JOYFUL, 100, 0, true, true, true)` = 100 ticks (5 segundos), amplifier 0, ambient=true, show_particles=true, show_icon=true.
- **Efeito secundário (Blocos):** Em cubo centrado no player raio `getEffectRange()` (potency `v`), para cada bloco `CakeBlock` com property `BITES`:
  - 20% chance (`random.nextFloat() <= 0.2F`) de **restaurar 1 bite** (decrementar `BITES` em 1).
  - Só afeta cakes com `bites > 0` (já comidos parcialmente).
  - `level.setBlock(pos, newState, 3)` — flag 3 = `Block.UPDATE_ALL` (notify neighbors + clients).
- **Partículas:** 2 Eldritch + 2 Sacred no **Player**.
- **Nenhum dano, cura de HP, outro status effect, modificação de bloco além de cake, spawn ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo (entidade) | `Player` no raio radial. |
| Raio/área (entidade) | Determinado pela potency `v` do rite (Malum padrão radial). |
| Raio/área (blocos) | Cubo `center ± radius` onde `radius = getEffectRange()` (herdado = potency `v`). |
| Status Effect (Player) | `GazeMod.JOYFUL` (custom), 100 ticks (5s), amp 0, ambient/particles/icon = true. |
| Bloco alvo | `CakeBlock` com property `BITES` (vanilla cake). |
| Restauração | 20% chance por cake na área: `BITES = BITES - 1` (mín 0). |
| Spirit Cost | 2 Eldritch + 2 Sacred (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% Joyful no player; 20% por cake bloco na área. |
| Fórmula numérica | Joyful: 100 ticks fixo; Cake: `radius = getEffectRange()`, 20% por bloco. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterSacredCorruptedRiteEffect` extends `SpiritRiteEntityEffect<Player>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base radial entity-targeted.
- `Player` — vanilla entity.
- `GazeMod.JOYFUL` — custom MobEffect do Gaze (registry em `GazeMod`).
- `MobEffectInstance` — vanilla effect container (100 ticks, amp 0, flags true).
- `CakeBlock`, `CakeBlock.BITES` — vanilla cake block + property (0–6 bites).
- `BlockState.hasProperty`, `getValue`, `setValue` — vanilla block state API.
- `BlockPos.betweenClosedStream` — vanilla iteration cúbica.
- `ServerLevel.setBlock(BlockPos, BlockState, int)` — flag 3 = UPDATE_ALL.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `SACRED_SPIRIT`.
- `createEffect(level, entity, SpiritLike[])` — partículas no player.

**Registro:** Código em `GazeRiteRegistry.GAZE_GREATER_CORRUPT_SACRED_RITE` (ID `corrupt_gaze_greater_sacred_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterSacredCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Joyful effect salvo no NBT do player (vanilla). Cake bites restaurados persistem no chunk (block state). Partículas client-side.
- **Validade pós-reload:** Players recarregam com Joyful restante. Cakes mantêm bites. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Greater corrupt radial (aplica Joyful 5s a players + 20% chance restaurar 1 bite de cakes em cubo ao redor). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (addEffect JOYFUL + iteração cúbica cakes 20% bite-- + partículas no player).
- **Não hooks mutadores homologados:** `addEffect` vanilla; `setBlock` vanilla com flag 3; Joyful effect custom do Gaze (handler em `JoyfulEffectHandler`). Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório) + Gaze (para `JOYFUL` effect).
- **NO_MUTATION / fail-closed:**
  - Não alterar duração Joyful (100 ticks) ou flags (ambient/particles/icon = true).
  - Não alterar chance 20% por cake (hardcoded `0.2F`).
  - Não afetar outros blocos comestíveis (apenas `CakeBlock` com property `BITES`).
  - Não restaurar além de 1 bite por ativação por cake.
  - Cubo centrado no player (não no ativador do rite — `player.blockPosition()`).
  - Partículas no player (não nos cakes).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterSacredCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterSacredCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com JOYFUL 100t + iteração cúbica cakes 20% + setBlock flag 3 + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, Joyful effect real, duração 5s, cake bite restore 20%, cubo vs esfera, partículas, interação com múltiplos players) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.