# Mana Charge

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:mana_charge` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — cast contínuo sem entidade própria; `DamageMultiplierKey.MANA_CHARGE` pertence à raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `LEGENDARY` |
| Níveis declarados | 1–3 (`setMaxLevel(3)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `120.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=0`, `manaCostPerLevel=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.manacharge.ManaCharge` |
| Auxiliares da mesma raiz | `DamageMultiplierKey.MANA_CHARGE`, `MagicTools.recoverManaSafely`, `SoundRegistry.VANILLA_POWER_ACTIVATE` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("mana_charge", ManaCharge::new)` |
| Config | `LEGENDARY`, nível 3, cooldown `120.0`, `HOLY_RESOURCE`, `CastType.CONTINUOUS` |
| Coeficientes | <init>: `baseSpellPower=50`, `spellPowerPerLevel=25`, `baseManaCost=0`, `manaCostPerLevel=0`, `castTime=100` |
| Recuperação por segundo | `getSpellPower * damageMultiplier(MANA_CHARGE)`; multiplicador default declarado `1.0`, faixa `[0.1,10.0]` |
| Tick | `getCastDurationRemaining() % 10 == 0` recupera `rechargePerSecond / 2` via `MagicTools.recoverManaSafely` |
| Partículas | `MANA_CHARGE_PARTICLE_COUNT=10`, `MANA_CHARGE_PARTICLE_SPEED=0.01`, emitidas quando `entity.tickCount % 3 == 0` em `ServerLevel` |
| Dispersão | `horizontalSpread=max(0.2, bbWidth*0.45)`, `verticalSpread=max(0.35, bbHeight*0.45)`, centro em `getY()+bbHeight*0.5` |

Bytecode principal: scratch/holy6_evidence/javap1011_holy6.txt (`javap -classpath <JAR> -p -s -c`, 43 classes, 809.552 bytes, EXIT=0, SHA-256 `AE1AD1AD6FEF26DF2180D4347F3A1857839BC3DB4367ACD62796A88061BF46A8`, SHA-1 `0D471FA494EA290D3371086D30FD10380046C4F0`). Bytecode auxiliar: scratch/holy6_evidence/javap1011_holy6_aux.txt (`javap -classpath <JAR> -p -s -c`, 13 classes, 423.389 bytes, EXIT=0, SHA-256 `CBA936B80D02013550229D851BBD12808472BC9A3DB69354D86B113CB69631FC`, SHA-1 `299508128DF82ECFE8F65379DCBDB2C54B11CF1D`). Configuração: scratch/holy6_evidence/javap1011_holy6_config.txt e `javap1011_holy6_config3.txt` (EXIT=0; SHA-256 `8A2FBC2C8C0D4C53452E782C7B3F918A7CD5216CE872E54B6FF79D984E298BB3` e `E6367E6BE468B1B9E46EE792FA3D1478DF0A5A334418C470E3FCE225FC5DE100`). Wiring: scratch/holy6_evidence/javap1011_holy6_wiring.txt (`javap ... -p -s -c`, 256.747 bytes, EXIT=0, SHA-256 `AA7F43F534BEC905AB47D88E7E52048E23B04F424BA52BBBBDCB527E2A9D1242`) e `javap1011_holy6_mixin_v.txt` (`javap ... -p -s -c -v`, 102.475 bytes, EXIT=0, SHA-256 `6A212BE5054C333AAE47814C63F9FC4D4AFBF67AB17858BC16AA5DCC73B01313`). Decompilação de apoio: scratch/holy6_sources.txt (29 fontes Vineflower 1.12.0 das seis raízes e auxiliares, 4.604 linhas, 210.099 bytes, EXIT=0, SHA-256 `01625857F5A416DFC683F8A03AA57C31DECA93097C02BDEF794FF4F00EDC134F`, SHA-1 `689DF3860239D834DC6E76A96EB13F22D7ADEC9C`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` e `onCast` são herdados de `AbstractSpell`; a raiz não cria alvo nem entidade.
2. `onServerCastTick` exige `playerMagicData != null`, lê `getCastDurationRemaining()` e, quando o valor é múltiplo de `10`, recupera metade da taxa por segundo declarada.
3. `getManaRechargePerSecond` produz `getSpellPower * ApprenticeCodexServerConfig.damageMultiplier(MANA_CHARGE)`.
4. `MagicTools.recoverManaSafely(entity, playerMagicData, rechargeMana)` é o consumidor efetivo da recuperação.
5. `spawnManaChargeParticles` executa no servidor a cada `tickCount % 3 == 0`, com `10` partículas e velocidade `0.01`.
6. `getCastType()` retorna `CONTINUOUS`; `castTime=100` é o valor do construtor, não uma duração de efeito observada em execução.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | O próprio caster (`MagicTools.recoverManaSafely`) |
| Filtro | `playerMagicData != null` e `getCastDurationRemaining() % 10 == 0` |
| Área | N/A — justificativa: recuperação de recurso, sem AABB ou raycast |
| Dano / tipo de dano | N/A — justificativa: nenhum `DamageSource` é criado |
| Tempo | recuperação a cada `10` ticks de duração restante; partículas a cada `3` ticks de `tickCount` |
| Persistência | nenhuma entidade/NBT própria; estado de cast pertence ao host |

