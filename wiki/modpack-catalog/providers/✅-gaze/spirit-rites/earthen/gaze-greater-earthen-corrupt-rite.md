# Gaze Greater Earthen Corrupt Rite — gaze:gaze_greater_earthen_corrupt_rite

Spirit Rite do Malum (Greater, família Earthen, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:gaze_greater_earthen_corrupt_rite`
- Effect Type ID: `gaze:gaze_greater_earthen_corrupt_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterEarthenCorruptedRiteEffect`
- Rite Tags: `GREATER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.GREATER_RITE})`)
- Family: **Earthen**
- Tier: **Greater**
- Corrupt variant: **Yes**
- Spirit Cost: 2× Eldritch + 2× Earthen (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Greater) | Malum framework |
| Entry Point | `applyEffect(ServerLevel, BlockRiteEffectActivatorEntity, BlockState, BlockPos, float potency)` | Override em `SpiritRiteBlockEffect` |
| Effect Bounds | Esfera centrada no ativador: raio = `max(0, (int)potency)` | `getEffectBounds(pos, potency) → AABB(pos).inflate(range)` |
| Item Targets | `ItemEntity` vivas cujo item é `BlockItem` (qualquer bloco colocável) | `level.getEntitiesOfClass(ItemEntity, bounds)` + `stack.getItem() instanceof BlockItem` |
| Place Targets | Posições adjacentes 3x3 (dx,dz ∈ [-1,1]) **abaixo** do item (ground), se sólido e ar acima | `groundPos = itemPos.offset(dx, -1, dz)`; `groundState.isSolidRender` && `level.isEmptyBlock(placePos)` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Greater, corrupt) com espíritos requeridos (2 Eldritch + 2 Earthen).
2. Malum chama `applyEffect(level, activator, state, pos, potency)`.
3. Calcula bounds esféricos raio `max(0, (int)potency)` no ativador.
4. Para cada `ItemEntity` na área com `BlockItem`:
   - Tenta colocar o bloco em uma das 9 posições adjacentes horizontais **abaixo** do item (dx,dz ∈ [-1,1], dy=-1).
   - Condição: bloco de chão (`groundPos`) deve ser `isSolidRender` E posição acima (`placePos`) deve ser ar (`isEmptyBlock`).
   - Primeira posição válida encontrada: `setBlockAndUpdate(placePos, block.defaultBlockState())`, consome 1 do stack, descarta entity se vazio.
   - Emite partículas no bloco colocado.
   - Para após primeiro sucesso por item entity (`planted = true` break).

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
for (ItemEntity itemEntity : level.getEntitiesOfClass(ItemEntity.class, getEffectBounds(pos, potency))) {
    ItemStack stack = itemEntity.getItem();
    if (stack.getItem() instanceof BlockItem blockItem) {
        BlockPos itemPos = itemEntity.blockPosition();
        boolean planted = false;

        for (dx = -1..1 && !planted, dz = -1..1 && !planted) {
            BlockPos groundPos = itemPos.offset(dx, -1, dz);
            BlockPos placePos = groundPos.above();
            BlockState groundState = level.getBlockState(groundPos);
            if (groundState.isSolidRender(level, groundPos) && level.isEmptyBlock(placePos)) {
                level.setBlockAndUpdate(placePos, blockItem.getBlock().defaultBlockState());
                stack.shrink(1);
                if (stack.isEmpty()) itemEntity.discard();
                planted = true;
                this.createEffect(level, placePos,
                    new SpiritLike[]{
                        MalumSpiritTypes.ELDRITCH_SPIRIT,
                        MalumSpiritTypes.ELDRITCH_SPIRIT,
                        MalumSpiritTypes.EARTHEN_SPIRIT,
                        MalumSpiritTypes.EARTHEN_SPIRIT
                    });
            }
        }
    }
}
```

- **Efeito primário:** **Auto-colocação de blocos** — item entities no chão que são `BlockItem` (qualquer bloco colocável: dirt, stone, cobble, logs, etc.) são "pegos" e colocados no primeiro local válido adjacente (3x3 horizontal, 1 bloco abaixo do item).
- **Validação de colocação:** Chão deve ser sólido (`isSolidRender`) E espaço acima deve ser ar (`isEmptyBlock`). Não verifica `canPlaceBlock` completo (ex: não checa suporte lateral, água, etc.).
- **Qualquer BlockItem:** Diferente do Greater não-corrupt (apenas seeds/VILLAGER_PLANTABLE_SEEDS), aqui **qualquer** `BlockItem` serve.
- **Uma colocação por item entity:** Para no primeiro spot válido encontrado (ordem dx,dz).
- **Partículas:** 2 Eldritch + 2 Earthen no bloco colocado.
- **Nenhum plantio de crop específico, till, bone meal, dano, status effect, spawn ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo (itens) | `ItemEntity` com `BlockItem` em esfera raio `max(0, (int)potency)` do ativador. |
| Alvo (posição) | Grade 3x3 horizontal (dx,dz ∈ [-1,1]) **abaixo** do item (dy=-1). |
| Condição colocação | `ground.isSolidRender` && `above.isEmptyBlock` (básico, não `canPlaceBlock` completo). |
| Bloco colocado | `blockItem.getBlock().defaultBlockState()` (estado padrão do bloco). |
| Spirit Cost | 2 Eldritch + 2 Earthen (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% por item entity se houver spot válido adjacente; 0% se não houver. |
| Fórmula numérica | Raio busca = `(int)potency`; tentativas colocação = 9 posições fixas por item. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterEarthenCorruptedRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base block-based Greater.
- `SpiritRiteEffectTag.GREATER_RITE` — tag.
- `BlockRiteEffectActivatorEntity` — ativador (posição para bounds).
- `BlockItem`, `ItemStack`, `ItemEntity` — vanilla.
- `BlockState.isSolidRender(Level, BlockPos)`, `Level.isEmptyBlock(BlockPos)` — vanilla placement checks.
- `Level.setBlockAndUpdate(BlockPos, BlockState)` — vanilla block place.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`.
- `createEffect(level, BlockPos, SpiritLike[])` — partículas por colocação.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_greater_earthen_corrupt_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterEarthenCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Blocos colocados persistem no chunk (block state). Item entities consumidas removidas. Partículas client-side.
- **Validade pós-reload:** Blocos colocados permanecem; rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Greater corrupt block-based (auto-place qualquer BlockItem adjacente a items no chão). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (bounds esférico → itera items BlockItem → tenta 9 posições adjacentes abaixo → place + partículas).
- **Não hooks mutadores homologados:** `setBlockAndUpdate` vanilla; `ItemEntity.discard()`; `stack.shrink()`. Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não restringir a seeds/crops (qualquer `BlockItem` é válido).
  - Não fortalecer check de colocação (usa `isSolidRender` + `isEmptyBlock`, não `canPlaceBlock`).
  - Não alterar busca 3x3 fixa adjacente abaixo do item.
  - Não assumir que item entity está no chão (pode estar no ar; `blockPosition()` pega posição do centro).
  - Partículas por colocação (não apenas centro).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterEarthenCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterEarthenCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com bounds, BlockItem check, 3x3 adjacente, isSolidRender/isEmptyBlock, setBlockAndUpdate confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio esférico, BlockItems variados, colocação adjacente, checks sólido/ar, partículas, falha se sem spot) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.