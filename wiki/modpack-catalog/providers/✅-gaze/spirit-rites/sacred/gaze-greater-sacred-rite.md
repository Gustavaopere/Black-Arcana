# Gaze Greater Sacred Rite — gaze:gaze_greater_sacred_rite

Spirit Rite do Malum (Greater, família Sacred, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:gaze_greater_sacred_rite`
- Effect Type ID: `gaze:gaze_greater_sacred_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterSacredRiteEffect`
- Rite Tags: `GREATER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.GREATER_RITE})`)
- Family: **Sacred**
- Tier: **Greater**
- Corrupt variant: **No**
- Spirit Cost: 2× Eldritch + 2× Sacred (JSON: `GazeRiteRegistry.GAZE_GREATER_SACRED_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Greater) | Malum framework |
| Entry Point | `applyEffect(ServerLevel, BlockRiteEffectActivatorEntity, BlockState, BlockPos, float v)` | Override em `SpiritRiteBlockEffect` |
| Effect Bounds | Cubo centrado no ativador: raio `v` (AABB `x±v, y±v, z±v`) | `new AABB(x-v, y-v, z-v, x+v, y+v, z+v)` |
| Item Targets | `ItemEntity` na área com itens específicos | `level.getEntitiesOfClass(ItemEntity.class, effectBounds)` |
| Items válidos | `Items.MELON_SLICE`, `Items.CARROT`, `MalumItems.MALIGNANT_LEAD` | Comparação `==` e `.equals()` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Greater) com espíritos requeridos (2 Eldritch + 2 Sacred).
2. Malum chama `applyEffect(level, activator, state, pos, v)`.
3. Calcula bounds esféricos/cúbicos raio `v` no ativador.
4. Coleta todas `ItemEntity` na área.
5. Conta stacks de: Melon Slice, Carrot, Malignant Lead.
6. **Se melonCount ≥ 8 OU carrotCount ≥ 8:** consome 8 do item correspondente (melancia → glistering melon slice; cenoura → golden carrot), spawna resultado no centro + 1Y.
7. **Se malignantLeadCount > 0:** consome TODO malignant lead na área, spawna Cthonic Gold (quantidade 1:1) no centro + 1Y.
8. Se qualquer transformação ocorreu → emite partículas no centro (bloco do ativador).

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
AABB effectBounds = new AABB(x - v, y - v, z - v, x + v, y + v, z + v);
List<ItemEntity> items = level.getEntitiesOfClass(ItemEntity.class, effectBounds);

// Contagem
int melonCount = 0, carrotCount = 0, malignantLeadCount = 0;
for (ItemEntity itemEntity : items) {
    ItemStack stack = itemEntity.getItem();
    Item item = stack.getItem();
    if (item == Items.MELON_SLICE) melonCount += stack.getCount();
    else if (item == Items.CARROT) carrotCount += stack.getCount();
    else if (item.equals(MalumItems.MALIGNANT_LEAD.get())) malignantLeadCount += stack.getCount();
}

boolean didTransform = false;

// Melon Slice → Glistering Melon Slice (precisa 8)
if (melonCount >= 8 || carrotCount >= 8) {
    Item targetItem = melonCount >= 8 ? Items.MELON_SLICE : Items.CARROT;
    Item resultItem = melonCount >= 8 ? Items.GLISTERING_MELON_SLICE : Items.GOLDEN_CARROT;
    int toConsume = 8;
    for (ItemEntity itemEntity : items) {
        ItemStack stack = itemEntity.getItem();
        if (stack.getItem() == targetItem && toConsume > 0) {
            int consumeAmount = Math.min(toConsume, stack.getCount());
            stack.shrink(consumeAmount);
            toConsume -= consumeAmount;
            if (stack.isEmpty()) itemEntity.discard();
        }
    }
    level.addFreshEntity(new ItemEntity(level, x, y + 1.0, z, new ItemStack(resultItem)));
    didTransform = true;
}

// Malignant Lead → Cthonic Gold (1:1, todo)
if (malignantLeadCount > 0) {
    int toConvert = malignantLeadCount;
    for (ItemEntity itemEntity : items) {
        ItemStack stack = itemEntity.getItem();
        if (stack.getItem().equals(MalumItems.MALIGNANT_LEAD.get()) && toConvert > 0) {
            int convertAmount = Math.min(toConvert, stack.getCount());
            stack.shrink(convertAmount);
            toConvert -= convertAmount;
            if (stack.isEmpty()) itemEntity.discard();
            level.addFreshEntity(new ItemEntity(level, x, y + 1.0, z, new ItemStack((ItemLike)MalumItems.CTHONIC_GOLD.get(), convertAmount)));
        }
    }
    didTransform = true;
}

