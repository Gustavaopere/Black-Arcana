# Divine Possession

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:divine_possession` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — a classe não declara interface adicional; o efeito e o helper de poder pertencem à mesma raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `LEGENDARY` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `300.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=600`, `manaCostPerLevel=200`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.divinepossession.DivinePossession` |
| Auxiliares da mesma raiz | `DivinePossessionPowerHelper`, `ZenithStaffPowerHelper`, `effect.DivinePossessionEffect`, `EffectRegistry.DIVINE_POSSESSION`, `ElementMaidenRobeItem`, `AbstractSpellMixin` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("divine_possession", DivinePossession::new)` |
| Config | `LEGENDARY`, nível 1, cooldown `300.0`, `HOLY_RESOURCE`, `CastType.INSTANT`, `setAllowCrafting(false)`, `allowLooting()=false` |
| Coeficientes | <init>: `baseSpellPower=0`, `spellPowerPerLevel=50`, `baseManaCost=600`, `manaCostPerLevel=200`, `castTime=0` |
| Gate | `canBeCastedBy` exige `ElementMaidenRobeItem` em HEAD, CHEST, LEGS e FEET |
| Duração | `400 + Math.round(200.0F * getSpellPower / 100.0F)` ticks |
| Efeito | `MobEffectInstance(EffectRegistry.DIVINE_POSSESSION, duration, 0, false, false, true)` |
| Helper | `DivinePossessionPowerHelper.resolveSchoolPower` retorna `max(requestedPower, school.getPowerFor(caster))` sobre `SchoolRegistry.REGISTRY` quando `EffectRegistry.DIVINE_POSSESSION` está ativo; sem o efeito, delega a `ZenithStaffPowerHelper.resolveSchoolPower` |
| Wiring | `AbstractSpellMixin.apprentice_codex$useDivinePossessionSchoolPower`: `Redirect` em `SchoolType.getPowerFor` (`getSpellPower`/`getEntityPowerMultiplier`), ramo de `ElementalBowSpellPowerContext.school` não nulo, seguido de `SpellgunCastContext.resolveSchoolSpellPower` |

Bytecode principal: scratch/holy6_evidence/javap1011_holy6.txt (`javap -classpath <JAR> -p -s -c`, 43 classes, 809.552 bytes, EXIT=0, SHA-256 `AE1AD1AD6FEF26DF2180D4347F3A1857839BC3DB4367ACD62796A88061BF46A8`, SHA-1 `0D471FA494EA290D3371086D30FD10380046C4F0`). Bytecode auxiliar: scratch/holy6_evidence/javap1011_holy6_aux.txt (`javap -classpath <JAR> -p -s -c`, 13 classes, 423.389 bytes, EXIT=0, SHA-256 `CBA936B80D02013550229D851BBD12808472BC9A3DB69354D86B113CB69631FC`, SHA-1 `299508128DF82ECFE8F65379DCBDB2C54B11CF1D`). Configuração: scratch/holy6_evidence/javap1011_holy6_config.txt e `javap1011_holy6_config3.txt` (EXIT=0; SHA-256 `8A2FBC2C8C0D4C53452E782C7B3F918A7CD5216CE872E54B6FF79D984E298BB3` e `E6367E6BE468B1B9E46EE792FA3D1478DF0A5A334418C470E3FCE225FC5DE100`). Wiring: scratch/holy6_evidence/javap1011_holy6_wiring.txt (`javap ... -p -s -c`, 256.747 bytes, EXIT=0, SHA-256 `AA7F43F534BEC905AB47D88E7E52048E23B04F424BA52BBBBDCB527E2A9D1242`) e `javap1011_holy6_mixin_v.txt` (`javap ... -p -s -c -v`, 102.475 bytes, EXIT=0, SHA-256 `6A212BE5054C333AAE47814C63F9FC4D4AFBF67AB17858BC16AA5DCC73B01313`). Decompilação de apoio: scratch/holy6_sources.txt (29 fontes Vineflower 1.12.0 das seis raízes e auxiliares, 4.604 linhas, 210.099 bytes, EXIT=0, SHA-256 `01625857F5A416DFC683F8A03AA57C31DECA93097C02BDEF794FF4F00EDC134F`, SHA-1 `689DF3860239D834DC6E76A96EB13F22D7ADEC9C`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `canBeCastedBy` verifica as quatro peças de `ElementMaidenRobeItem`; sem todas, retorna `CastResult(Type.FAILURE, ...)` antes da checagem `super`.
2. `onCast` chama `entity.addEffect` com duração derivada de `getSpellPower`, amplificador `0`, `ambient=false`, `visible=false` e `showIcon=true`, e então `super.onCast`.
3. `DivinePossessionEffect.shouldApplyEffectTickThisTick` só age quando `duration % 4 == 0`; `applyEffectTick` emite partículas por elemento em `ServerLevel`.
4. Sem o efeito, `resolveSchoolPower` delega a `ZenithStaffPowerHelper`; com `EffectRegistry.DIVINE_POSSESSION` ativo, compara a escola solicitada com todas as escolas registradas e conserva o maior poder.
5. O mixin verificado chama o helper no contexto de arco elementar; fora desse ramo, chama `MagiAgentSuitEffects.resolveSchoolPower`. O resultado passa por `SpellgunCastContext.resolveSchoolSpellPower` antes de retornar.
6. O efeito não é salvo como entidade independente e não cria projétil, dano ou área persistente.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | O próprio `LivingEntity` que conjura (`entity.addEffect`) |
| Filtro | `canBeCastedBy` exige quatro slots de armadura com `ElementMaidenRobeItem` |
| Área | N/A — justificativa: efeito aplicado diretamente ao caster, sem AABB ou raycast |
| Dano / tipo de dano | N/A — justificativa: nenhum `DamageSource` é produzido na raiz examinada |
| Duração | `400 + round(200*power/100)` ticks; o valor efetivo depende do poder real |
| Persistência | `MobEffectInstance` na entidade; não há entidade de efeito salva separadamente |

## 5. Resultado

- Buff de escola: enquanto o efeito está ativo, o helper pode elevar o poder considerado ao maior valor entre as escolas registradas.
- O ganho foi verificado somente no ponto de chamada do `AbstractSpellMixin` com contexto de `ElementalBowSpellPowerContext`; não foi demonstrado para todo feitiço em qualquer situação.
- Sem cura, invocação, projétil, dano ou debuff (`N/A` com justificativa: fluxo de `addEffect` e resolução de poder).
- `allowCrafting(false)` e `allowLooting()=false` são propriedades declaradas, não valores de config efetiva.

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `0 + 50*(level-1)` declarado; com nível 1 efetivo **NÃO VERIFICADO** |
| Duração | `400 + round(200*power/100)` ticks; depende do poder efetivo |
| Mana | `600 + 200*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `300.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `0` ticks, coerente com `CastType.INSTANT` |
| Poder de escola | máximo entre `SchoolRegistry.REGISTRY` quando o efeito está ativo, no ramo de chamada verificado |

## 7. Possibilidades de perks

- **A — atributo nativo:** duração e resolução de poder respondem a `getSpellPower`/`SchoolType.getPowerFor`; valores reais dependem do host.
- **B — ponto de chamada verificado:** `AbstractSpellMixin` redireciona `SchoolType.getPowerFor` e chama o helper, mas apenas no ramo de contexto de arco elementar. Isso prova integração estática, não hook mutador externo.
- **C — adapter condicionado:** alterar a duração exigiria substituir `getDurationTicks`/`onCast`; alterar o ganho de escola exigiria interceptar o mixin com risco de duplicar o redirecionamento. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura para transformar o efeito em dano/área ou expor um mutador de duração sem alterar runtime. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast instantâneo → gate de armadura completa → MobEffectInstance no caster → efeito tick a cada 4 ticks → helper de maior poder no ramo de arco elementar`.

## 9. Concepção de nova magia

Assinatura ocupada: buff de caster que substitui o poder da escola pelo maior poder disponível sob requisito de armadura completa. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `LEGENDARY/1/300.0`, `HOLY_RESOURCE`, `INSTANT`, `0/50/600/200/0`, gate de quatro slots, duração `400+round(200*power/100)`, flags do `MobEffectInstance`, varredura de escolas e redirect do mixin confirmados no artefato 1.0.1.1.
- ✅ `allowCrafting(false)` e `allowLooting()=false` confirmados.
- ⚠️ o helper é chamado no ramo de `ElementalBowSpellPowerContext`; não foi provado para todas as magias.
- ⚠️ cooldown, mana, nível, poder e duração efetivos permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, PvP, armadura real ou teste de efeito.
- ⚠️ Universo integral do provider não encerrado; homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: buff de caster que substitui o poder da escola pelo maior poder disponível sob requisito de armadura completa. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
