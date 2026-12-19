# Gaze Lesser Aqueous Rite — gaze:gaze_lesser_aqueous_rite

Spirit Rite do Malum (Lesser, família Aqueous, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:gaze_lesser_aqueous_rite`
- Effect Type ID: `gaze:gaze_lesser_aqueous_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAqueousRiteEffect`
- Rite Tags: `LESSER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.LESSER_RITE})`)
- Family: **Aqueous**
- Tier: **Lesser**
- Corrupt variant: **No**
- Spirit Cost: 1× Eldritch + 2× Aqueous (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based, Lesser) | Malum framework |
| Entry Point | `triggerRiteEffect(ServerLevel, BlockPos, SpiritArcanaType, RiteParameters)` | Override em `SpiritRiteBlockEffect` |
| Block Target | `TotemBaseBlock` (para partículas no `applyEffect`) | `applyEffect` verifica `blockState.getBlock() instanceof TotemBaseBlock` |
| Effect Range | Ponto único (posição do rite/totem) | Não há iteração de área |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser) com espíritos requeridos (1 Eldritch + 2 Aqueous).
2. Malum chama `triggerRiteEffect(level, pos, definingSpirit, parameters)`.
3. **Toggle de chuva:** Se NÃO estiver chovendo/trovejando → define chuva por 6000 ticks (5 min); SE estiver chovendo/trovejando → limpa o tempo (para chuva).
4. Retorna `false` (não executa lógica adicional de `applyEffect` padrão do Malum? — bytecode retorna `false`).
5. Malum também chama `applyEffect` → emite partículas se o bloco for `TotemBaseBlock`.

## 3. Efeitos e resultado

**`triggerRiteEffect` (bytecode):**
```java
if (!level.isRaining() && !level.isThundering()) {
    level.setWeatherParameters(0, 6000, true, false);  // Inicia chuva por 6000 ticks (5 min)
} else {
    level.setWeatherParameters(0, 0, false, false);    // Para chuva/trova
}
return false;
```

**`applyEffect` (bytecode):**
```java
if (blockState.getBlock() instanceof TotemBaseBlock base) {
    this.createEffect(level, pos,
        List.of(MalumSpiritTypes.ELDRITCH_SPIRIT,
                MalumSpiritTypes.AERIAL_SPIRIT,
                MalumSpiritTypes.AQUEOUS_SPIRIT));
}
```

- **Efeito primário:** **Toggle de clima** — se tempo limpo, inicia chuva por 5 minutos (6000 ticks); se já chovendo/trovejando, para a chuva.
- **Partículas condicionais:** Apenas se o rite for realizado em um `TotemBaseBlock` (totem do Malum), emite partículas (1 Eldritch + 1 Aerial + 1 Aqueous) na posição do bloco.
- **Nenhum dano, cura, status effect, spawn, projétil ou modificação de bloco (exceto clima global).**
- **Retorno `false`:** Indica ao Malum que o rite não deve prosseguir com lógica padrão adicional (se houver).

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Clima global do nível (`ServerLevel`); partículas no bloco do rite (se TotemBaseBlock). |
| Raio/área | Global (clima do nível); ponto único (partículas). |
| Clima | `setWeatherParameters(0, 6000, true, false)` → chuva 5 min; `setWeatherParameters(0, 0, false, false)` → limpar. |
| Spirit Cost | 1 Eldritch + 2 Aqueous (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% (determinístico). |
| Fórmula numérica | Duração chuva = 6000 ticks (constante). |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserAqueousRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteBlockEffect` — base para rites block-based.
- `SpiritRiteEffectTag.LESSER_RITE` — tag de classificação.
- `SpiritRiteEffect.RiteParameters` — parâmetros do rite (não usado no corpo).
- `SpiritArcanaType` — tipo de espírito definidor (não usado no corpo).
- `TotemBaseBlock` — verificação de tipo de bloco para partículas.
- `ServerLevel.setWeatherParameters(int, int, boolean, boolean)` — vanilla weather control (clearWeatherDuration, rainDuration, thundering, raining).
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT`, `AQUEOUS_SPIRIT`.
- `createEffect(level, BlockPos, List<SpiritLike>)` — partículas no bloco.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_lesser_aqueous_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserAqueousRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Clima do nível salvo no `level.dat` (vanilla); partículas client-side. Nenhum `SavedData` próprio.
- **Validade pós-reload:** Clima persiste; rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser block-based (toggle de chuva global + partículas condicionais a totem). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `triggerRiteEffect` (toggle chuva via `setWeatherParameters`), `applyEffect` (partículas se TotemBaseBlock).
- **Não hooks mutadores:** Modificação de clima via API vanilla é efeito colateral padrão; não há API para reverter/interceptar.
- **Dependências:** Requer Malum (obrigatório — `SpiritRiteBlockEffect`, `TotemBaseBlock`, `MalumSpiritTypes`).
- **NO_MUTATION / fail-closed:** Não alterar duração fixa (6000 ticks); não remover lógica de toggle (se chove para, se não chove inicia); não assumir que partículas sempre aparecem (depende do bloco); não injetar lógica extra no clima.

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserAqueousRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserAqueousRiteEffect`
- **Evidência:** Bytecode auditado integralmente (triggerRiteEffect, applyEffect confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de toggle chuva/limpar, partículas em totem vs não-totem, duração 5 min, cooldown) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.