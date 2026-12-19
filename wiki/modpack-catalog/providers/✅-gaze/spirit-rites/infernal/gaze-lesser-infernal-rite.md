# Gaze Lesser Infernal Rite — gaze:gaze_lesser_infernal_rite

Spirit Rite do Malum (Lesser, família Infernal, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:gaze_lesser_infernal_rite`
- Effect Type ID: `gaze:gaze_lesser_infernal_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserInfernalRiteEffect`
- Rite Tags: `LESSER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.LESSER_RITE})`)
- Family: **Infernal**
- Tier: **Lesser**
- Corrupt variant: **No**
- Spirit Cost: 1× Eldritch + 2× Infernal (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Lesser) | Malum framework |
| Entry Point | `applyEffect(ServerLevel, BlockRiteEffectActivatorEntity, BlockState, BlockPos, float potency)` | Override em `SpiritRiteBlockEffect` |
| Effect Center | Posição do rite (`pos` parameter) | `pos.offset(dx, 0, dz)` |
| Effect Radius | `max(0, (int)potency - 1)` (grade 2D horizontal) | `radius = Math.max(0, (int)potency - 1)` |
| Block Target | `Blocks.STONE` (stone vanilla) | `targetState.is(Blocks.STONE)` |
| Transformation | Stone → Netherrack | `level.setBlockAndUpdate(targetPos, Blocks.NETHERRACK.defaultBlockState())` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser) com espíritos requeridos (1 Eldritch + 2 Infernal).
2. Malum chama `applyEffect(level, activator, state, pos, potency)`.
3. Calcula `radius = max(0, (int)potency - 1)`.
4. Itera grade 2D `dx, dz ∈ [-radius, +radius]` no Y do `pos` (Y do rite).
5. Para cada posição: se bloco é `STONE` → substitui por `NETHERRACK` + partículas.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
int radius = Math.max(0, (int)potency - 1);

for (dx = -radius..radius, dz = -radius..radius) {
    BlockPos targetPos = pos.offset(dx, 0, dz);
    BlockState targetState = level.getBlockState(targetPos);
    if (targetState.is(Blocks.STONE)) {
        level.setBlockAndUpdate(targetPos, Blocks.NETHERRACK.defaultBlockState());
        this.createEffect(level, targetPos,
            List.of(MalumSpiritTypes.ELDRITCH_SPIRIT,
                    MalumSpiritTypes.EARTHEN_SPIRIT,
                    MalumSpiritTypes.INFERNAL_SPIRIT));
    }
}
```

- **Efeito primário:** **Transmutação Stone → Netherrack** — todo bloco `STONE` (vanilla stone, não stone variants como andesite/diorite/granite) na grade 2D raio `radius` vira `NETHERRACK`.
- **Partículas:** 1 Eldritch + 1 Earthen + 1 Infernal em **cada bloco transformado**.
- **Apenas `Blocks.STONE` exato** — não afeta `COBBLESTONE`, `STONE_BRICKS`, `ANDESITE`, `DIORITE`, `GRANITE`, `DEEPSLATE`, etc. (check `targetState.is(Blocks.STONE)`).
- **Y fixo:** Opera apenas no Y do `pos` (não verifica Y+1 ou Y-1).
- **Nenhum dano a entidades, fogo, lava, status effect, spawn ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Blocos `Blocks.STONE` em grade 2D raio `radius` no Y do rite. |
| Raio/área | `radius = max(0, (int)potency - 1)`; grade `(2*radius+1)²` posições checadas. |
| Transformação | `STONE` → `NETHERRACK.defaultBlockState()` (estado padrão). |
| Spirit Cost | 1 Eldritch + 2 Infernal (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para stone blocks na área. |
| Fórmula numérica | `radius = max(0, (int)potency - 1)`. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserInfernalRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base block-based Lesser.
- `SpiritRiteEffectTag.LESSER_RITE` — tag.
- `BlockRiteEffectActivatorEntity` — ativador (não usado diretamente, `pos` vem do parâmetro).
- `Blocks.STONE`, `Blocks.NETHERRACK` — vanilla block constants.
- `ServerLevel.getBlockState`, `setBlockAndUpdate` — vanilla world ops.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `INFERNAL_SPIRIT`.
- `createEffect(level, BlockPos, List<SpiritLike>)` — partículas por bloco transformado.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_lesser_infernal_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserInfernalRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Netherrack colocado persiste no chunk (block state). Partículas client-side.
- **Validade pós-reload:** Netherrack permanece; rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser block-based (stone → netherrack em área 2D). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (itera grade 2D, check STONE exato, setBlockAndUpdate NETHERRACK + partículas).
- **Não hooks mutadores homologados:** `setBlockAndUpdate` vanilla; não há API para interceptar transmutação.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não estender para stone variants (apenas `Blocks.STONE` exato).
  - Não alterar Y fixo (apenas Y do `pos`).
  - Não adicionar fogo/lava/spread.
  - Partículas por bloco transformado (não apenas centro).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserInfernalRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserInfernalRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com grade 2D, STONE check, NETHERRACK transform + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, stone exato vs variants, Y fixo, netherrack result, partículas, potency scaling) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.