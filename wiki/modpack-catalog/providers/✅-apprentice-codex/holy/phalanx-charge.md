# Phalanx Charge

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:phalanx_charge` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSummonWeaponSpell<PhalanxWeaponryEntity>`) |
| Interfaces | `AbstractSummonWeaponSpell` ( ciclo de arma invocada ); nenhuma interface adicional declarada na raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 4 (`setMaxLevel(4)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `4.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=15`, `manaCostPerLevel=5`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.phalanxcharge.PhalanxCharge` |
| Auxiliares da mesma raiz | `PhalanxWeaponryEntity`, `PhalanxChargeBeamEntity`, `PhalanxStance`, `PhalanxStanceGuardEvent`, `PhalanxCounterSpellEvent`, `EffectRegistry.PHALANX_STANCE`, `EntityRegistry.PHALANX_WEAPONRY`, `EntityRegistry.PHALANX_CHARGE_BEAM`, `DamageTypes.PHALANX_CHARGE`, `DamageMultiplierKey.PHALANX_CHARGE`, `ProtectionSpellSupporter` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("phalanx_charge", PhalanxCharge::new)` |
| Config | `UNCOMMON`, nível 4, cooldown `4.0`, `HOLY_RESOURCE`, `CastType.CONTINUOUS` |
| Construtor | `super(PhalanxWeaponryEntity.class)`; `baseSpellPower=100`, `spellPowerPerLevel=30`, `baseManaCost=15`, `manaCostPerLevel=5`, `castTime=200` |
| Constante declarada | `GUARD_EFFECT_REFRESH_TICK = 5` |
| Dano | `getDamage = (3.0 + 6.0*power/100) * damageMultiplier(PHALANX_CHARGE)` |
| Feixe | `getBaseBeamLength = 6.0 + 1.5*power/100` |
| Interrupção | `canBeInterrupted(player)=false`; `getEffectiveCastTime` dobra com `ProtectionSpellSupporter` |
| Guarda | `applyGuardState` aplica `EffectRegistry.PHALANX_STANCE` por `5` ticks, amplificador `1` com supporter e `0` sem ele |
| Sequência | `onCastCompleteWithWeapon` chama `weapon.startThrustSequence(damage, length)` e retorna `KEEP_WEAPON` |

Bytecode principal: scratch/holy5_evidence/javap1011_holy5.txt (`javap -classpath <JAR> -p -s -c`, 85 classes, 1.956.829 bytes, EXIT=0, SHA-256 `054398E7450EC63C0B7F8B6CCA6973F0A55658D758A227FEE2B9B7B85963C7EB`). Decompilação de apoio: scratch/holy5_sources.txt (55 fontes Vineflower 1.12.0, 480.288 bytes, EXIT=0, SHA-256 `53C0F1D93895026DB5F938107D7B29E56F3A254902C8272BC932DD6001A985FE`; ferramenta SHA-256 `1DFCFE974395734FA467CE620661C7623D05BA83670DE0529B1FBD63FF548B9D`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `onCastNoWeapon` cria `PhalanxWeaponryEntity`, chama `level.addFreshEntity` e aplica guarda; `onCastTickWithWeapon` reaplica guarda a cada tick.
2. `onCastCompleteWithWeapon` calcula dano e comprimento a partir da power efetiva e inicia a sequência de estocada; a arma é preservada (`KEEP_WEAPON`).
3. `PhalanxWeaponryEntity.tickOnServer` passa por `SPAWN` (2 ticks), `GUARD_STANCE`, `ATTACK_STANDBY` (8 ticks, guarda reaplicada) e `THRUST`.
4. No tick `2` do estado `THRUST`, `spawnThrustBeam` cria `PhalanxChargeBeamEntity` com `radius=0.5` e comprimento `max(0.1, thrustBeamLength)`; `thrustLifeTick=8` e a arma se descarta ao chegar a zero.
5. `PhalanxChargeBeamEntity.tick` resolve o dano uma única vez (`attackResolved`) e se descarta no tick `4` ou quando o dono desaparece.
6. `PhalanxStanceGuardEvent.onPlayerTick` concede escudo virtual enquanto a guarda está ativa e o escudo real não está em cooldown.
7. `PhalanxCounterSpellEvent.onCounterSpell` cancela contrafeitiço frontal quando `PHALANX_STANCE` tem amplificador `>=1` e o ângulo de entrada satisfaz `dot>=0.25`.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo do feixe | `RaycastTools.sampleBeamHits(start, end, 0.5, 0.2, e->e!=owner && alive && CombatTools.isValidCombatTarget)` |
| Geometria | Segmento a partir de `weapon.position() + look*1.0 + right*0.25 + up*0.1` |
| Comprimento | `6.0 + 1.5*power/100`, com piso `0.1` ao criar o beam |
| Raio | `0.5` (valor passado a `setup`), amostragem a cada `0.2` |
| Ângulo de bloqueio | `forward.dot(incoming)>=0.25` sobre componentes horizontais, apenas `ServerPlayer` com amplificador `>=1` |
| Dano / tipo | `DamageTypes.PHALANX_CHARGE`, knockback `DEFAULT`, via `CombatTools.applySpellDamage` |
| Guarda | MobEffect por `5` ticks,amplificador `0` ou `1`; sem AABB de área própria |

## 5. Resultado

`3.0 + 6.0*power/100` é o dano bruto declarado; o multiplicador `PHALANX_CHARGE` é aplicado em seguida.
`6.0 + 1.5*power/100` é comprimento do feixe, grandeza distinta do dano.
`castTime=200` é declarado, mas `getEffectiveCastTime` dobra o valor com `ProtectionSpellSupporter`; o tempo efetivo do host permanece `NÃO VERIFICADO`.
`GUARD_EFFECT_REFRESH_TICK=5` é constante declarada; a aplicação observada usa `5` ticks no `MobEffectInstance` e `8` ticks no standby.

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
- Pontos observáveis: multiplicador `PHALANX_CHARGE`, fórmula de dano/comprimento, amplificador da guarda, limiar frontal `0.25`, durações `5`/`8`/`4` ticks e raio `0.5`.
- Aarma invocada, o beam e o tipo de dano são componentes da mesma raiz, não novos feitiços.
- Nenhum hook mutador foi homologado; `NO_MUTATION`/fail-closed.
- `DamageMultiplierServerConfig` declara default `1.0`/faixa `[0.1,10.0]`; config instalada `NÃO VERIFICADA`.

## 7. Possibilidades de perks

| Spell power | `100 + 30*(level-1)` declarado; efetivo `NÃO VERIFICADO` |
| Mana | `15 + 5*(level-1)` declarado; efetivo `NÃO VERIFICADO` |
| Cooldown | `4.0` s declarado; efetivo `NÃO VERIFICADO` |
| Cast time | `200` ticks declarado; `x2` com supporter |
| Dano | `(3 + 6*power/100) * PHALANX_CHARGE` |
| Comprimento do feixe | `6 + 1.5*power/100`, piso `0.1` |
| Guarda / bloqueio | `5` ticks, amp `0/1`; `dot>=0.25` |
| Arma | `2` ticks spawn, `8` standby, `8` ticks de vida da estocada |

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

1. `SpellRegistry` registra `phalanx_charge`; a raiz herda o ciclo de arma de `AbstractSummonWeaponSpell`.
2. A arma invocada mantém `PHALANX_STANCE` no dono durante o cast e ativa escudo virtual via evento de tick.
3. Ao completar, o dano e o comprimento são calculados e passados para a sequência de estocada.
4. A seqüência gera um beam de curta duração; `sampleBeamHits` seleciona alvos válidos e `CombatTools` aplica dano com knockback padrão.
5. `PhalanxCounterSpellEvent` bloqueia contrafeitiço frontal enquanto o amplificador da guarda for `>=1`.
6. Nenhum componente recebe contagem de objeto independente; a fenomenologia é uma única raiz contínua.

## 9. Concepção de nova magia

Carga contínua com arma invocada que combina guarda defensiva e estocada ofensiva amortecida. A ficha separa dano, comprimento, tempos de estado e limiar de bloqueio, todos verificados no JAR exato. A referência serve para avaliar custos e janelas sem propor hook de runtime.

## 10. Verificação e pendências

Bytecode SHA-exato confirma `phalanx_charge`, `100/30/15/5/200`, cooldown `4.0`, constantes `3.0/6.0/1.5/0.1`, `5`, `8`, `4` e as chaves `PHALANX_CHARGE` em `DamageMultiplierKey` e `DamageTypes`. Fontes de apoio documentam estados da arma, eventos de guarda e beam. Config efetiva, QA físico, hook mutador e universo integral permanecem `NÃO VERIFICADOS`.

## Localizadores para Codex — resumo operacional

Carga contínua com arma invocada que combina guarda defensiva e estocada ofensiva amortecida. A ficha separa dano, comprimento, tempos de estado e limiar de bloqueio, todos verificados no JAR exato. A referência serve para avaliar custos e janelas sem propor hook de runtime.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
