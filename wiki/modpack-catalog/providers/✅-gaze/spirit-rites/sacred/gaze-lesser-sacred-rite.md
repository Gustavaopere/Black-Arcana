# Gaze Lesser Sacred Rite — gaze:gaze_lesser_sacred_rite

Spirit Rite do Malum (Lesser, família Sacred, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:gaze_lesser_sacred_rite`
- Effect Type ID: `gaze:gaze_lesser_sacred_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserSacredRiteEffect`
- Rite Tags: `RADIAL_EFFECT` (construtor: `super(List.of(SpiritRiteEffectTag.RADIAL_EFFECT))`)
- Family: **Sacred**
- Tier: **Lesser**
- Corrupt variant: **No**
- Spirit Cost: 1× Eldritch + 1× Infernal + 1× Sacred (JSON: `GazeRiteRegistry.GAZE_LESSER_SACRED_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted, radial) | Malum framework + `SpiritRiteEntityEffect` |
| Target Type | `ZombieVillager` (apenas zumbis aldeões) | `getTargetClass() → ZombieVillager.class` |
| Effect Range | Determinado pela potency `v` do rite (Malum `RADIAL_EFFECT` padrão) | `SpiritRiteEntityEffect` base |
| Target Filter | `canApplyEffect`: deve estar vivo E não estar convertendo | `target.isAlive() && !target.isConverting()` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser) com espíritos requeridos (1 Eldritch + 1 Infernal + 1 Sacred).
2. Malum resolve rite entity-targeted radial com tag `RADIAL_EFFECT` → `findNearbyTargets` padrão.
3. Para cada `ZombieVillager` no raio que passar no filtro: `applyEffect` chamado.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
int conversionTime = level.getRandom().nextInt(2401) + 3600;  // 3600–6000 ticks (3–5 min)
CompoundTag tag = new CompoundTag();
tag.putInt("ConversionTime", conversionTime);
target.readAdditionalSaveData(tag);
this.createEffect(level, target, List.of(MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.INFERNAL_SPIRIT, MalumSpiritTypes.SACRED_SPIRIT));
```

- **Efeito primário:** **Inicia cura de Zombie Villager** — define `ConversionTime` NBT para valor aleatório entre 3600 e 6000 ticks (3–5 minutos vanilla). O Zombie Villager começa o processo de conversão para Villager (conforme vanilla `ZombieVillager.convertToVillager`).
- **Mecânica vanilla:** `readAdditionalSaveData` com `ConversionTime` > 0 dispara a contagem regressiva de cura; ao chegar a 0, vira Villager (mantendo profissão/dados via `getVillagerData()`).
- **Partículas:** 1 Eldritch + 1 Infernal + 1 Sacred por target.
- **Condição:** Apenas Zombie Villagers vivos que **não** estejam já convertendo (`!isConverting()`).
- **Nenhum dano, cura de HP, status effect, modificação de bloco, spawn ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | `ZombieVillager` vivo e não-convertendo no raio radial. |
| Raio/área | Determinado pela potency `v` do rite (Malum `RADIAL_EFFECT` padrão). |
| Conversão | `ConversionTime` = `random.nextInt(2401) + 3600` ticks (3600–6000 = 3–5 min). |
| Spirit Cost | 1 Eldritch + 1 Infernal + 1 Sacred (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para Zombie Villagers elegíveis no raio. |
| Fórmula numérica | `ConversionTime ∈ [3600, 6000]` ticks uniforme. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserSacredRiteEffect` extends `SpiritRiteEntityEffect<ZombieVillager>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base radial entity-targeted.
- `SpiritRiteEffectTag.RADIAL_EFFECT` — tag para busca radial.
- `ZombieVillager` — vanilla entity (curável).
- `ZombieVillager.isAlive()`, `isConverting()` — vanilla state checks.
- `CompoundTag`, `readAdditionalSaveData` — vanilla NBT deserialization para iniciar conversão.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `INFERNAL_SPIRIT`, `SACRED_SPIRIT`.
- `createEffect(level, entity, List<SpiritLike>)` — partículas por target.

**Registro:** Código em `GazeRiteRegistry.GAZE_LESSER_SACRED_RITE` (ID `gaze_lesser_sacred_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserSacredRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** `ConversionTime` NBT salvo na entidade (vanilla). Processo de cura continua após reload. Partículas client-side.
- **Validade pós-reload:** Zombie Villagers recarregam com `ConversionTime` restante. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser radial (inicia cura vanilla de Zombie Villagers em área). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (random ConversionTime 3–5 min + partículas); `canApplyEffect` (vivo + não convertendo).
- **Não hooks mutadores homologados:** `readAdditionalSaveData` vanilla NBT; conversão segue regras vanilla (proximidade de player, blocks, etc.). Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não alterar range de `ConversionTime` (3600–6000 vanilla).
  - Não curar instantaneamente (o rite apenas inicia o processo vanilla).
  - Não afetar outros tipos de zumbi (apenas `ZombieVillager` exato).
  - Não remover filtro `!isConverting()` (evita resetar conversão em andamento).
  - Partículas por target (não apenas centro).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserSacredRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserSacredRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com ConversionTime random + readAdditionalSaveData + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, tempo conversão real, filtro isConverting, partículas, interação com mechanics vanilla de cura) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.