if (didTransform) {
    this.createEffect(level, activator.blockPosition(),
        new SpiritLike[]{
            MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.SACRED_SPIRIT, MalumSpiritTypes.SACRED_SPIRIT
        });
}
```

- **Efeito primário:** **Transmutação de itens no chão** (item entities) em área cúbica raio `v`:
  - **8× Melon Slice → 1× Glistering Melon Slice** (prioridade sobre carrot se ambos ≥ 8)
  - **8× Carrot → 1× Golden Carrot** (se melon < 8 e carrot ≥ 8)
  - **N× Malignant Lead → N× Cthonic Gold** (1:1, todo lead na área)
- **Consumo:** Stacks encolhem; entities descartadas se vazias. Consome de múltiplas entities se necessário.
- **Resultado:** Spawnado como `ItemEntity` fresco no centro (X, Y+1, Z do ativador).
- **Partículas:** 2 Eldritch + 2 Sacred no **bloco do ativador** (apenas 1 vez por ativação, se houve transformação).
- **Nenhum dano, cura, status effect, modificação de bloco, spawn de entidade viva ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo (itens) | `ItemEntity` com Melon Slice, Carrot ou Malignant Lead em cubo raio `v` do ativador. |
| Raio/área | Cubo `AABB(x±v, y±v, z±v)` centrado no ativador. |
| Requisito melon/carrot | Mínimo 8 unidades totais (soma de stacks). |
| Requisito lead | Qualquer quantidade (> 0). |
| Prioridade | Melon Slice tem prioridade sobre Carrot se ambos ≥ 8. |
| Conversão Lead | 1:1, todo lead na área consumido. |
| Spirit Cost | 2 Eldritch + 2 Sacred (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | Determinístico se itens suficientes na área. |
| Fórmula numérica | Raio busca = `v` (float → double); consumo fixo 8; lead 1:1. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterSacredRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base block-based Greater.
- `SpiritRiteEffectTag.GREATER_RITE` — tag.
- `BlockRiteEffectActivatorEntity` — ativador (posição X,Y,Z para bounds).
- `ItemEntity`, `ItemStack`, `Item` — vanilla items/entities.
- `Items.MELON_SLICE`, `Items.CARROT`, `Items.GLISTERING_MELON_SLICE`, `Items.GOLDEN_CARROT` — vanilla items.
- `MalumItems.MALIGNANT_LEAD`, `MalumItems.CTHONIC_GOLD` — itens Malum (registry).
- `ServerLevel.getEntitiesOfClass`, `addFreshEntity` — vanilla world ops.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `SACRED_SPIRIT`.
- `createEffect(level, BlockPos, SpiritLike[])` — partículas no centro.

**Registro:** Código em `GazeRiteRegistry.GAZE_GREATER_SACRED_RITE` (ID `gaze_greater_sacred_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterSacredRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Itens consumidos removidos; novos itens spawnados como `ItemEntity` persistem no chunk. Partículas client-side.
- **Validade pós-reload:** Itens no chão permanecem; rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Greater block-based (transmuta item entities em área: melancia/cenoura → versões douradas 8:1; malignant lead → cthonic gold 1:1). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (bounds cúbico → conta itens → consome 8 melon OU 8 carrot → spawna resultado; consome todo lead → spawna cthonic gold; partículas se transformou).
- **Não hooks mutadores homologados:** `ItemEntity.discard()`, `stack.shrink()`, `addFreshEntity` vanilla; não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório — `MalumItems`, `SpiritRiteBlockEffect`).
- **NO_MUTATION / fail-closed:**
  - Não alterar ratio 8:1 (hardcoded).
  - Não alterar prioridade melon > carrot (código explícito).
  - Não assumir que apenas 1 stack é consumida (itera múltiplas entities).
  - Não assumir posicionamento exato do resultado (sempre centro + 1Y).
  - Partículas apenas se `didTransform` (não em toda ativação).
  - Lead converte TODO na área (não limitado).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterSacredRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterSacredRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect completo com bounds, contagem, consumo, prioridade, spawn, partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio cúbico, contagem multi-stack, prioridade melon/carrot, lead 1:1, spawn centro+1Y, partículas condicionais) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.