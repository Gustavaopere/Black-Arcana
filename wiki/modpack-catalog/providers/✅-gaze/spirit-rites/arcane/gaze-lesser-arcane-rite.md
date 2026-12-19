# Gaze Lesser Arcane Rite — gaze:gaze_lesser_arcane_rite

Spirit Rite do Malum (Lesser, família Arcane, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:gaze_lesser_arcane_rite`
- Effect Type ID: `gaze:gaze_lesser_arcane_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserArcaneRiteEffect`
- Rite Tags: `AURA` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.AURA})`)
- Family: **Arcane**
- Tier: **Lesser**
- Corrupt variant: **No** (família Arcane não tem variants corrupt)
- Spirit Cost: 1× Eldritch + 2× Arcane (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted, AURA) | Malum framework |
| Target Type | `ServerPlayer` (apenas jogadores servidor) | `getTargetClass() → ServerPlayer.class` |
| Target Filter | Nenhum (herda `canApplyEffect` padrão = true) | Não sobrescrito |
| Effect Range | Determinado pelo Malum para rites AURA (geralmente jogador que realiza) | `SpiritRiteEntityEffect` com tag AURA |

**Fluxo de ativação:**
1. Player realiza Spirit Rite com espíritos requeridos (1 Eldritch + 2 Arcane).
2. Malum resolve rite AURA → targeta o jogador (ServerPlayer).
3. `applyEffect(level, target)` chamado diretamente.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
SoulWardData data = (SoulWardData)target.getData(MalumAttachmentTypes.SOUL_WARD);
data.recoverSoulWard(target, 3.0);
this.createEffect(level, target,
    new SpiritLike[]{
        MalumSpiritTypes.ARCANE_SPIRIT,
        MalumSpiritTypes.ARCANE_SPIRIT,
        MalumSpiritTypes.ELDRITCH_SPIRIT
    });
```

- **Efeito primário:** Recupera **3.0 de Soul Ward** do jogador — `SoulWardData.recoverSoulWard(target, 3.0)`. Soul Ward é o sistema de "shield" espiritual do Malum (attachment `MalumAttachmentTypes.SOUL_WARD`).
- **Partículas:** `createEffect` emite 2 Arcane + 1 Eldritch no jogador.
- **Nenhum dano, cura de HP, status effect vanilla, modificação de bloco, spawn ou projétil.**
- **Apenas afeta Soul Ward** (não HP, não hunger, não XP).

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | `ServerPlayer` que realiza o rite (AURA targeta o performer). |
| Raio/área | Single target (o jogador). |
| Soul Ward Recovery | `3.0` (float, constante hardcoded). |
| Spirit Cost | 1 Eldritch + 2 Arcane (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% (determinístico). |
| Fórmula numérica | `recoverSoulWard(target, 3.0)` — valor fixo. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserArcaneRiteEffect` extends `SpiritRiteEntityEffect<ServerPlayer>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base entity-targeted.
- `SpiritRiteEffectTag.AURA` — tag indicando aura/buff no performer.
- `SoulWardData` — Malum attachment data para Soul Ward (shield espiritual).
- `MalumAttachmentTypes.SOUL_WARD` — attachment type key.
- `ServerPlayer.getData(AttachmentType)` — vanilla attachment API.
- `MalumSpiritTypes` — `ARCANE_SPIRIT`, `ELDRITCH_SPIRIT`.
- `createEffect(level, entity, SpiritLike[])` — partículas.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_lesser_arcane_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserArcaneRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** `SoulWardData` é attachment do jogador — persiste no NBT do jogador (Malum salva). Partículas client-side.
- **Validade pós-reload:** Attachment recarregado com jogador; rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser AURA (recupera Soul Ward do performer). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (recoverSoulWard 3.0 + partículas Arcane/Eldritch).
- **Não hooks mutadores homologados:** `recoverSoulWard` é API do Malum para modificar attachment; não há API para interceptar/cancelar.
- **Dependências:** Requer Malum (obrigatório — `SoulWardData`, `MalumAttachmentTypes`, `SpiritRiteEntityEffect`, `AURA` tag).
- **NO_MUTATION / fail-closed:** Não alterar valor fixo 3.0; não assumir que afeta HP/hunger; não injetar lógica extra (overheal, cap, etc.); Soul Ward tem cap próprio no Malum.

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserArcaneRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserArcaneRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com recoverSoulWard 3.0 + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de recuperação Soul Ward, partículas, cap Malum, cooldown) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.