# Gaze Greater Arcane Rite — gaze:gaze_greater_arcane_rite

Spirit Rite do Malum (Greater, família Arcane, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:gaze_greater_arcane_rite`
- Effect Type ID: `gaze:gaze_greater_arcane_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterArcaneRiteEffect`
- Rite Tags: `GREATER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.GREATER_RITE})`)
- Family: **Arcane**
- Tier: **Greater**
- Corrupt variant: **No** (família Arcane não tem variants corrupt)
- Spirit Cost: 2× Eldritch + 1× Sacred + 2× Arcane (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Greater) | Malum framework |
| Entry Points | `triggerRiteEffect` (pré-scan) → `applyEffect` (execução) | Overrides em `SpiritRiteBlockEffect` |
| Scan Radius | 5 blocos horizontais, Y 0 a +5 do centro | `getNearbyBlocks(level, pos, 5, RandomizableContainerBlockEntity.class)` |
| Scan Targets | `RandomizableContainerBlockEntity` (baús, barris, etc.) + `SpiritJarBlockEntity` | `blockClass.isAssignableFrom` + `SpiritJarBlockEntity.class.isAssignableFrom` |
| Effect Radius (items) | `v - 1` (potency menos 1), esfera | `AABB(effectCenter).inflate(radius)` |
| Effect Targets | `ItemEntity` vivas com item não-vazio | `level.getEntitiesOfClass(ItemEntity.class, ..., e -> e.isAlive() && !e.getItem().isEmpty())` |
| Activation Condition | Requer pelo menos 1 baú OU 1 Spirit Jar no scan radius | `triggerRiteEffect` retorna `false` se ambos vazios |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Greater) com espíritos requeridos (2 Eldritch + 1 Sacred + 2 Arcane).
2. Malum chama `triggerRiteEffect(level, pos, definingSpirit, parameters)`.
3. **Pré-scan:** Escaneia cubo raio 5, Y 0 a +5 do centro do rite. Popula `cachedChests` (containers) e `cachedJars` (Spirit Jars).
4. Se **nenhum** baú E nenhum jar encontrados → retorna `false` (rite aborta/sem efeito).
5. Se houver alvos → chama `super.triggerRiteEffect` (prossede para `applyEffect`).
6. `applyEffect`: coleta `ItemEntity` em esfera de raio `v-1` do ativador.
7. Para cada item entity: tenta inserir em Spirit Jars (apenas `SpiritShardItem`), depois em baús (qualquer item).
8. Emite partículas no centro do efeito.

## 3. Efeitos e resultado

**`triggerRiteEffect` / `getNearbyBlocks` (bytecode):**
```java
// Scan: radius 5 horizontal, Y 0..5
for (dx=-5..5, dy=0..5, dz=-5..5):
    BlockEntity be = level.getBlockEntity(pos.offset(dx,dy,dz));
    if (be instanceof RandomizableContainerBlockEntity) cachedChests.add(pos);
    else if (be instanceof SpiritJarBlockEntity) cachedJars.add(pos);
```

**`applyEffect` (bytecode):**
```java
int radius = (int)(v - 1.0F);
BlockPos effectCenter = activator.blockPosition();

for (ItemEntity itemEntity : level.getEntitiesOfClass(
    ItemEntity.class, new AABB(effectCenter).inflate(radius),
    e -> e.isAlive() && !e.getItem().isEmpty()
)) {
    ItemStack stack = itemEntity.getItem();
    boolean inserted = false;

    // 1. Tenta Spirit Jars (apenas SpiritShardItem)
    for (BlockPos jarPos : cachedJars) {
        SpiritJarBlockEntity jar = level.getBlockEntity(jarPos);
        if (jar != null && stack.getItem() instanceof SpiritShardItem
            && jar.getInventory(Direction.NORTH).isItemValid(1, stack)) {
            ItemStack remaining = jar.getInventory(Direction.NORTH).insertItem(1, stack, false);
            if (remaining.isEmpty()) { itemEntity.discard(); inserted = true; break; }
            itemEntity.setItem(remaining); inserted = true;
        }
    }

    // 2. Tenta Baús (qualquer item)
    if (!inserted) {
        for (BlockPos chestPos : cachedChests) {
            ChestBlockEntity chest = level.getBlockEntity(chestPos);
            if (chest != null) {
                ItemStack remaining = insertIntoChest(chest, stack.copy());
                chest.setChanged();
                if (remaining.isEmpty()) { itemEntity.discard(); break; }
                itemEntity.setItem(remaining);
            }
        }
    }
}

// Partículas
this.createEffect(level, effectCenter,
    new SpiritLike[]{
        MalumSpiritTypes.ELDRITCH_SPIRIT,
        MalumSpiritTypes.ELDRITCH_SPIRIT,
        MalumSpiritTypes.SACRED_SPIRIT,
        MalumSpiritTypes.ARCANE_SPIRIT,
        MalumSpiritTypes.ARCANE_SPIRIT
    });
