# Gaze Greater Aerial Corrupt Rite — gaze:gaze_greater_aerial_corrupt_rite

Spirit Rite do Malum (Greater, família Aerial, corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteBlockEffect`)
- Rite Type ID: `gaze:gaze_greater_aerial_corrupt_rite`
- Effect Type ID: `gaze:gaze_greater_aerial_corrupt_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAerialCorruptedRiteEffect`
- Rite Tags: `GREATER_RITE` (construtor: `super(new SpiritRiteEffectTag[]{SpiritRiteEffectTag.GREATER_RITE})`)
- Family: **Aerial**
- Tier: **Greater**
- Corrupt variant: **Yes**
- Spirit Cost: 2× Eldritch + 1× Earthen + 1× Aerial (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (block-based rite) | Malum framework |
| Target Type | `FallingBlockEntity` (entidades de bloco caindo na área) | `level.getEntitiesOfClass(FallingBlockEntity.class, area)` |
| Effect Range | Esfera centrada no ativador: raio = `v` (potency) | `AABB(activator).inflate(v)` |
| Block Filter | Apenas `FallingBlockEntity` vivas | `e -> e.isAlive()` (implícito no getEntitiesOfClass) |

**Fluxo de ativação:**
1. Player realiza Spirit Rite (block-based) com espíritos requeridos.
2. Malum instancia `GazeGreaterAerialCorruptedRiteEffect` → `applyEffect(ServerLevel, BlockRiteEffectActivatorEntity, BlockState, BlockPos, float v)`.
3. Calcula `area = AABB(activator.getX(), activator.getY(), activator.getZ()).inflate(v)`.
4. Busca todas `FallingBlockEntity` na área.
5. Para cada entidade válida: adiciona o `deltaMovement` do ativador à entidade; define `hasImpulse = true`.
6. Emite partículas de espírito no bloco do ativador.

## 3. Efeitos e resultado

**`applyEffect` (bytecode):**
```java
double x = activator.getX();
double y = activator.getY();
double z = activator.getZ();
AABB area = new AABB(x - v, y - v, z - v, x + v, y + v, z + v);

for (FallingBlockEntity block : level.getEntitiesOfClass(FallingBlockEntity.class, area)) {
    block.setDeltaMovement(block.getDeltaMovement().add(activator.getDeltaMovement()));
    block.hasImpulse = true;
}

this.createEffect(
    level,
    MalumParticleEffectTypes.BLOCK_FALL_RITE_EFFECT,
    activator.blockPosition(),
    List.of(MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.EARTHEN_SPIRIT,
            MalumSpiritTypes.AERIAL_SPIRIT)
);
```

- **Efeito primário:** Todas `FallingBlockEntity` (areia, gravel, concrete powder, etc.) na área recebem o `deltaMovement` do ativador somado ao seu próprio, e `hasImpulse = true` — isso faz os blocos "voarem" na direção do movimento do ativador.
- **Partículas:** `BLOCK_FALL_RITE_EFFECT` no bloco do ativador (2 Eldritch + 1 Earthen + 1 Aerial).
- **Nenhum dano, cura, modificação de bloco (o bloco continua caindo se o impulso terminar), spawn de entidade, projétil ou status effect.**
- **Duração do impulso:** O `hasImpulse` faz a entidade processar o movimento no próximo tick; não há timer para remover.

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Todas `FallingBlockEntity` vivas na área esférica. |
| Raio/área | Esfera de raio `v` (potency) centrada no ativador. |
| Impulso | `deltaMovement += activator.getDeltaMovement()`; `hasImpulse = true`. |
| Duração | Instantâneo (impulso único aplicado no tick do rite). |
| Spirit Cost | 2 Eldritch + 1 Earthen + 1 Aerial (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% para entidades que passam no filtro. |
| Fórmula numérica | Raio = `v` (potency); impulso = `activator.deltaMovement`. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterAerialCorruptedRiteEffect` extends `SpiritRiteBlockEffect`.

**Contratos Malum consumidos:**
- `SpiritRiteBlockEffect` — base para rites block-based com área.
- `SpiritRiteEffectTag.GREATER_RITE` — tag de classificação.
- `MalumParticleEffectTypes.BLOCK_FALL_RITE_EFFECT` — tipo de partícula para block rites de queda.
- `MalumSpiritTypes` — `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `AERIAL_SPIRIT`.
- `BlockRiteEffectActivatorEntity` — ativador do rite (posição/origem + deltaMovement).
- `FallingBlockEntity` — vanilla entity class (alvo); campos `deltaMovement`, `hasImpulse`.
- `AABB` — utilitário vanilla.

**Registro:** JSON em `data/gaze/malum/spirit_rites/gaze_greater_aerial_corrupt_rite.json`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterAerialCorruptedRiteEffect`.
- **Estado:** Stateless (singleton). Nenhum campo de instância.
- **Persistência:** `FallingBlockEntity` com `deltaMovement`/`hasImpulse` modificados persiste no chunk (salvo no NBT da entidade). Partículas são client-side. Nenhum `SavedData` próprio.
- **Validade pós-reload:** Entidades `FallingBlockEntity` recarregam com velocity/impulse salvos. Rite JSON recarregado pelo Malum.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum block-based (área, alvo `FallingBlockEntity`, mutação de `deltaMovement` e `hasImpulse`). Não cria proc, Mastery, perk ou recurso próprio.
- **Pontos de leitura observáveis:** `applyEffect` (itera entidades na área, adiciona velocity do ativador, seta hasImpulse, emite partículas).
- **Não são hooks mutadores homologados:** Mutação de `deltaMovement` e `hasImpulse` em entidades vanilla é efeito colateral do rite; não há API para reverter ou consultar estado.
- **Dependências:** Requer Malum (obrigatório). Sem Malum, classe não carrega.
- **NO_MUTATION / fail-closed:** Não presumir que `hasImpulse` pode ser revertido com segurança; não injetar lógica adicional na iteração de entidades; não assumir que apenas blocos específicos são afetados (qualquer `FallingBlockEntity` viva).

## 8. Validação e pendências

- **Comandos de verificação reproduzíveis:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterAerialCorruptedRiteEffect` → confirma classe.
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAerialCorruptedRiteEffect` → confirma `applyEffect`, iteração de FallingBlockEntity, deltaMovement do ativador, hasImpulse, partículas BLOCK_FALL_RITE_EFFECT.
- **Evidência:** bytecode auditado; SHA-256 do JAR recalculado; JSON do rite conferido.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de rite com areia/gravel, comportamento impulso, partículas) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` não validada em deployed — estado `CONDITIONAL` mantido no cabeçalho.