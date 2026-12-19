# Gaze Lesser Wicked Corrupt Rite — gaze:corrupt_gaze_lesser_wicked_rite

Spirit Rite do Malum (Lesser, família Wicked, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:corrupt_gaze_lesser_wicked_rite`
- Effect Type ID: `gaze:corrupt_gaze_lesser_wicked_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserWickedCorruptedRiteEffect`
- Rite Tags: (nenhum — construtor vazio `super(new SpiritRiteEffectTag[0])`)
- Family: **Wicked**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- Spirit Cost: 1× Eldritch + 1× Earthen + 1× Wicked (JSON: `GazeRiteRegistry.GAZE_LESSER_CORRUPT_WICKED_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted, radial) | Malum framework + `SpiritRiteEntityEffect` |
| Target Type | `ServerPlayer` (apenas jogadores servidor) | `getTargetClass() → ServerPlayer.class` |
| Effect Range | Determinado pela potency `v` do rite (Malum padrão radial) | `SpiritRiteEntityEffect` base |
| Target Filter | Nenhum adicional (herda `canApplyEffect` padrão = true) | Não sobrescrito |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser, corrupt) com espíritos requeridos (1 Eldritch + 1 Earthen + 1 Wicked).
2. Malum resolve rite entity-targeted radial → `findNearbyTargets` padrão (ServerPlayers no raio).
3. Para cada `ServerPlayer` no raio: `applyEffect` chamado.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
serverPlayer.getFoodData().eat(-2, 0.0F);
this.createEffect(serverLevel, serverPlayer, List.of(MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.EARTHEN_SPIRIT, MalumSpiritTypes.WICKED_SPIRIT));
```

- **Efeito primário:** **Drena 2 pontos de fome (1 drumstick)** de cada `ServerPlayer` no raio.
- **Mecânica vanilla:** `FoodData.eat(int foodLevel, float saturation)` com valor **negativo** (`-2`) — reduz `foodLevel` em 2 (mínimo 0). Saturation `0.0F` não adiciona saturação.
- **Efeito colateral:** Se fome chegar a 0, jogador começa a tomar dano de fome (vanilla).
- **Partículas:** 1 Eldritch + 1 Earthen + 1 Wicked por target.
- **Nenhum dano direto, cura, status effect, modificação de bloco, spawn ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Todos `ServerPlayer` no raio radial. |
| Raio/área | Determinado pela potency `v` do rite (Malum padrão radial). |
| Dreno de fome | `eat(-2, 0.0F)` = -2 food level (1 drumstick), sem saturação. |
| Spirit Cost | 1 Eldritch + 1 Earthen + 1 Wicked (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para todos ServerPlayers no raio. |
| Fórmula numérica | Fome drenada fixa -2. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserWickedCorruptedRiteEffect` extends `SpiritRiteEntityEffect<ServerPlayer>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base radial entity-targeted.
- `ServerPlayer` — vanilla server-side player entity.
- `Player.getFoodData()` → `FoodData` — vanilla hunger system.
- `FoodData.eat(int, float)` — vanilla: valor negativo drena fome (clamp 0).
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `WICKED_SPIRIT`.
- `createEffect(level, entity, List<SpiritLike>)` — partículas por target.

**Registro:** Código em `GazeRiteRegistry.GAZE_LESSER_CORRUPT_WICKED_RITE` (ID `corrupt_gaze_lesser_wicked_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserWickedCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Food level alterado persiste no NBT do player (vanilla). Partículas client-side.
- **Validade pós-reload:** Players recarregam com fome drenada. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser corrupt radial (drena 2 fome de ServerPlayers em área). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (getFoodData().eat(-2, 0.0F) + partículas).
- **Não hooks mutadores homologados:** `FoodData.eat` vanilla; fome segue regras vanilla (exhaustion, starvation damage). Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não alterar valor dreno (-2 fixo).
  - Não afetar `ClientPlayer` ou outras entidades (alvo é `ServerPlayer` exato).
  - Não adicionar exaustão/saturation (código usa 0.0F).
  - Partículas por target (não apenas centro).
  - Não verificar fome atual (pode drenar abaixo de 0 → clamp vanilla 0).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserWickedCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserWickedCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com eat(-2, 0.0F) + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, dreno fome real, ServerPlayer vs ClientPlayer, partículas, interação com starvation damage) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.