## 5. Resultado

- Recupera mana do caster durante cast contínuo; não cria mana persistente fora do `MagicData`.
- A taxa por segundo é declarada como `power * multiplier`, com multiplicador default `1.0` e faixa `[0.1,10.0]`; valor instalado `NÃO VERIFICADO`.
- Sem dano, projétil, AOE, cura de entidade ou invocação (`N/A` com justificativa: fluxo de recuperação de recurso).
- As partículas são apresentação e não alteram a recuperação.

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `50 + 25*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Recuperação/s | `power * MANA_CHARGE`; multiplicador efetivo **NÃO VERIFICADO** |
| Recuperação por tick válido | `recoveryPerSecond / 2` quando `remaining % 10 == 0` |
| Mana | `0 + 0*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `120.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `100` ticks no construtor, com `CastType.CONTINUOUS` |

## 7. Possibilidades de perks

- **A — atributo nativo:** taxa responde a `getSpellPower` e a `DamageMultiplierKey.MANA_CHARGE`; valores reais dependem do host/config.
- **B — evento verificado:** `onServerCastTick` é callback interno da raiz, não hook externo de mutação.
- **C — adapter condicionado:** alterar o intervalo de recuperação ou a taxa exigiria substituir `onServerCastTick`/`getManaRechargePerSecond` com risco de duplicar mana. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura exposta para mudar a taxa por perk sem modificar runtime/config. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast contínuo → todo 10º tick de duração restante → recoverManaSafely(power*multiplier/2) → partículas a cada 3 ticks`.

## 9. Concepção de nova magia

Assinatura ocupada: canalização contínua que recupera mana por segundo fracionada em pulsos de 10 ticks. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `LEGENDARY/3/120.0`, `HOLY_RESOURCE`, `CONTINUOUS`, `50/25/0/0/100`, taxa `power*multiplier`, pulso `remaining%10==0` com metade da taxa, `MagicTools.recoverManaSafely`, contagem `10`, velocidade `0.01` e intervalo de partículas `tickCount%3` confirmados no artefato 1.0.1.1.
- ✅ multiplicador default `1.0` e faixa `[0.1,10.0]` confirmados como declaração de config; valor instalado não verificado.
- ⚠️ não foi medido quanto mana efetiva é recuperada em execução; apenas a fórmula estática foi rastreada.
- ⚠️ cooldown, mana, nível, poder efetivo e valor de config permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real ou medição de mana.
- ⚠️ Universo integral do provider não encerrado; homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: canalização contínua que recupera mana por segundo fracionada em pulsos de 10 ticks. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
