# Gaze Lesser Earthen Corrupt Rite — gaze:gaze_lesser_earthen_corrupt_rite

Spirit Rite do Malum (Lesser, família Earthen, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRitePotionEffect`)
- Rite Type ID: `gaze:gaze_lesser_earthen_corrupt_rite`
- Effect Type ID: `gaze:gaze_lesser_earthen_corrupt_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserEarthenCorruptedRiteEffect`
- Rite Tags: (herda de `SpiritRitePotionEffect`; construtor chama `super(MobEffects.LUCK, new SpiritHolder[]{MalumSpiritTypes.EARTHEN_SPIRIT})`)
- Family: **Earthen**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- Spirit Cost: 1× Eldritch + 2× Earthen (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted, potion effect) | Malum framework + `SpiritRitePotionEffect` |
| Target Type | `LivingEntity` (todas entidades vivas no raio) | `getTargetClass() → LivingEntity.class` |
| Effect Range | Determinado pelo Malum para `SpiritRitePotionEffect` (radial padrão) | `SpiritRitePotionEffect` base |
| Effect | Aplica `MobEffects.LUCK` (vanilla Luck) | Construtor: `super(MobEffects.LUCK, ...)` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser, corrupt) com espíritos requeridos (1 Eldritch + 2 Earthen).
2. Malum resolve rite potion effect radial → `findNearbyTargets` padrão.
3. Para cada `LivingEntity` no raio: `applyEffect` chamado.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
entity.addEffect(new MobEffectInstance(MobEffects.LUCK, 600, 0));
this.createEffect(level, entity,
    List.of(MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.AERIAL_SPIRIT,
            MalumSpiritTypes.EARTHEN_SPIRIT));
```

- **Efeito primário:** Aplica **Luck (Sorte) vanilla** — `MobEffectInstance(MobEffects.LUCK, 600, 0)` = 600 ticks (30 segundos), amplifier 0.
- **Partículas:** `createEffect` emite 1 Eldritch + 1 Aerial + 1 Earthen por target.
- **Nenhum dano, cura, modificação de bloco, spawn, projétil ou outro status effect.**
- **Herança `SpiritRitePotionEffect`:** A classe base já implementa lógica radial de área e targeting; o addon apenas define o effect type (LUCK) e spirit holder (EARTHEN_SPIRIT) no construtor.

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Todas `LivingEntity` no raio radial do rite. |
| Raio/área | Determinado pela potency `v` do rite (Malum `SpiritRitePotionEffect` padrão). |
| Status Effect | `MobEffects.LUCK` (vanilla), 600 ticks (30s), amplifier 0. |
| Spirit Cost | 1 Eldritch + 2 Earthen (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para todas entidades vivas no raio. |
| Fórmula numérica | Duração = 600 ticks (constante); amplifier = 0 (constante). |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserEarthenCorruptedRiteEffect` extends `SpiritRitePotionEffect<LivingEntity>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRitePotionEffect<T>` — base Malum para rites que aplicam potion effect em área.
- `SpiritHolder` — Malum spirit type holder (construtor: `new SpiritHolder[]{MalumSpiritTypes.EARTHEN_SPIRIT}`).
- `MobEffects.LUCK` — vanilla Luck effect (aumenta qualidade de loot, chance de treasure fishing, etc.).
- `MobEffectInstance` — vanilla effect container.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT`, `EARTHEN_SPIRIT` (partículas).
- `createEffect(level, entity, List<SpiritLike>)` — partículas por target.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_lesser_earthen_corrupt_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserEarthenCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Status effect `LUCK` salvo no NBT da entidade (vanilla). Partículas client-side.
- **Validade pós-reload:** Entidades recarregam com effects. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser corrupt potion-based (aplica Luck vanilla em área). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (addEffect LUCK 30s + partículas).
- **Não hooks mutadores homologados:** `entity.addEffect` vanilla; Luck effect segue regras vanilla (loot tables, fishing). Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório — `SpiritRitePotionEffect`, `SpiritHolder`).
- **NO_MUTATION / fail-closed:** Não alterar duração (600 ticks) ou amplifier (0); não adicionar outros effects; não remover radial targeting herdado; Luck vanilla afeta loot/fishing — não presumir outros efeitos.

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserEarthenCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserEarthenCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (construtor com LUCK/EARTHEN, applyEffect com addEffect 600/0 + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, Luck effect real, duração 30s, partículas, interação loot/fishing) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.