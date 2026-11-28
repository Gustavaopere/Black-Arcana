# Mana Mending

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:mana_mending` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `ICraftsmansDelightAffectedSpell`; `ManaMendingCastData`, mobilidade e bônus de processo pertencem à raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `LEGENDARY` |
| Níveis declarados | 1–3 (`setMaxLevel(3)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `30.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=25`, `manaCostPerLevel=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.manamending.ManaMending` |
| Auxiliares da mesma raiz | `ManaMendingCastData`, `CraftsmansDelight.applyProcessSpeedBonus`, `CraftsmansDelight.applyCastingMobility`, `Items.MANA_MENDING_DENYLIST`, `Enchantments.UNBREAKING/MENDING` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("mana_mending", ManaMending::new)` |
| Config | `LEGENDARY`, nível 3, cooldown `30.0`, `HOLY_RESOURCE`, `CastType.CONTINUOUS` |
| Coeficientes | <init>: `baseSpellPower=100`, `spellPowerPerLevel=50`, `baseManaCost=25`, `manaCostPerLevel=0`, `castTime=200` |
| Intervalo | `MENDING_INTERVAL_TICKS=10`; `elapsedTicks>0 && elapsedTicks%10==0` |
| Reparo por processo | `CraftsmansDelight.applyProcessSpeedBonus(power/100, caster)`; exibição por segundo é o dobro |
| Arredondamento | `availableRepair = pending + repairPerProcess`; `repairAmount = Mth.floor(availableRepair)`; fração permanece pendente |
| Prioridade | offhand primeiro, depois mainhand; exige dano, `isDamageableItem` e elegibilidade para `UNBREAKING` ou `MENDING` |
| Identidade | `matchesTarget(stack)` compara `targetStack == stack`; troca de item cancela o cast |
| Serialização | `targetStack` é `transient`; buffer/NBT guardam `hasTarget`, `targetHand`, `pendingRepairAmount` e `lastProgressMilestone` |
| Partículas | `MANA_MENDING_PARTICLE_COUNT=8`, `MANA_MENDING_PARTICLE_SPEED=0.01`, emitidas em `tickCount % 3 == 0` |

Bytecode principal: scratch/holy6_evidence/javap1011_holy6.txt (`javap -classpath <JAR> -p -s -c`, 43 classes, 809.552 bytes, EXIT=0, SHA-256 `AE1AD1AD6FEF26DF2180D4347F3A1857839BC3DB4367ACD62796A88061BF46A8`, SHA-1 `0D471FA494EA290D3371086D30FD10380046C4F0`). Bytecode auxiliar: scratch/holy6_evidence/javap1011_holy6_aux.txt (`javap -classpath <JAR> -p -s -c`, 13 classes, 423.389 bytes, EXIT=0, SHA-256 `CBA936B80D02013550229D851BBD12808472BC9A3DB69354D86B113CB69631FC`, SHA-1 `299508128DF82ECFE8F65379DCBDB2C54B11CF1D`). Configuração: scratch/holy6_evidence/javap1011_holy6_config.txt e `javap1011_holy6_config3.txt` (EXIT=0; SHA-256 `8A2FBC2C8C0D4C53452E782C7B3F918A7CD5216CE872E54B6FF79D984E298BB3` e `E6367E6BE468B1B9E46EE792FA3D1478DF0A5A334418C470E3FCE225FC5DE100`). Wiring: scratch/holy6_evidence/javap1011_holy6_wiring.txt (`javap ... -p -s -c`, 256.747 bytes, EXIT=0, SHA-256 `AA7F43F534BEC905AB47D88E7E52048E23B04F424BA52BBBBDCB527E2A9D1242`) e `javap1011_holy6_mixin_v.txt` (`javap ... -p -s -c -v`, 102.475 bytes, EXIT=0, SHA-256 `6A212BE5054C333AAE47814C63F9FC4D4AFBF67AB17858BC16AA5DCC73B01313`). Decompilação de apoio: scratch/holy6_sources.txt (29 fontes Vineflower 1.12.0 das seis raízes e auxiliares, 4.604 linhas, 210.099 bytes, EXIT=0, SHA-256 `01625857F5A416DFC683F8A03AA57C31DECA93097C02BDEF794FF4F00EDC134F`, SHA-1 `689DF3860239D834DC6E76A96EB13F22D7ADEC9C`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` chama `super`, resolve `findInitialTarget` e grava `ManaMendingCastData.lockTarget(hand, stack)`.
2. `findInitialTarget` prioriza OFF_HAND; se `skipped`, tenta MAIN_HAND; se ambas vazias/inválidas, falha com `EMPTY`/`DENY_LIST`/`INVALID_MENDING`.
3. `onServerPreCast` e cada tick válido aplicam `CraftsmansDelight.applyCastingMobility(entity)`.
4. `onServerCastTick` revalida a mão, exige identidade exata do `ItemStack` via `matchesTarget` e cancela em `CANCELED_BY_SWAP` quando trocado.
5. `shouldMendThisTick` usa `elapsedTicks = max(0, effectiveCastTime - castDurationRemaining)` e exige `elapsedTicks % 10 == 0`.
6. `mendTarget` soma a fração pendente ao reparo por processo, aplica `Mth.floor`, reduz `DamageValue` e conserva a sobra em `pendingRepairAmount`.
7. `sendProgressIfNeeded` emite marcos `10..90` conforme durabilidade restante; ao fully repair, `finishMending` reseta dados e chama `MagicTools.cancelCasting(entity, true)`.
8. `onServerCastComplete` limpa `additionalCastData`; os dados serializados não incluem a referência do stack.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | `ItemStack` danificado na mão selecionada (offhand prioritária) |
| Filtro | não vazio, fora de `MANA_MENDING_DENYLIST`, `isDamageableItem`, `isDamaged` e encantável por `UNBREAKING` ou `MENDING` |
| Identidade | comparação por referência `targetStack == stack`; troca cancela o cast |
| Área / dano | N/A — justificativa: reparo de item, sem AABB, `DamageSource` ou projétil |
| Tempo | reparo a cada `10` ticks decorridos; cast `200` ticks; marcos de progresso `10..90` |
| Persistência | `targetStack` transient; `targetHand`, fração pendente e marco são serializados em buffer/NBT |
| Áudio/partículas | `ANVIL_USE` quando `remaining%30==0`; `8` partículas a cada `3` ticks de `tickCount` |

