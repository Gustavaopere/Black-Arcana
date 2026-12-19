# Gaze Lesser Infernal Corrupt Rite — gaze:corrupt_gaze_lesser_infernal_rite

Spirit Rite do Malum (Lesser, família Infernal, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:corrupt_gaze_lesser_infernal_rite`
- Effect Type ID: `gaze:corrupt_gaze_lesser_infernal_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserInfernalCorruptedRiteEffect`
- Rite Tags: `LESSER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.LESSER_RITE})`)
- Family: **Infernal**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- Spirit Cost: 1× Eldritch + 1× Earthen + 1× Infernal (JSON: `GazeRiteRegistry.GAZE_LESSER_INFERNAL_CORRUPT_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Lesser) | Malum framework |
| Entry Point | `applyEffect(ServerLevel, BlockRiteEffectActivatorEntity, BlockState, BlockPos, float potency)` | Override em `SpiritRiteBlockEffect` |
| Effect Center | Posição do rite (`pos` parameter) | `pos.offset(dx, 0, dz)` |
| Effect Radius | `max(0, (int)potency - 1)` (grade 2D horizontal) | `radius = Math.max(0, (int)potency - 1)` |
| Block Target | `Blocks.NETHERRACK` (netherrack vanilla) | `targetState.is(Blocks.NETHERRACK)` |
| Transformation | Netherrack → Lava | `level.setBlockAndUpdate(targetPos, Blocks.LAVA.defaultBlockState())` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser, corrupt) com espíritos requeridos (1 Eldritch + 1 Earthen + 1 Infernal).
2. Malum chama `applyEffect(level, activator, state, pos, potency)`.
3. Calcula `radius = max(0, (int)potency - 1)`.
4. Itera grade 2D `dx, dz ∈ [-radius, +radius]` no Y do `pos` (Y do rite).
5. Para cada posição: se bloco é `NETHERRACK` → substitui por `LAVA` + partículas.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
int radius = Math.max(0, (int)potency - 1);

for (dx = -radius..radius, dz = -radius..radius) {
    BlockPos targetPos = pos.offset(dx, 0, dz);
    BlockState targetState = level.getBlockState(targetPos);
    if (targetState.is(Blocks.NETHERRACK)) {
        level.setBlockAndUpdate(targetPos, Blocks.LAVA.defaultBlockState());
        this.createEffect(level, targetPos,
            List.of(MalumSpiritTypes.ELDRITCH_SPIRIT,
                    MalumSpiritTypes.EARTHEN_SPIRIT,
                    MalumSpiritTypes.INFERNAL_SPIRIT));
    }
}
```

- **Efeito primário:** **Transmutação Netherrack → Lava** — todo bloco `NETHERRACK` (vanilla) na grade 2D raio `radius` vira `LAVA` (source block, `defaultBlockState()` = still lava).
- **Partículas:** 1 Eldritch + 1 Earthen + 1 Infernal em **cada bloco transformado**.
- **Apenas `Blocks.NETHERRACK` exato** — não afeta `CRACKED_NETHERRACK_BRICKS`, `NETHERRACK` variants, `MAGMA_BLOCK`, etc. (check `targetState.is(Blocks.NETHERRACK)`).
- **Y fixo:** Opera apenas no Y do `pos` (não verifica Y+1 ou Y-1).
- **Lava colocada:** `Blocks.LAVA.defaultBlockState()` = lava source (não flowing). Pode fluir normalmente após colocação.
- **Nenhum dano a entidades, fogo em entidades, status effect, spawn ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Blocos `Blocks.NETHERRACK` em grade 2D raio `radius` no Y do rite. |
| Raio/área | `radius = max(0, (int)potency - 1)`; grade `(2*radius+1)²` posições checadas. |
| Transformação | `NETHERRACK` → `LAVA.defaultBlockState()` (source lava). |
| Spirit Cost | 1 Eldritch + 1 Earthen + 1 Infernal (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para netherrack blocks na área. |
| Fórmula numérica | `radius = max(0, (int)potency - 1)`. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserInfernalCorruptedRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base block-based Lesser.
- `SpiritRiteEffectTag.LESSER_RITE` — tag.
- `BlockRiteEffectActivatorEntity` — ativador (não usado diretamente, `pos` vem do parâmetro).
- `Blocks.NETHERRACK`, `Blocks.LAVA` — vanilla block constants.
- `ServerLevel.getBlockState`, `setBlockAndUpdate` — vanilla world ops.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `INFERNAL_SPIRIT`.
- `createEffect(level, BlockPos, List<SpiritLike>)` — partículas por bloco transformado.

**Registro:** Código em `GazeRiteRegistry.GAZE_LESSER_INFERNAL_CORRUPT_RITE` (ID `corrupt_gaze_lesser_infernal_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserInfernalCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Lava colocada persiste no chunk (block state + fluid dynamics). Partículas client-side.
- **Validade pós-reload:** Lava permanece/flui; rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser corrupt block-based (netherrack → lava em área 2D). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (itera grade 2D, check NETHERRACK exato, setBlockAndUpdate LAVA + partículas).
- **Não hooks mutadores homologados:** `setBlockAndUpdate` vanilla; lava fluida segue física vanilla. Não há API para interceptar transmutação.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não estender para netherrack variants (apenas `Blocks.NETHERRACK` exato).
  - Não alterar Y fixo (apenas Y do `pos`).
  - Não assumir que lava não flui (source block → flowing vanilla).
  - Não adicionar dano de fogo a entidades na área.
  - Partículas por bloco transformado (não apenas centro).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserInfernalCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserInfernalCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com grade 2D, NETHERRACK check, LAVA transform + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, netherrack exato vs variants, Y fixo, lava source/flow, partículas, potency scaling) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.