```

**`insertIntoChest` helper (bytecode):**
```java
for (int i = 0; i < chest.getContainerSize(); i++) {
    ItemStack slot = chest.getItem(i);
    if (slot.isEmpty()) { chest.setItem(i, stack); return ItemStack.EMPTY; }
    if (ItemStack.isSameItemSameComponents(slot, stack) && slot.getCount() < slot.getMaxStackSize()) {
        int transferable = Math.min(stack.getCount(), slot.getMaxStackSize() - slot.getCount());
        slot.grow(transferable);
        stack.shrink(transferable);
        if (stack.isEmpty()) return ItemStack.EMPTY;
    }
}
return stack; // remaining
```

- **Efeito primário:** **Auto-coleta/armazenamento de itens** — item entities no chão (raio `v-1`) são sugados para:
  1. **Spirit Jars** prioritariamente — **apenas `SpiritShardItem`** (shards de espírito), slot 1 (Direction.NORTH).
  2. **Baús/containers** (RandomizableContainerBlockEntity) — qualquer item, stack merge padrão.
- **Item entities** que forem totalmente armazenados são `discard()` (removidos do mundo). Parcialmente armazenados têm stack atualizado.
- **Partículas:** 2 Eldritch + 1 Sacred + 2 Arcane no centro do ativador.
- **Nenhum dano, cura, status effect, modificação de bloco (exceto inventário de containers), spawn ou projétil.**
- **Condição de aborto:** Se não houver **nenhum** baú E nenhum Spirit Jar no scan radius (5, Y 0..5), o rite falha silenciosamente (`triggerRiteEffect` retorna `false`).

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo (scan) | `RandomizableContainerBlockEntity` + `SpiritJarBlockEntity` em cubo raio 5, Y 0..5. |
| Alvo (efeito) | `ItemEntity` vivas com item em esfera raio `v-1` do ativador. |
| Prioridade armazenamento | 1. Spirit Jars (apenas SpiritShardItem) → 2. Baús (qualquer item). |
| Raio scan | 5 blocos horizontal, Y 0 a +5 (fixo, não escala com potency). |
| Raio coleta | `v - 1` (potency do rite menos 1). |
| Spirit Cost | 2 Eldritch + 1 Sacred + 2 Arcane (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para items no raio se houver storage disponível; 0% se scan vazio (aborta). |
| Fórmula numérica | Scan: 11×6×11 = 726 posições checadas; Coleta: esfera raio `(int)(v-1)`. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterArcaneRiteEffect` extends `SpiritRiteBlockEffect`.
- Campos de instância: `cachedChests: List<BlockPos>`, `cachedJars: List<BlockPos>` (mutáveis, preenchidos no `triggerRiteEffect`, lidos no `applyEffect`).

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base block-based Greater.
- `SpiritRiteEffectTag.GREATER_RITE` — tag.
- `SpiritRiteEffect.RiteParameters`, `SpiritArcanaType` — parâmetros (não usados no corpo).
- `SpiritJarBlockEntity`, `SpiritShardItem` — Malum spirit storage.
- `RandomizableContainerBlockEntity`, `ChestBlockEntity` — vanilla/Malum containers.
- `ItemEntity`, `ItemStack`, `BlockEntity`, `BlockPos`, `AABB`, `Direction` — vanilla.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `SACRED_SPIRIT`, `ARCANE_SPIRIT`.
- `createEffect(level, BlockPos, SpiritLike[])` — partículas.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_greater_arcane_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios. **Nota:** Campos `cachedChests`/`cachedJars` são estado transitório por instância do rite; não são persistidos (não há codec).

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterArcaneRiteEffect`.
- **Estado:** **Stateful transitório** — `cachedChests` e `cachedJars` populados em `triggerRiteEffect`, consumidos em `applyEffect`. Instância singleton registrada no Malum; listas reusadas entre ativações (podem conter posições stale se não limpas — bytecode não limpa listas antes de popular, **apenas adiciona**; potencial bug: listas crescem indefinidamente se rite repetido).
- **Persistência:** Mudanças em inventários de `ChestBlockEntity`/`SpiritJarBlockEntity` persistem no chunk (NBT). `ItemEntity` removidas persistem (despawn). Partículas client-side.
- **Validade pós-reload:** Containers recarregam com itens; listas em memória zeradas (nova instância ou GC). Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Greater block-based (scan containers → coleta items → auto-armazena em jars/baús). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `triggerRiteEffect` (scan + abort condition), `applyEffect` (coleta items, prioridade jars→baús, insert logic, partículas).
- **Não hooks mutadores homologados:** Modificação de inventários via `setItem`/`insertItem` vanilla/Malum é efeito colateral; `ItemEntity.discard()` remove entidade. Não há API para interceptar/cancelar.
- **Dependências:** Requer Malum (obrigatório — `SpiritJarBlockEntity`, `SpiritShardItem`, `SpiritRiteBlockEffect`, `TotemBaseBlock` não usado aqui mas no addon).
- **NO_MUTATION / fail-closed:**
  - Não alterar prioridade (jars primeiro, apenas shards).
  - Não remover condição de aborto (scan vazio → false).
  - Não assumir que `cachedChests`/`cachedJars` são limpos entre runs (bytecode **não limpa** — acumula posições; observar em QA).
  - Não injetar lógica extra (dano, sort, filter extra).
  - Não presumir que apenas baús vanilla são afetados (qualquer `RandomizableContainerBlockEntity`).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterArcaneRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterArcaneRiteEffect`
- **Evidência:** Bytecode auditado integralmente (triggerRiteEffect, getNearbyBlocks, applyEffect, insertIntoChest confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de scan radius, abort condition, coleta items, prioridade jars vs baús, shard-only em jars, stack merge, partículas, acúmulo cached lists) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido. **Observação:** Possível memory leak em `cachedChests`/`cachedJars` (não limpos antes de `add`) — verificar se Malum reinstancia effect class por rite.