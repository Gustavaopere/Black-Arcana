# Gaze Greater Infernal Rite — gaze:gaze_greater_infernal_rite

Spirit Rite do Malum (Greater, família Infernal, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:gaze_greater_infernal_rite`
- Effect Type ID: `gaze:gaze_greater_infernal_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterInfernalRiteEffect`
- Rite Tags: (nenhum — construtor vazio `super(new SpiritRiteEffectTag[0])`)
- Family: **Infernal**
- Tier: **Greater**
- Corrupt variant: **No**
- Spirit Cost: 2× Eldritch + 1× Sacred + 1× Infernal (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) | Malum framework |
| Target Type | `LivingEntity` (todas entidades vivas no raio) | `getTargetClass() → LivingEntity.class` |
| Effect Range | Determinado pelo Malum (potency `v` do rite) | `SpiritRiteEntityEffect` radial padrão |
| Target Filter | Nenhum (herda `canApplyEffect` padrão = true) | Não sobrescrito |

**Fluxo de ativação:**
1. Player realiza Spirit Rite com espíritos requeridos (2 Eldritch + 1 Sacred + 1 Infernal).
2. Malum resolve rite entity-targeted radial → `findNearbyTargets` padrão.
3. Para cada `LivingEntity` no raio: `applyEffect` chamado.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
entity.setRemainingFireTicks(60);
this.createEffect(
    level,
    entity,
    List.of(MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.SACRED_SPIRIT,
            MalumSpiritTypes.INFERNAL_SPIRIT)
);
```

- **Efeito primário:** Incendeia a entidade por **60 ticks (3 segundos)** — `entity.setRemainingFireTicks(60)`. Isso define o tempo restante de fogo; se a entidade já estiver queimando, pode estender ou sobrescrever (comportamento vanilla: seta o valor).
- **Partículas:** 2 Eldritch + 1 Sacred + 1 Infernal por target.
- **Nenhum dano direto adicional** (o fogo vanilla causa dano por tick), **nenhuma cura, status effect custom, modificação de bloco, spawn ou projétil.**
- **Aplica a TODAS LivingEntity** no raio (players, mobs passivos, mobs hostis, etc.).

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Todas `LivingEntity` no raio radial. |
| Raio/área | Determinado pela potency `v` do rite (Malum padrão radial). |
| Fire Duration | 60 ticks (3 segundos) — `setRemainingFireTicks(60)`. |
| Spirit Cost | 2 Eldritch + 1 Sacred + 1 Infernal (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para todas entidades vivas no raio. |
| Fórmula numérica | Duração fogo = 60 ticks (constante). |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterInfernalRiteEffect` extends `SpiritRiteEntityEffect<LivingEntity>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base radial entity-targeted.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `SACRED_SPIRIT`, `INFERNAL_SPIRIT`.
- `LivingEntity.setRemainingFireTicks(int)` — vanilla fire mechanic.
- `createEffect(level, entity, List<SpiritLike>)` — partículas.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_greater_infernal_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterInfernalRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** `fireTicks` da entidade salvo no NBT (vanilla). Partículas client-side.
- **Validade pós-reload:** Entidades recarregam com fire ticks restantes. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum radial (incendeia entidades em área). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (setRemainingFireTicks 60 + partículas).
- **Não hooks mutadores homologados:** `setRemainingFireTicks` é API vanilla; fogo segue regras vanilla (dano, spread, extinção por água/chuva). Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:** Não alterar duração fixa 60 ticks; não adicionar dano instantâneo; não filtrar tipos de entidade (afeta todas LivingEntity); não injetar lógica de fire immunity check (vanilla já trata).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterInfernalRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterInfernalRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com setRemainingFireTicks 60 + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, fire ticks real, dano fogo vanilla, partículas, interação com fire resistance, chuva) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.