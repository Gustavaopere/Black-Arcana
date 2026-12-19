# Gaze Greater Wicked Rite — gaze:gaze_greater_wicked_rite

Spirit Rite do Malum (Greater, família Wicked, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:gaze_greater_wicked_rite`
- Effect Type ID: `gaze:gaze_greater_wicked_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterWickedRiteEffect`
- Rite Tags: (nenhum — construtor vazio `super(new SpiritRiteEffectTag[0])`)
- Family: **Wicked**
- Tier: **Greater**
- Corrupt variant: **No**
- Spirit Cost: 2× Eldritch + 1× Arcane + 1× Wicked (JSON: `GazeRiteRegistry.GAZE_GREATER_WICKED_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted, radial) | Malum framework + `SpiritRiteEntityEffect` |
| Target Type | `Mob` (todas mobs vivas, incluindo passivas/neutral) | `getTargetClass() → Mob.class` |
| Effect Range | Determinado pela potency `v` do rite (Malum padrão radial) | `SpiritRiteEntityEffect` base |
| Target Filter | Nenhum adicional (herda `canApplyEffect` padrão = true) | Não sobrescrito |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Greater) com espíritos requeridos (2 Eldritch + 1 Arcane + 1 Wicked).
2. Malum resolve rite entity-targeted radial → `findNearbyTargets` padrão.
3. Para cada `Mob` no raio: `applyEffect` chamado.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
mob.heal(2.0F);
this.createEffect(
    serverLevel,
    mob,
    List.of(MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.ARCANE_SPIRIT, MalumSpiritTypes.WICKED_SPIRIT)
);
```

- **Efeito primário:** **Cura 2.0 HP (1 coração)** para **todo Mob** no raio (inclui passivas, neutral, hostis — qualquer `Mob`).
- **Mecânica vanilla:** `LivingEntity.heal(float)` — cura HP atual, não excede max HP, não remove efeitos, não limpa fogo.
- **Partículas:** 2 Eldritch + 1 Arcane + 1 Wicked por target.
- **Nenhum dano, status effect, modificação de bloco, spawn ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Todas `Mob` no raio radial (inclui animals, villagers, monsters, golems). |
| Raio/área | Determinado pela potency `v` do rite (Malum padrão radial). |
| Cura | `heal(2.0F)` = 2 HP (1 coração), clampado no max HP. |
| Spirit Cost | 2 Eldritch + 1 Arcane + 1 Wicked (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para todos Mobs no raio. |
| Fórmula numérica | Cura fixa 2.0 HP. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterWickedRiteEffect` extends `SpiritRiteEntityEffect<Mob>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base radial entity-targeted.
- `Mob` — vanilla entity classification (todas mobs vivas).
- `LivingEntity.heal(float)` — vanilla heal (não excede max HP).
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `ARCANE_SPIRIT`, `WICKED_SPIRIT`.
- `createEffect(level, entity, List<SpiritLike>)` — partículas por target.

**Registro:** Código em `GazeRiteRegistry.GAZE_GREATER_WICKED_RITE` (ID `gaze_greater_wicked_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterWickedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** HP curado persiste na entidade (vanilla). Partículas client-side.
- **Validade pós-reload:** Mobs recarregam com HP curado. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Greater radial (cura 2 HP todos Mobs em área). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (heal 2.0F + partículas).
- **Não hooks mutadores homologados:** `heal` vanilla; não há API para interceptar cura de rite.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não alterar valor cura (2.0F fixo).
  - Não restringir a Monster (alvo é `Mob` — inclui passivas).
  - Não adicionar overheal (vanilla clampa no max HP).
  - Partículas por target (não apenas centro).
  - Não verificar se já está no max HP (heal é no-op se full).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterWickedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterWickedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com heal 2.0F + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, cura 2 HP real, Mob vs Monster, partículas, clamp max HP) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.