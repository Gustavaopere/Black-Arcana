# Gaze Greater Aerial Rite — gaze:gaze_greater_aerial_rite

Spirit Rite do Malum (Greater, família Aerial, não-corrupt) adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- Substrate: **Malum Spirit Rite** (`com.sammy.malum.core.systems.rite.effect.SpiritRiteEntityEffect`)
- Rite Type ID: `gaze:gaze_greater_aerial_rite`
- Effect Type ID: `gaze:gaze_greater_aerial_rite`
- Effect Class: `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAerialRiteEffect`
- Rite Tags: (nenhum — construtor vazio `super(new SpiritRiteEffectTag[0])`)
- Family: **Aerial**
- Tier: **Greater**
- Corrupt variant: **No**
- Spirit Cost: 2× Eldritch + 1× Earthen + 1× Aerial (JSON do rite)
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s`.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) | Malum framework |
| Target Type | `Player` (apenas jogadores) | `getTargetClass() → Player.class` |
| Target Filter | Deve estar **fall flying** (`isFallFlying() = true`) | `canApplyEffect` verifica `target.isFallFlying()` |
| Effect Range | Single target (o jogador que realiza o rite) | `SpiritRiteEntityEffect` single-target |

**Fluxo de ativação:**
1. Player realiza Spirit Rite com espíritos requeridos (2 Eldritch + 1 Earthen + 1 Aerial).
2. Malum resolve o rite → instancia `GazeGreaterAerialRiteEffect`.
3. `canApplyEffect(level, target)` → retorna `target.isFallFlying()`.
4. Se verdadeiro, `applyEffect(level, target)` é chamado.

## 3. Efeitos e resultado

**`applyEffect(ServerLevel, Player)` (bytecode):**
```java
Vec3 motion = player.getLookAngle().scale(3.0);
player.setDeltaMovement(player.getDeltaMovement().add(motion));
player.hurtMarked = true;
this.createEffect(level, player,
    List.of(MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.ELDRITCH_SPIRIT,
            MalumSpiritTypes.EARTHEN_SPIRIT,
            MalumSpiritTypes.AERIAL_SPIRIT));
```

- **Efeito primário:** Impulso para frente na direção do olhar: `lookAngle * 3.0` adicionado ao `deltaMovement` do jogador. `hurtMarked = true` (flag visual de knockback).
- **Partículas de rite:** `createEffect` emite partículas de espírito (2 Eldritch + 1 Earthen + 1 Aerial) no jogador.
- **Nenhum status effect (Levitation/Slow Falling), dano, cura, teleporte, modificação de bloco, spawn de entidade ou projétil.**
- **Condição estrita:** só aplica se o jogador estiver *fall flying* (elytra/voo). Se não estiver, o rite falha silenciosamente (sem efeito, sem partículas).

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Player que realiza o rite (single target). |
| Filtro alvo | `isFallFlying() == true` — hardcoded no `canApplyEffect`. |
| Raio/área | N/A — single target. |
| Impulso | Vetor `lookAngle * 3.0` adicionado ao velocity atual. |
| Duração | Instantâneo (impulso único); `hurtMarked` dura 1 tick (visual). |
| Spirit Cost | 2 Eldritch + 1 Earthen + 1 Aerial (JSON). |
| Cooldown/carga | Malum rite cooldown padrão. |
| Probabilidade | 100% se condição atendida; 0% caso contrário. |
| Fórmula numérica | `deltaMovement += lookAngle * 3.0`. |

## 5. Grafo técnico e consumidores

**Classe do addon:**
- `GazeGreaterAerialRiteEffect` extends `SpiritRiteEntityEffect<Player>`.

**Contratos Malum consumidos:**
- `SpiritRiteEntityEffect<T>` — base para rites single-target em entidade.
- `SpiritRiteEffectTag` — tags de classificação (nenhuma usada aqui).
- `MalumSpiritTypes` — constants: `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `AERIAL_SPIRIT`.
- `Player.isFallFlying()`, `Player.getLookAngle()`, `Player.setDeltaMovement`, `Player.hurtMarked` — vanilla.
- `createEffect(level, entity, SpiritLike...)` — emite partículas de espírito no target.

**Registro:** via JSON em `data/gaze/malum/spirit_rites/gaze_greater_aerial_rite.json` (Malum carrega rites por data-driven). A classe de efeito é referenciada pelo ID `gaze:gaze_greater_aerial_rite`.

**Codecs/serialização:** Malum gerencia; addon não define codecs próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `GazeGreaterAerialRiteEffect`.
- **Estado:** Stateless (instância singleton registrada no Malum). Nenhum campo de instância.
- **Persistência:** `deltaMovement` do jogador alterado em runtime; persiste no NBT do jogador se salvo. Partículas de espírito são client-side transientes.
- **Validade pós-reload:** Malum recarrega rites do data pack; classe de efeito reinstanciada. Nenhum estado salvo.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spirit Rite Malum padrão (entity effect single-target com filtro `canApplyEffect`). Não cria proc, Mastery, cast chain, perk ou recurso próprio.
- **Pontos de leitura observáveis:** `canApplyEffect` (filtro fall flying), `applyEffect` (impulso forward + partículas).
- **Não são hooks mutadores homologados:** Modificação de `deltaMovement` e `hurtMarked` em jogador vanilla é efeito colateral padrão do Malum; leitura de `isFallFlying()` e `getLookAngle()` é read-only.
- **Dependências:** Requer Malum (obrigatório — base class `SpiritRiteEntityEffect` e sistema de rites). Sem Malum, a classe não carrega.
- **NO_MUTATION / fail-closed:** Não remover/alterar o impulso, não injetar efeitos adicionais, não presumir que o rite funciona sem elytra/voo.

## 8. Validação e pendências

- **Comandos de verificação reproduzíveis:**
  - `jar tf gaze-1.1.7.1.jar | grep GazeGreaterAerialRiteEffect` → confirma classe.
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAerialRiteEffect` → confirma `getTargetClass`, `canApplyEffect`, `applyEffect`, vetor `lookAngle * 3.0`, partículas.
- **Evidência:** bytecode auditado; SHA-256 do JAR recalculado; JSON do rite em `data/gaze/malum/spirit_rites/gaze_greater_aerial_rite.json` conferido (spirit cost, effect type ID).
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo.
- **Pendências:** QA físico (teste de rite em jogo com elytra, impulso real, partículas) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores não verificados: `mutating_hook=NOT_VERIFIED`. Config `disableGazeRites` (se existir) não validada em deployed — estado `CONDITIONAL` mantido no cabeçalho por precaução, mas contrato estático é completo.