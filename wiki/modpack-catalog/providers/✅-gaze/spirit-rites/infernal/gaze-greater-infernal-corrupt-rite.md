# Gaze Greater Infernal Corrupt Rite — gaze:corrupt_gaze_greater_infernal_rite

Spirit Rite do Malum (Greater, família Infernal, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:corrupt_gaze_greater_infernal_rite`
- Effect Type ID: `gaze:corrupt_gaze_greater_infernal_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterInfernalCorruptedRiteEffect`
- Rite Tags: (nenhum — construtor vazio `super(new SpiritRiteEffectTag[0])`)
- Family: **Infernal**
- Tier: **Greater**
- Corrupt variant: **Yes**
- Spirit Cost: 2× Eldritch + 1× Sacred + 1× Infernal (JSON: `GazeRiteRegistry.GAZE_GREATER_INFERNAL_CORRUPT_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted, radial) | Malum framework + `SpiritRiteEntityEffect` |
| Target Type | `Monster` (mobs hostis vanilla/modded) | `getTargetClass() → Monster.class` |
| Effect Range | Determinado pela potency `v` do rite (Malum padrão radial) | `SpiritRiteEntityEffect` base |
| Target Filter | Nenhum adicional (herda `canApplyEffect` padrão = true) | Não sobrescrito |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Greater, corrupt) com espíritos requeridos (2 Eldritch + 1 Sacred + 1 Infernal).
2. Malum resolve rite entity-targeted radial → `findNearbyTargets` padrão.
3. Para cada `Monster` no raio: `applyEffect` chamado.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
if (monster.getType().toString().toLowerCase().contains("hoglin") || monster.getType().toString().toLowerCase().contains("piglin")) {
    monster.addTag("gaze.prevent_zombify");
}

this.createEffect(
    level,
    monster,
    List.of(MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.SACRED_SPIRIT, MalumSpiritTypes.INFERNAL_SPIRIT)
);
```

- **Efeito primário:** Adiciona tag NBT `"gaze.prevent_zombify"` a **Hoglins e Piglins** (qualquer variante cujo `getType().toString()` contenha "hoglin" ou "piglin" case-insensitive). Esta tag previne zombificação (compatível com lógica vanilla de Piglins/Hoglins no Overworld).
- **Partículas:** 2 Eldritch + 1 Sacred + 1 Infernal por target.
- **Nenhum dano, cura, status effect, modificação de bloco, spawn ou projétil.**
- **Aplica a TODOS Monsters no raio** (zombies, skeletons, creepers, etc.), mas a tag só é adicionada em Hoglins/Piglins.

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Todas `Monster` no raio radial. |
| Raio/área | Determinado pela potency `v` do rite (Malum padrão radial). |
| Tag adicionada | `"gaze.prevent_zombify"` (string NBT) — apenas se `getType().toString().toLowerCase().contains("hoglin" || "piglin")`. |
| Spirit Cost | 2 Eldritch + 1 Sacred + 1 Infernal (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para todos Monsters no raio; tag condicional. |
| Fórmula numérica | Nenhuma (tag binária). |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterInfernalCorruptedRiteEffect` extends `SpiritRiteEntityEffect<Monster>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base radial entity-targeted.
- `Monster` — vanilla entity classification (hostis).
- `EntityType.getType().toString()` — identificador do tipo (ex: `minecraft:hoglin`, `minecraft:piglin`, `minecraft:zoglin`).
- `Entity.addTag(String)` — vanilla NBT tag (persiste no NBT da entidade).
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `SACRED_SPIRIT`, `INFERNAL_SPIRIT`.
- `createEffect(level, entity, List<SpiritLike>)` — partículas por target.

**Registro:** Código em `GazeRiteRegistry.GAZE_GREATER_INFERNAL_CORRUPT_RITE` (ID `corrupt_gaze_greater_infernal_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterInfernalCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Tag `"gaze.prevent_zombify"` salva no NBT da entidade (vanilla). Partículas client-side.
- **Validade pós-reload:** Entidades recarregam com tags. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum radial corrupt (adiciona tag prevent_zombify a Hoglins/Piglins em área). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (check tipo via string → addTag → partículas).
- **Não hooks mutadores homologados:** `addTag` vanilla NBT; não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não alterar check de string (case-insensitive, substring) — afeta variantes modded que contenham "hoglin"/"piglin".
  - Não assumir que previne conversão de Zoglin (já é zumbi).
  - Não injetar lógica de cura/dano/fogo.
  - Partículas por target (não apenas centro).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterInfernalCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterInfernalCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com check string + addTag + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, tag NBT real, Hoglins/Piglins variantes modded, partículas, interação com zombificação vanilla) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.