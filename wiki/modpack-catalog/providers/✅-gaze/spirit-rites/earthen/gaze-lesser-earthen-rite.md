# Gaze Lesser Earthen Rite — gaze:gaze_lesser_earthen_rite

Spirit Rite do Malum (Lesser, família Earthen, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:gaze_lesser_earthen_rite`
- Effect Type ID: `gaze:gaze_lesser_earthen_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserEarthenRiteEffect`
- Rite Tags: `LESSER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.LESSER_RITE})`)
- Family: **Earthen**
- Tier: **Lesser**
- Corrupt variant: **No**
- Spirit Cost: 1× Eldritch + 2× Earthen (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Lesser) | Malum framework |
| Entry Point | `applyEffect(ServerLevel, BlockRiteEffectActivatorEntity, BlockState, BlockPos, float v)` | Override em `SpiritRiteBlockEffect` |
| Effect Center | Acima do ativador (`activator.blockPosition().above()`) | `aboveCenter = center.above()` |
| Effect Radius | `(int)v - 1` (grade 2D horizontal) | `radius = (int)v - 1` |
| Precondition | Bloco acima do centro deve ser `CropBlock` **E** estar em `maxAge` | `aboveState.getBlock() instanceof CropBlock && crop.isMaxAge(aboveState)` |
| Target Blocks | `CropBlock` em `maxAge` no raio 2D | `targetCrop.isMaxAge(targetState)` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser) com espíritos requeridos (1 Eldritch + 2 Earthen).
2. Malum chama `applyEffect(level, activator, state, pos, v)`.
3. Verifica bloco **acima do centro** (`center.above()`): deve ser `CropBlock` em `maxAge` (pronto para colheita).
4. Se **não** for crop max age → **nada acontece** (sem partículas, sem efeito).
5. Se **for** crop max age → itera grade 2D `dx, dz ∈ [-radius, +radius]` no Y do `aboveCenter`.
6. Para cada posição: se bloco é `CropBlock` E `isMaxAge` → `level.destroyBlock(targetPos, true)` (colhe com drop) + partículas.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
int radius = (int)v - 1;
BlockPos center = activator.blockPosition();
BlockPos aboveCenter = center.above();
BlockState aboveState = level.getBlockState(aboveCenter);

if (aboveState.getBlock() instanceof CropBlock crop) {
    if (crop.isMaxAge(aboveState)) {
        for (dx = -radius..radius, dz = -radius..radius) {
            BlockPos targetPos = aboveCenter.offset(dx, 0, dz);
            BlockState targetState = level.getBlockState(targetPos);
            if (targetState.getBlock() instanceof CropBlock targetCrop
                && targetCrop.isMaxAge(targetState)) {
                level.destroyBlock(targetPos, true);  // Colhe com drop (true = drop items)
                this.createEffect(level, targetPos,
                    new SpiritLike[]{
                        MalumSpiritTypes.ELDRITCH_SPIRIT,
                        MalumSpiritTypes.AERIAL_SPIRIT,
                        MalumSpiritTypes.EARTHEN_SPIRIT
                    });
            }
        }
    }
}
```

- **Efeito primário:** **Auto-colheita em área** — se o bloco acima do centro for crop maduro (`maxAge`), colhe **todos** crops maduros (`maxAge`) em grade 2D raio `radius = (int)v - 1` ao redor.
- **Colheita:** `destroyBlock(pos, true)` → drop normal do crop (seeds + produce), particula de quebra vanilla.
- **Partículas do rite:** 1 Eldritch + 1 Aerial + 1 Earthen em **cada bloco colhido**.
- **Condição estrita:** Se bloco acima do centro **não** for crop max age → rite **não faz nada** (fail silencioso).
- **Nenhum plantio, bone meal, till soil, dano a entidades, status effect, spawn ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | `CropBlock` em `maxAge` em grade 2D raio `radius` no Y acima do centro. |
| Precondição | Bloco `aboveCenter` (acima do ativador) deve ser `CropBlock` E `isMaxAge()`. |
| Raio/área | `radius = (int)v - 1`; grade `(2*radius+1)²` posições checadas. |
| Colheita | `destroyBlock(pos, true)` → drop vanilla (items + xp se player). |
| Spirit Cost | 1 Eldritch + 2 Earthen (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para crops max age na área SE precondição atendida; 0% caso contrário. |
| Fórmula numérica | `radius = (int)potency - 1`; checa `(2*radius+1)²` posições. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserEarthenRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base block-based Lesser.
- `SpiritRiteEffectTag.LESSER_RITE` — tag.
- `BlockRiteEffectActivatorEntity` — ativador (posição).
- `CropBlock`, `CropBlock.isMaxAge(BlockState)` — vanilla crop logic.
- `ServerLevel.destroyBlock(BlockPos, boolean)` — vanilla block break com drop.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT`, `EARTHEN_SPIRIT`.
- `createEffect(level, BlockPos, SpiritLike[])` — partículas por bloco colhido.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_lesser_earthen_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserEarthenRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Blocos destruídos (crops colhidos) persistem no chunk (ar + drops no chão). Drops são `ItemEntity` vanilla. Partículas client-side.
- **Validade pós-reload:** Farmland permanece; crops replantados se player quiser. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser block-based (colheita em área condicionada a crop central maduro). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (check central crop maxAge → itera área → destroyBlock maxAge crops + partículas).
- **Não hooks mutadores homologados:** `destroyBlock(pos, true)` é vanilla block break; drops e xp seguem regras vanilla. Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não remover precondição (central crop maxAge obrigatório).
  - Não alterar `destroyBlock(pos, true)` (drop=true é intencional).
  - Não assumir que apenas crops vanilla são afetados (`CropBlock` inclui modded).
  - Não injetar bone meal, replantio, silk touch, fortune.
  - Partículas por bloco colhido (não apenas centro).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserEarthenRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserEarthenRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com precondição + iteração + destroyBlock confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de precondição central, raio, colheita crops modded, drops, partículas, falha silenciosa se central não maxAge) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.