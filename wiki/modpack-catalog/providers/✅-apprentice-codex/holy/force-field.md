# Force Field

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:force_field` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | N/A — cast contínuo; eventos de defesa, estado `FORCE_FIELD_STATE` e renderer pertencem à raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `EPIC` |
| Níveis declarados | 1–3 (`setMaxLevel(3)`) |
| Tipo de cast | `CONTINUOUS` |
| Cooldown declarado | `15.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=15`, `manaCostPerLevel=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.forcefield.ForceField` |
| Auxiliares da mesma raiz | `ForceFieldDefenseEvent`, `ForceFieldDefenseEffectRenderEvent`, `ForceFieldState`, `ForceFieldServerConfig`, `ProtectionSpellSupporter`, `DamageTypes`/tags `ApprenticeCodexForceField*` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("force_field", ForceField::new)` |
| Config | `EPIC`, nível 3, cooldown `15.0`, `HOLY_RESOURCE`, `CastType.CONTINUOUS` |
| Coeficientes | <init>: `baseSpellPower=100`, `spellPowerPerLevel=20`, `baseManaCost=15`, `manaCostPerLevel=0`, `castTime=100` |
| Dreno | `forceFieldDrainManaBasePerHit / max(1, power/100)`, metade com `ProtectionSpellSupporter`; config declara `150.0` em `[0.0,10000.0]` |
| Cast efetivo | `getEffectiveCastTime` dobra o tempo com `ProtectionSpellSupporter` |
| Evento | `ForceFieldDefenseEvent.onLivingAttack` em `EventPriority.HIGHEST` |
| Defesa | `caster.getBoundingBox().inflate(3.0)`, `INTERCEPT_RADIUS_SQ=9.0`, `MELEE_INTERCEPT_DISTANCE=0.5`, `MELEE_KNOCKBACK_STRENGTH=2.2F` |
| Intervalos | `SAME_SOURCE_INTERCEPT_COOLDOWN_TICKS=10`, `AMBIENT_WALL_INTERVAL_TICKS=5`, `AMBIENT_DIRECTION_SAMPLE_COUNT=3` |
| Escalas de efeito | `DEFAULT_WALL_SIZE_SCALE=1.0F`, `DEFAULT_WALL_LIFETIME_SCALE=1.0F`, `MELEE_WALL_SIZE_SCALE=2.0F`, `AMBIENT_WALL_LIFETIME_SCALE=0.5F` |
| Apresentação | `MAX_ACTIVE_EFFECTS=128`, `HOLD_TICKS=10`, `FADE_TICKS=10`, `TOTAL_TICKS=20`, `RIPPLE_LIFETIME_TICKS=8.0F`, `RIPPLE_MAX_RADIUS=0.64F` |

