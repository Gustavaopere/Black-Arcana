# Gaze Greater Aqueous Corrupt Rite — gaze:gaze_greater_aqueous_corrupt_rite

Spirit Rite do Malum (Greater, família Aqueous, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:gaze_greater_aqueous_corrupt_rite`
- Effect Type ID: `gaze:gaze_greater_aqueous_corrupt_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAqueousCorruptedRiteEffect`
- Rite Tags: (nenhum — construtor vazio `super(new SpiritRiteEffectTag[0])`)
- Family: **Aqueous**
- Tier: **Greater**
- Corrupt variant: **Yes**
- Spirit Cost: 2× Eldritch + 1× Wicked + 1× Aqueous (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) | Malum framework |
| Target Type | `LivingEntity` (todas entidades vivas no raio) | `getTargetClass() → LivingEntity.class` |
| Effect Range | Determinado pelo Malum (potency `v` do rite) | `SpiritRiteEntityEffect` radial padrão |
| Target Filter | Deve estar chovendo no nível **E** alvo não pode ser jogador em modo criativo | `canApplyEffect` verifica `level.isRaining() && !(entity instanceof Player && player.isCreative())` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite com espíritos requeridos (2 Eldritch + 1 Wicked + 1 Aqueous).
2. Malum resolve rite entity-targeted radial → `findNearbyTargets` padrão do Malum.
3. Para cada `LivingEntity` no raio: filtro `canApplyEffect` (chuva + não creative).
4. Se passa, `applyEffect` chamado para cada target.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
level.addFreshEntity(new LightningBolt(EntityType.LIGHTNING_BOLT, level));
this.createEffect(
    level,
    entity,
    List.of(MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.WICKED_SPIRIT,
            MalumSpiritTypes.AQUEOUS_SPIRIT)
);
```

- **Efeito primário:** Spawna um `LightningBolt` (raio) na posição da entidade alvo — `level.addFreshEntity(new LightningBolt(...))`.
- **Partículas:** `createEffect` emite 2 Eldritch + 1 Wicked + 1 Aqueous por target.
- **Nenhum dano direto adicional** (o raio vanilla causa dano de fogo/choque normal), **nenhuma cura, status effect custom, modificação de bloco, spawn de outra entidade ou projétil.**
- **Condição estrita:** só aplica se estiver chovendo (`level.isRaining()`) E o alvo não for jogador criativo.

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Todas `LivingEntity` no raio que passam no filtro. |
| Raio/área | Determinado pela potency `v` do rite (Malum padrão radial). |
| Efeito | Spawn de `LightningBolt` vanilla na posição do target. |
| Spirit Cost | 2 Eldritch + 1 Wicked + 1 Aqueous (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para entidades no raio que passam no filtro de chuva/creative. |
| Fórmula numérica | Nenhuma além dos valores constantes. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterAqueousCorruptedRiteEffect` extends `SpiritRiteEntityEffect<LivingEntity>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base radial entity-targeted.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `WICKED_SPIRIT`, `AQUEOUS_SPIRIT`.
- `EntityType.LIGHTNING_BOLT`, `LightningBolt`, `ServerLevel.addFreshEntity` — vanilla lightning spawn.
- `ServerLevel.isRaining()`, `Player.isCreative()` — vanilla checks.
- `createEffect(level, entity, List<SpiritLike>)` — partículas.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_greater_aqueous_corrupt_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterAqueousCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** `LightningBolt` é entidade vanilla temporária; partículas client-side. Nenhum `SavedData` próprio.
- **Validade pós-reload:** Entidades lightning despawnam naturalmente; rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum radial (lightning strike em área condicional a chuva). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `canApplyEffect` (filtro chuva + não creative), `applyEffect` (lightning spawn + partículas).
- **Não hooks mutadores:** Spawn de lightning vanilla é efeito colateral padrão; não há API para interceptar/cancelar.
- **Dependências:** Requer Malum.
- **NO_MUTATION / fail-closed:** Não alterar filtro de chuva; não adicionar dano extra; não presumir que lightning não causa fogo (vanilla behavior); não injetar lógica extra no spawn.

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterAqueousCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAqueousCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (canApplyEffect, applyEffect com LightningBolt confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste com chuva, lightning spawn real, partículas, interação creative, dano vanilla do raio) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.