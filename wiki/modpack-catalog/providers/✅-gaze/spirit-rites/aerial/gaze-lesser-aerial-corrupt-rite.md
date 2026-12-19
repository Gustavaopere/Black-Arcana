# Gaze Lesser Aerial Corrupt Rite — gaze:gaze_lesser_aerial_corrupt_rite

Spirit Rite do Malum (Lesser, família Aerial, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:gaze_lesser_aerial_corrupt_rite`
- Effect Type ID: `gaze:gaze_lesser_aerial_corrupt_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAerialCorruptRiteEffect`
- Rite Tags: `RADIAL_EFFECT` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.RADIAL_EFFECT})`)
- Family: **Aerial**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- Spirit Cost: 1× Eldritch + 2× Aerial (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (player-performed rite) | Malum framework |
| Target Type | `LivingEntity` (todas entidades vivas no raio) | `getTargetClass() → LivingEntity.class` |
| Effect Range | Determinado pela potência do rite (`v` parameter), raio = `(int)v - 1` | `SpiritRiteEntityEffect` radial + override `findNearbyTargets` |
| Target Filter | Nenhum filtro adicional | `canApplyEffect` não sobrescrito |

**Fluxo de ativação:**
1. Player realiza Spirit Rite com espíritos requeridos (1 Eldritch + 2 Aerial).
2. Malum resolve rite radial → `findNearbyTargets` customizado.
3. Para cada `LivingEntity` no raio: aplica knockback **para dentro** do centro (atração).
4. `applyEffect` chamado para cada target → emite partículas de espírito.

## 3. Efeitos e resultado

**`findNearbyTargets` (bytecode):**
```java
List<LivingEntity> targets = super.findNearbyTargets(level, source);
Vec3 sourceVec = Vec3.atCenterOf(source);
for (LivingEntity entity : targets) {
    Vec3 direction = sourceVec.subtract(entity.position()).normalize().scale(0.5);
    entity.setDeltaMovement(entity.getDeltaMovement().subtract(direction));
    entity.hurtMarked = true;
}
return targets;
```

**`applyEffect` (bytecode):**
```java
this.createEffect(level, entity,
    new SpiritLike[]{MalumSpiritTypes.ELDRITCH_SPIRIT,
                    MalumSpiritTypes.AERIAL_SPIRIT,
                    MalumSpiritTypes.AERIAL_SPIRIT});
```

- **Efeito primário (knockback):** Cada entidade viva no raio recebe impulso **para dentro** do centro do rite: vetor normalizado do centro para a entidade × 0.5 blocks/tick **subtraído** do `deltaMovement` (atração). `hurtMarked = true`.
- **Partículas:** `createEffect` emite partículas de espírito (1 Eldritch + 2 Aerial) na posição de cada target.
- **Nenhum dano direto, cura, status effect, modificação de bloco, spawn ou projétil.**
- **Raio:** `(int)v - 1` onde `v` = potency do rite.
- **Diferença chave vs versão não-corrupt:** Knockback é **atração** (subtract) vs **repulsão** (add) no non-corrupt.

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Todas `LivingEntity` no raio (jogadores, mobs passivos, mobs hostis). |
| Raio/área | Cilindro/esfera de raio `(int)v - 1` centrado no source do rite. |
| Knockback | Vetor radial para **dentro** (atração), magnitude 0.5 blocks/tick subtraído do velocity. |
| Duração | Instantâneo (impulso único); `hurtMarked` dura 1 tick (visual). |
| Spirit Cost | 1 Eldritch + 2 Aerial (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para todas entidades no raio. |
| Fórmula numérica | Raio = `(int)potency - 1`; knockback = `-normalize(center→entity) * 0.5`. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeLesserAerialCorruptRiteEffect` extends `SpiritRiteEntityEffect<LivingEntity>`.

**Contratos Malum consumidos:**
- `SpiritRiteEntityEffect<T>` — base para rites entity-targeted radiais.
- `SpiritRiteEffectTag.RADIAL_EFFECT` — tag indicando efeito radial/área.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT`.
- `Vec3`, `BlockPos` — vanilla math/position.
- `createEffect(level, entity, SpiritLike...)` — partículas por target.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_lesser_aerial_corrupt_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeLesserAerialCorruptRiteEffect`.
- **Estado:** Stateless (singleton). Nenhum campo de instância.
- **Persistência:** `deltaMovement` das entidades alterado em runtime; persiste no NBT da entidade se salva. Partículas client-side. Nenhum `SavedData` próprio.
- **Validade pós-reload:** Entidades recarregam com velocity modificada. Rite JSON recarregado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum radial (entity effect em área com knockback radial para **dentro**/atração). Não cria proc, Mastery, perk ou recurso próprio.
- **Pontos de leitura observáveis:** `findNearbyTargets` (modifica `deltaMovement` por subtração + `hurtMarked`), `applyEffect` (partículas por target).
- **Não são hooks mutadores homologados:** Modificação de `deltaMovement` e `hurtMarked` em entidades vanilla é efeito colateral; não há API para consultar/reverter.
- **Dependências:** Requer Malum (obrigatório). Sem Malum, classe não carrega.
- **NO_MUTATION / fail-closed:** Não presumir direção do knockback (sempre para **dentro** do centro no corrupt); não injetar dano adicional; não assumir que apenas mobs hostis são afetados.

## 8. Validação e pendências

- **Comandos de verificação reproduzíveis:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeLesserAerialCorruptRiteEffect` → confirma classe.
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeLesserAerialCorruptRiteEffect` → confirma `findNearbyTargets` (subtract), `applyEffect`, partículas.
- **Evidência:** bytecode auditado; SHA-256 do JAR recalculado; JSON do rite conferido.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de rite com mobs/jogadores, atração real, partículas) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada — estado `CONDITIONAL` mantido.