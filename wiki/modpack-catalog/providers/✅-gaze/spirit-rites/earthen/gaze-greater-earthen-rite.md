# Gaze Greater Earthen Rite — gaze:gaze_greater_earthen_rite

Spirit Rite do Malum (Greater, família Earthen, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:gaze_greater_earthen_rite`
- Effect Type ID: `gaze:gaze_greater_earthen_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterEarthenRiteEffect`
- Rite Tags: `GREATER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.GREATER_RITE})`)
- Family: **Earthen**
- Tier: **Greater**
- Corrupt variant: **No**
- Spirit Cost: 2× Eldritch + 2× Earthen (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Greater) | Malum framework |
| Entry Point | `applyEffect(ServerLevel, BlockRiteEffectActivatorEntity, BlockState, BlockPos, float v)` | Override em `SpiritRiteBlockEffect` |
| Effect Center | Posição do ativador (`activator.blockPosition()`) | `center = activator.blockPosition()` |
| Effect Radius | `max(0, (int)v)` — cubo/caixa centrado no ativador | `radius = Math.max(0, (int)v)`; `AABB` inflado por `v` |
| Item Targets | `ItemEntity` com item em `ItemTags.VILLAGER_PLANTABLE_SEEDS` | `level.getEntitiesOfClass(ItemEntity, effectBounds, item -> item.getItem().is(VILLAGER_PLANTABLE_SEEDS))` |
| Block Targets | `FarmBlock` (farmland) com ar acima | `groundState.getBlock() instanceof FarmBlock` && `above.isAir()` |
| Max Seeds | `radius * radius` (limite total de plantios) | `maxSeeds = radius * radius` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Greater) com espíritos requeridos (2 Eldritch + 2 Earthen).
2. Malum chama `applyEffect(level, activator, state, pos, v)`.
3. Calcula `radius = max(0, (int)v)`, `effectBounds = AABB(center).inflate(v)`.
4. Coleta todas `ItemEntity` na área com seeds plantáveis por villagers (tag `VILLAGER_PLANTABLE_SEEDS`).
5. Itera grade 2D `dx, dz ∈ [-radius, +radius]` no Y do centro.
6. Para cada posição: se bloco é `FarmBlock` E ar acima → tenta plantar seed.
7. Pega primeira `ItemEntity` com `BlockItem` cujo bloco é `CropBlock`.
8. Planta crop (`setBlockAndUpdate(above, crop.defaultBlockState())`), consome 1 do stack, descarta entity se vazio.
9. Emite partículas no bloco plantado.
10. Para quando `seedsPlanted >= maxSeeds` ou acabam seeds/itens.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
int radius = Math.max(0, (int)v);
AABB effectBounds = new AABB(center).inflate(v);
List<ItemEntity> items = level.getEntitiesOfClass(
    ItemEntity.class, effectBounds,
    item -> item.getItem().is(ItemTags.VILLAGER_PLANTABLE_SEEDS)
);
int seedsPlanted = 0;
int maxSeeds = radius * radius;

for (dx = -radius..radius, dz = -radius..radius && seedsPlanted < maxSeeds && !items.isEmpty()) {
    BlockPos targetPos = center.offset(dx, 0, dz);
    BlockState groundState = level.getBlockState(targetPos);
    if (groundState.getBlock() instanceof FarmBlock) {
        BlockPos above = targetPos.above();
        if (level.getBlockState(above).isAir()) {
            // Procura seed válida
            for (ItemEntity itemEntity : items) {
                ItemStack stack = itemEntity.getItem();
                if (stack.getItem() instanceof BlockItem blockItem
                    && blockItem.getBlock() instanceof CropBlock crop) {
                    level.setBlockAndUpdate(above, crop.defaultBlockState());
                    stack.shrink(1);
                    if (stack.isEmpty()) itemEntity.discard();
                    seedsPlanted++;
                    this.createEffect(level, above,
                        new SpiritLike[]{
                            MalumSpiritTypes.ELDRITCH_SPIRIT,
                            MalumSpiritTypes.ELDRITCH_SPIRIT,
                            MalumSpiritTypes.EARTHEN_SPIRIT,
                            MalumSpiritTypes.EARTHEN_SPIRIT
                        });
                    break;
                }
            }
            // Remove item entity vazia da lista
            if (seedEntity != null && seedEntity.getItem().isEmpty()) items.remove(seedEntity);
        }
    }
}
```

- **Efeito primário:** **Auto-plantio de crops** — seeds (`VILLAGER_PLANTABLE_SEEDS`) no chão (item entities) são plantadas em farmland adjacente com ar acima.
- **Limite:** Máximo `radius²` plantas (ex: potency 3 → radius 3 → max 9 plantas).
- **Prioridade:** Primeira seed válida encontrada na lista de items (ordem de iteração).
- **Partículas:** 2 Eldritch + 2 Earthen em **cada bloco plantado** (acima do farmland).
- **Nenhum dano, cura, status effect, spawn, projétil ou colheita.** Apenas plantio.
- **Seeds consumidas:** Stack encolhe 1; entity descartada se stack vazio.

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo (itens) | `ItemEntity` com item em `ItemTags.VILLAGER_PLANTABLE_SEEDS` em caixa `AABB(center).inflate(v)`. |
| Alvo (blocos) | `FarmBlock` (farmland) com `Air` acima, em grade 2D raio `radius` no Y do centro. |
| Raio/área | `radius = max(0, (int)v)`; busca itens em caixa 3D; planta em grade 2D `(2*radius+1)²`. |
| Limite plantio | `maxSeeds = radius * radius`. |
| Seed válida | `BlockItem` cujo `getBlock() instanceof CropBlock`. |
| Spirit Cost | 2 Eldritch + 2 Earthen (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | Determinístico até limite; ordem de iteração define quais seeds plantam. |
| Fórmula numérica | `radius = (int)v`; `maxSeeds = radius²`; busca caixa 3D raio `v`. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterEarthenRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base block-based Greater.
- `SpiritRiteEffectTag.GREATER_RITE` — tag.
- `BlockRiteEffectActivatorEntity` — ativador (posição).
- `ItemTags.VILLAGER_PLANTABLE_SEEDS` — vanilla tag para seeds plantáveis por villagers.
- `FarmBlock`, `CropBlock` — vanilla block hierarchy.
- `BlockItem`, `ItemStack`, `ItemEntity` — vanilla items/entities.
- `AABB`, `BlockPos` — vanilla math/world.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`.
- `createEffect(level, BlockPos, SpiritLike[])` — partículas por plantio.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_greater_earthen_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterEarthenRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Crops plantados persistem no chunk (block state + age 0). Item entities consumidas removidas. Partículas client-side.
- **Validade pós-reload:** Crops crescem normalmente; rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Greater block-based (auto-plant seeds em farmland área). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (busca seeds, itera farmland, planta crops, partículas por plantio, limite `radius²`).
- **Não hooks mutadores homologados:** `setBlockAndUpdate` vanilla para plantar; `ItemEntity.discard()` remove entity; `stack.shrink()` consome item. Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não alterar tag `VILLAGER_PLANTABLE_SEEDS` (define seeds válidas).
  - Não remover limite `radius²` (hardcoded).
  - Não assumir que apenas farmland vanilla é alvo (`FarmBlock` inclui modded).
  - Não injetar lógica de bone meal, growth acceleration, harvest.
  - Partículas por plantio (não apenas no centro).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterEarthenRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterEarthenRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect completo confirmado); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, seeds válidas, farmland modded, limite radius², partículas por plantio, ordem seeds) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.