## 5. Resultado

- Repara apenas o item travado no início do cast; a validação por identidade impede troca silenciosa.
- A fração abaixo de 1 ponto de durabilidade é acumulada em `pendingRepairAmount` e aplicada no intervalo seguinte.
- `CraftsmansDelight.applyProcessSpeedBonus` é produtor provider-owned verificado; bônus real depende de equipamento/config, `NÃO VERIFICADO`.
- Sem cura de entidade, dano, invocação ou AOE (`N/A` com justificativa: alvo é um `ItemStack`).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 50*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Reparo por processo | `power/100` antes de `CraftsmansDelight.applyProcessSpeedBonus`; bônus efetivo **NÃO VERIFICADO** |
| Reparo exibido por segundo | `2 * repairPerProcess` |
| Mana | `25 + 0*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `30.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `200` ticks no construtor, com `CastType.CONTINUOUS` |
| Intervalo / marcos | `10` ticks; progresso `10–90` em degraus de `10` |

## 7. Possibilidades de perks

- **A — atributo nativo:** reparo responde a `getSpellPower`; bônus de velocidade vem de `CraftsmansDelight` provider-owned.
- **B — callback verificado:** `onServerCastTick`, `applyCastingMobility` e `applyProcessSpeedBonus` têm call sites demonstrados, mas não constituem hook mutador externo seguro.
- **C — adapter condicionado:** mudar prioridade de mão, arredondamento ou validação de item exigiria substituir a raiz com risco de reparar stack errado. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura para reparar múltiplos itens ou alterar o bônus sem modificar runtime. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pre-cast trava stack → mobilidade Craftsman's Delight → a cada 10 ticks revalida identidade e repara floor(pending+power/100*bônus) → marcos 10..90 → reparo completo cancela cast`.

## 9. Concepção de nova magia

Assinatura ocupada: reparo contínuo de um item travado, com fração pendente, prioridade de mão e bônus de processo provider-owned. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `LEGENDARY/3/30.0`, `HOLY_RESOURCE`, `CONTINUOUS`, `100/50/25/0/200`, intervalo `10`, fórmula `floor(pending+power/100*bônus)`, prioridade offhand→mainhand, denylist, elegibilidade de encantos, identidade por referência, `targetStack` transient, marcos `10..90`, cancelamento ao completar e partículas `8/0.01` confirmados no artefato 1.0.1.1.
- ✅ `ICraftsmansDelightAffectedSpell`, `applyCastingMobility` e `applyProcessSpeedBonus` confirmados como call sites.
- ⚠️ bônus de processo, mana/cooldown/poder efetivos e itens da config instalada permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, reparo real, troca de item ou bônus de Curio.
- ⚠️ Universo integral do provider não encerrado; homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: reparo contínuo de um item travado, com fração pendente, prioridade de mão e bônus de processo provider-owned. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
