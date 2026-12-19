# Gaze Lesser Sacred Corrupt Rite — gaze:corrupt_gaze_lesser_sacred_rite

Spirit Rite do Malum (Lesser, família Sacred, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:corrupt_gaze_lesser_sacred_rite`
- Effect Type ID: `gaze:corrupt_gaze_lesser_sacred_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserSacredCorruptedRiteEffect`
- Rite Tags: `RADIAL_EFFECT` (construtor: `super(List.of(SpiritRiteEffectTag.RADIAL_EFFECT))`)
- Family: **Sacred**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- Spirit Cost: 1× Eldritch + 1× Infernal + 1× Sacred (JSON: `GazeRiteRegistry.GAZE_LESSER_CORRUPT_SACRED_RITE`)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted, radial) | Malum framework + `SpiritRiteEntityEffect` |
| Target Type | `Villager` (aldeões vanilla) | `getTargetClass() → Villager.class` |
| Effect Range | Determinado pela potency `v` do rite (Malum `RADIAL_EFFECT` padrão) | `SpiritRiteEntityEffect` base |
| Target Filter | `canApplyEffect`: deve estar vivo | `target.isAlive()` |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (Lesser, corrupt) com espíritos requeridos (1 Eldritch + 1 Infernal + 1 Sacred).
2. Malum resolve rite entity-targeted radial com tag `RADIAL_EFFECT` → `findNearbyTargets` padrão.
3. Para cada `Villager` vivo no raio: `applyEffect` chamado.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
Vec3 pos = target.position();
ZombieVillager zombie = (ZombieVillager)EntityType.ZOMBIE_VILLAGER.create(level);
if (zombie != null) {
    zombie.moveTo(pos.x, pos.y, pos.z, target.getYRot(), target.getXRot());
    zombie.setVillagerData(target.getVillagerData());
    target.discard();
    level.addFreshEntity(zombie);
    this.createEffect(level, target, List.of(MalumSpiritTypes.ELDRITCH_SPIRIT, MalumSpiritTypes.INFERNAL_SPIRIT, MalumSpiritTypes.SACRED_SPIRIT));
}
```

- **Efeito primário:** **Converte Villager → Zombie Villager** instantaneamente (zombificação forçada).
- **Mecânica:** Cria novo `ZombieVillager` na mesma posição/rotação, copia `VillagerData` (profissão, nível, trades), descarta o Villager original, spawna o Zombie Villager.
- **Partículas:** 1 Eldritch + 1 Infernal + 1 Sacred no **Villager original** (posição antes do discard).
- **Condição:** Apenas Villagers vivos (`isAlive()`).
- **Nenhum dano, cura, status effect, modificação de bloco, spawn adicional ou projétil.**

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | `Villager` vivo no raio radial. |
| Raio/área | Determinado pela potency `v` do rite (Malum `RADIAL_EFFECT` padrão). |
| Conversão | Instantânea: Villager → Zombie Villager (mesma pos/rot, VillagerData copiado). |
| Spirit Cost | 1 Eldritch + 1 Infernal + 1 Sacred (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para Villagers vivos no raio. |
| Fórmula numérica | Nenhuma (conversão binária). |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserSacredCorruptedRiteEffect` extends `SpiritRiteEntityEffect<Villager>`.

**Contratos Malum/Vanilla consumidos:**
- `SpiritRiteEntityEffect<T>` — base radial entity-targeted.
- `SpiritRiteEffectTag.RADIAL_EFFECT` — tag para busca radial.
- `Villager`, `ZombieVillager` — vanilla entities.
- `Villager.isAlive()`, `getVillagerData()`, `getYRot()`, `getXRot()` — vanilla getters.
- `EntityType.ZOMBIE_VILLAGER.create(Level)` — vanilla entity factory.
- `Entity.moveTo(double, double, double, float, float)` — vanilla positioning.
- `ZombieVillager.setVillagerData(VillagerData)` — vanilla data copy (profissão, trades).
- `Entity.discard()` — vanilla removal.
- `ServerLevel.addFreshEntity(Entity)` — vanilla spawn.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `INFERNAL_SPIRIT`, `SACRED_SPIRIT`.
- `createEffect(level, entity, List<SpiritLike>)` — partículas no target original.

**Registro:** Código em `GazeRiteRegistry.GAZE_LESSER_CORRUPT_SACRED_RITE` (ID `corrupt_gaze_lesser_sacred_rite`).

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserSacredCorruptedRiteEffect`.
- **Estado:** Stateless (singleton).
- **Persistência:** Zombie Villager spawnado persiste no chunk (entidade com NBT completo). Villager original removido. Partículas client-side.
- **Validade pós-reload:** Zombie Villager recarrega com VillagerData. Pode ser curado normalmente (virava Villager novamente). Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum Lesser corrupt radial (zombificação forçada de Villagers em área). Não cria proc, Mastery, perk próprio.
- **Pontos de leitura:** `applyEffect` (create ZombieVillager + copy data + discard + spawn + partículas); `canApplyEffect` (isAlive).
- **Não hooks mutadores homologados:** `EntityType.create`, `setVillagerData`, `discard`, `addFreshEntity` vanilla; zombificação segue regras vanilla (pode ser curada depois). Não há API para interceptar.
- **Dependências:** Requer Malum (obrigatório).
- **NO_MUTATION / fail-closed:**
  - Não converter outras entidades (apenas `Villager` exato).
  - Não remover copy de `VillagerData` (mantém profissão/trades).
  - Não adicionar efeitos de status (ex: weakness, nausea) — vanilla não adiciona ao zombificar.
  - Partículas no Villager original (não no Zombie spawnado).
  - Não verificar se já é Zombie Villager (filtro de classe já garante).

## 8. Validação e pendências

- **Comandos de verificação:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserSacredCorruptedRiteEffect`
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserSacredCorruptedRiteEffect`
- **Evidência:** Bytecode auditado integralmente (applyEffect com create ZombieVillager + copy data + discard + spawn + partículas confirmados); SHA-256 JAR recalculado.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de raio, zombificação instantânea, VillagerData preservado, trades mantidos, partículas, interação com cura posterior) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.