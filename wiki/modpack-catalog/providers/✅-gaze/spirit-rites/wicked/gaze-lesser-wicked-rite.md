# Gaze Lesser Wicked Rite — gaze:gaze_lesser_wicked_rite

Spirit Rite do Malum (Lesser, família Wicked, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:gaze_lesser_wicked_rite`
- Effect Type ID: `gaze:gaze_lesser_wicked_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserWickedRiteEffect`
- Rite Tags: (nenhum — construtor vazio `super(new SpiritRiteEffectTag[0])`)
- Family: **Wicked**
- Tier: **Lesser**
- Corrupt variant: **No**
- Spirit Cost: 1× Eldritch + 1× Earthen + 1× Wicked (JSON: `GazeRiteRegistry.GAZE_LESSER_WICKED_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted, radial) | Malum framework + `SpiritRiteEntityEffect` |
| Target Type | `Monster` (mobs hostis vanilla/modded) | `getTargetClass() → Monster.class` |
| Effect Range | Determinado pela potency `v` do rite (Malum padrão radial) | `SpiritRiteEntityEffect` base |
| Target Filter | Nenhum adicional (herda `canApplyEffect` padrão = true) | Não sobrescrito |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser) com espíritos requeridos (1 Eldritch + 1 Earthen + 1 Wicked).
2. Malum resolve rite entity-targeted radial → `findNearbyTargets` padrão.
3. Para cada `Monster` no raio: `applyEffect` chamado.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
if (monster.getHealth() <= 10.0F) {
    monster.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 120, 4));
}

this.createEffect(level, monster, List.of(MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.EARTHEN_SPIRIT, MalumSpiritTypes.WICKED_SPIRIT));
```

- **Efeito primário:** Aplica **Slowness V** (amplifier 4) por **120 ticks (6 segundos)** a **Monsters com HP ≤ 10.0** (5 corações).
- **Condição:** `monster.getHealth() <= 10.0F` — HP atual (não max HP).
- **Efeito vanilla:** `MobEffects.MOVEMENT_SLOWDOWN` = Slowness. Amplifier 4 = nível V (90% redução de velocidade). Duração 120 ticks = 6s.
- **Partículas:** 1 Eldritch + 1 Earthen + 1 Wicked por target.
- **Nenhum dano, cura, modificação de bloco, spawn ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Todas `Monster` no raio radial. |
| Raio/área | Determinado pela potency `v` do rite (Malum padrão radial). |
| Condição HP | `getHealth() <= 10.0F` (HP atual ≤ 5 corações). |
| Status Effect | Slowness V (amplifier 4), 120 ticks (6s). |
| Spirit Cost | 1 Eldritch + 1 Earthen + 1 Wicked (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para Monsters elegíveis no raio (se HP ≤ 10). |
| Fórmula numérica | HP threshold fixo 10.0; Slowness V 6s fixo. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserWickedRiteEffect` extends `SpiritRiteEntityEffect<Monster>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base radial entity-targeted.
- `Monster` — vanilla entity classification (hostis).
- `Entity.getHealth()` — vanilla HP atual.
- `Entity.addEffect(MobEffectInstance)` — vanilla effect application.
- `MobEffects.MOVEMENT_SLOWDOWN` — vanilla Slowness.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `WICKED_SPIRIT`.
- `createEffect(level, entity, List<SpiritLike>)` — partículas por target.

**Registro:** Código em `GazeRiteRegistry.GAZE_LESSER_WICKED_RITE` (ID `gaze_lesser_wicked_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserWickedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Slowness effect salvo no NBT da entidade (vanilla). Partículas client-side.
- **Validade pós-reload:** Monsters recarregam com efeito restante. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser radial (aplica Slowness V 6s a Monsters com HP ≤ 10 em área). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (check HP ≤ 10 → addEffect Slowness V 6s + partículas).
- **Não hooks mutadores homologados:** `addEffect` vanilla; Slowness segue regras vanilla (pode ser curado, milk, beacon). Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não alterar threshold HP (10.0 fixo, HP atual não max).
  - Não alterar amplifier/duração (Slowness V 6s hardcoded).
  - Não afetar entidades não-Monster (ex: Animals, Players).
  - Partículas por target (não apenas centro).
  - Não verificar se já tem Slowness (aplica novo, vanilla gerencia merge).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserWickedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserWickedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com check HP ≤ 10 + addEffect Slowness V 120t + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, threshold HP 10 exato, Slowness V duração, partículas, interação com mobs HP > 10) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.