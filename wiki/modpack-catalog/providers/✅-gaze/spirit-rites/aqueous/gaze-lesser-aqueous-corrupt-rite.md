# Gaze Lesser Aqueous Corrupt Rite — gaze:gaze_lesser_aqueous_corrupt_rite

Spirit Rite do Malum (Lesser, família Aqueous, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:gaze_lesser_aqueous_corrupt_rite`
- Effect Type ID: `gaze:gaze_lesser_aqueous_corrupt_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAqueousCorruptedRiteEffect`
- Rite Tags: `LESSER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.LESSER_RITE})`)
- Family: **Aqueous**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- Spirit Cost: 1× Eldritch + 2× Aqueous (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Lesser) | Malum framework |
| Entry Point | `applyEffect(ServerLevel, BlockRiteEffectActivatorEntity, BlockState, BlockPos, float v)` | Override em `SpiritRiteBlockEffect` |
| Effect Center | Posição do ativador (`activator.blockPosition()`) | `center = activator.blockPosition()` |
| Effect Range | Cubo centrado no ativador: raio = `max(0, (int)v - 1)` | `radius = Math.max(0, (int)v - 1)`; loops dx, dy, dz de -radius a +radius |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser, corrupt) com espíritos requeridos (1 Eldritch + 2 Aqueous).
2. Malum chama `applyEffect(level, activator, state, pos, v)`.
3. Calcula `radius = max(0, (int)v - 1)`.
4. Itera todos os blocos no cubo `dx, dy, dz ∈ [-radius, +radius]` centrado no ativador.
5. Para cada bloco: aplica transformações específicas (ver Efeitos).
6. Emite partículas em cada posição processada.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
int radius = Math.max(0, (int)v - 1);
BlockPos center = activator.blockPosition();

for (int dx = -radius; dx <= radius; dx++) {
    for (int dy = -radius; dy <= radius; dy++) {
        for (int dz = -radius; dz <= radius; dz++) {
            BlockPos targetPos = center.offset(dx, dy, dz);
            BlockState targetState = level.getBlockState(targetPos);

            // Remove fire
            if (targetState.is(Blocks.FIRE)) {
                level.removeBlock(targetPos, false);
            }

            // Extingue campfire aceso
            if (targetState.getBlock() instanceof CampfireBlock && (Boolean)targetState.getValue(CampfireBlock.LIT)) {
                level.setBlock(targetPos, targetState.setValue(CampfireBlock.LIT, false), 3);
            }

            // Lava → Obsidiana
            if (targetState.is(Blocks.LAVA)) {
                level.setBlock(targetPos, Blocks.OBSIDIAN.defaultBlockState(), 3);
            }

            // Partículas em cada posição
            this.createEffect(level, targetPos,
                List.of(MalumSpiritTypes.ELDRITCH_SPIRIT,
                        MalumSpiritTypes.AERIAL_SPIRIT,
                        MalumSpiritTypes.AQUEOUS_SPIRIT));
        }
    }
}
```

- **Efeito 1 — Remove fogo:** Qualquer bloco `FIRE` na área é removido (`removeBlock(pos, false)` — sem drop).
- **Efeito 2 — Extingue fogueiras:** Qualquer `CampfireBlock` com `LIT=true` tem o valor setado para `false` (apagada), flag 3 (update neighbors + block update).
- **Efeito 3 — Lava vira obsidiana:** Qualquer bloco `LAVA` (source ou flowing) é substituído por `OBSIDIAN` (default state), flag 3.
- **Partículas:** Em **cada posição** do cubo processada, emite partículas (1 Eldritch + 1 Aerial + 1 Aqueous).
- **Nenhum dano a entidades, cura, status effect, spawn, projétil.** Apenas modificação de blocos estáticos.

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Blocos na área cúbica (Fire, Campfire lit, Lava). |
| Raio/área | Cubo de lado `2*radius+1` centrado no ativador; `radius = max(0, (int)potency - 1)`. |
| Transformações | Fire → air (remove); Campfire lit → unlit; Lava → Obsidian. |
| Spirit Cost | 1 Eldritch + 2 Aqueous (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para blocos que matcham os filtros. |
| Fórmula numérica | `radius = max(0, (int)v - 1)`; itera `(2*radius+1)^3` posições. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserAqueousCorruptedRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base block-based.
- `SpiritRiteEffectTag.LESSER_RITE` — tag.
- `BlockRiteEffectActivatorEntity` — ativador (posição).
- `Blocks.FIRE`, `Blocks.LAVA`, `Blocks.OBSIDIAN` — vanilla block constants.
- `CampfireBlock`, `CampfireBlock.LIT` — vanilla block state property.
- `ServerLevel.getBlockState`, `setBlock`, `removeBlock` — vanilla world ops.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT`, `AQUEOUS_SPIRIT`.
- `createEffect(level, BlockPos, List<SpiritLike>)` — partículas por posição.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_lesser_aqueous_corrupt_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserAqueousCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Mudanças de bloco (fire removido, campfire unlit, lava→obsidian) persistem no chunk/level.dat (vanilla). Partículas client-side.
- **Validade pós-reload:** Blocos modificados permanecem; rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser corrupt block-based (limpeza de fogo/lava em cubo + partículas densas). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (itera cubo, 3 transformações de bloco, partículas por posição).
- **Não hooks mutadores:** Modificação de blocos via `setBlock`/`removeBlock` vanilla é efeito colateral; não há API para reverter/interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:** Não alterar raio (fórmula fixa `max(0, (int)v-1)`); não remover nenhuma das 3 transformações; não assumir que apenas lava source é afetada (flowing também); não injetar lógica extra (dano, entities, etc.); partículas em **todas** posições do cubo (mesmo se não houver transformação).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserAqueousCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserAqueousCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com 3 transformações + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio/cubo, fire removal, campfire unlit, lava→obsidian, densidade partículas) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.