Bytecode principal: scratch/holy6_evidence/javap1011_holy6.txt (`javap -classpath <JAR> -p -s -c`, 43 classes, 809.552 bytes, EXIT=0, SHA-256 `AE1AD1AD6FEF26DF2180D4347F3A1857839BC3DB4367ACD62796A88061BF46A8`, SHA-1 `0D471FA494EA290D3371086D30FD10380046C4F0`). Bytecode auxiliar: scratch/holy6_evidence/javap1011_holy6_aux.txt (`javap -classpath <JAR> -p -s -c`, 13 classes, 423.389 bytes, EXIT=0, SHA-256 `CBA936B80D02013550229D851BBD12808472BC9A3DB69354D86B113CB69631FC`, SHA-1 `299508128DF82ECFE8F65379DCBDB2C54B11CF1D`). Configuração: scratch/holy6_evidence/javap1011_holy6_config.txt e `javap1011_holy6_config3.txt` (EXIT=0; SHA-256 `8A2FBC2C8C0D4C53452E782C7B3F918A7CD5216CE872E54B6FF79D984E298BB3` e `E6367E6BE468B1B9E46EE792FA3D1478DF0A5A334418C470E3FCE225FC5DE100`). Wiring: scratch/holy6_evidence/javap1011_holy6_wiring.txt (`javap ... -p -s -c`, 256.747 bytes, EXIT=0, SHA-256 `AA7F43F534BEC905AB47D88E7E52048E23B04F424BA52BBBBDCB527E2A9D1242`) e `javap1011_holy6_mixin_v.txt` (`javap ... -p -s -c -v`, 102.475 bytes, EXIT=0, SHA-256 `6A212BE5054C333AAE47814C63F9FC4D4AFBF67AB17858BC16AA5DCC73B01313`). Decompilação de apoio: scratch/holy6_sources.txt (29 fontes Vineflower 1.12.0 das seis raízes e auxiliares, 4.604 linhas, 210.099 bytes, EXIT=0, SHA-256 `01625857F5A416DFC683F8A03AA57C31DECA93097C02BDEF794FF4F00EDC134F`, SHA-1 `689DF3860239D834DC6E76A96EB13F22D7ADEC9C`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `ForceField.onServerCastTick` chama `ForceFieldDefenseEvent.interceptNearbyProjectiles`, que exige `!level.isClientSide`, `magicData != null` e `spellLevel > 0`.
2. `getActiveForceField` exige cast ativo com `SpellRegistry.FORCE_FIELD.get().getSpellId()`, usa `max(1, castingSpellLevel)` e cria o par `MagicData`/nível.
3. `onLivingAttack` em prioridade `HIGHEST` cancela dano blockável, aplica knockback corpo a corpo quando aplicável e tenta neutralizar projétil ou contra-feitiço.
4. `interceptNearbyProjectiles` varre `AABB.inflate(3.0)` e usa `INTERCEPT_RADIUS_SQ=9.0` para decidir a interceptação; owner aliado é excluído (`owner == caster || owner.isAlliedTo(caster)`).
5. A cadeia de defesa tenta `CounterSpellEvent` → deflexão → captura → `discard()`; tags `ApprenticeCodexForceFieldDeflectCount` e afins controlam reintercepções.
6. `drainManaOnIntercept` chama `MagicData.setMana(Math.max(0, mana - drain))`; ao zerar, `MagicTools.cancelCasting(caster, true)`.
7. `CounterSpellEvent` pode ser cancelado por outro listener; `MagicMobEffect` é removido de `LivingEntity` no contra-feitiço.
8. O renderer apenas consome pacotes de efeito; `128/10/10/20/8.0/0.64` são parâmetros de apresentação, não dano.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | Defensor com cast ativo de `force_field`; projéteis hostis próximos e fontes de dano blockáveis |
| Filtro | `!isClientSide`, `magicData != null`, `spellLevel > 0`, ID de feitiço ativo e owner aliado excluído |
| Área | `AABB.inflate(3.0)`; raio quadrado de interceptação `9.0` |
| Corpo a corpo | distância `<= 0.5`, knockback força `2.2F` |
| Dano | `LivingIncomingDamageEvent` cancelado em prioridade `HIGHEST`; dreno de mana substitui o custo de mana por interceptação |
| Tempo | cooldown de mesma fonte `10` ticks; paredes ambientais a cada `5` ticks amostrando `3` direções |
| Persistência | `ForceFieldState` e tags persistentes no projétil; renderer não persiste estado de dano |

## 5. Resultado

- Cancela dano recebido e neutraliza projéteis enquanto o cast contínuo está ativo e há mana.
- O dreno por interceptação é produzido por config declarada e por poder efetivo; nunca foi observado em execução.
- `ProtectionSpellSupporter` modifica simultaneamente dreno (÷2) e cast time (×2); ambas são relações estáticas verificadas.
- Sem dano aplicado a terceiros, cura, invocação ou AOE ofensivo (`N/A` com justificativa: a raiz é defensiva).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 20*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dreno por hit | `base / max(1, power/100)`; base declarada `150.0`, faixa `[0.0,10000.0]`, efetiva **NÃO VERIFICADA** |
| Bônus de supporter | dreno `×0.5`; cast time `×2` quando `ProtectionSpellSupporter.isEquippedBy` |
| Mana | `15 + 0*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `15.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `100` ticks no construtor, com `CastType.CONTINUOUS` |
| Área | raio `3.0`, raio quadrado `9.0` e distância corpo a corpo `0.5` |

## 7. Possibilidades de perks

- **A — atributo nativo:** dreno responde a `getSpellPower` e a equipamento `ProtectionSpellSupporter`; valores reais dependem do host.
- **B — eventos verificados:** `LivingIncomingDamageEvent` e `CounterSpellEvent` têm pontos de chamada demonstrados, mas cancelar/permitir eventos não expõe mutador seguro dos parâmetros desta raiz.
- **C — adapter condicionado:** alterar raio, dreno ou política de aliados exigiria substituir o evento de defesa com risco de duplicar cancelamento de dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura para converter a defesa em AOE ofensivo ou alterar o dreno sem mexer em config/runtime. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`cast contínuo → evento de dano em HIGHEST → interceptação em AABB 3.0 → counterspell/deflexão/captura → dreno de mana e cancelamento se zerar`.

## 9. Concepção de nova magia

Assinatura ocupada: barreira defensiva contínua que cancela dano e intercepta projéteis com dreno de mana por acerto. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `EPIC/3/15.0`, `HOLY_RESOURCE`, `CONTINUOUS`, `100/20/15/0/100`, dreno `base/max(1,power/100)` com metade por supporter, dobra de cast time, AABB `3.0`, constantes de interceptação, cadeia counterspell/deflect/catch, `setMana`/`cancelCasting` e config `150.0 [0,10000]` confirmados no artefato 1.0.1.1.
- ✅ `ForceFieldDefenseEvent.onLivingAttack` em `EventPriority.HIGHEST` e exclusão de owner aliado confirmados.
- ⚠️ `MAX_ACTIVE_EFFECTS/FADE/RIPPLE` pertencem à apresentação; não são parâmetros de dano.
- ⚠️ configuração instalada, mana/cooldown/poder efetivos e comportamento PvP permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, PvP, projétil real ou teste de dreno até zero.
- ⚠️ Universo integral do provider não encerrado; homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: barreira defensiva contínua que cancela dano e intercepta projéteis com dreno de mana por acerto. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
