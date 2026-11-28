# Mage Light

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:mage_light` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IClientBlockTargetingSpell`, `IChargecastStaffbowIncompatibleSpell`; torre, block entity e sync de config pertencem à raiz |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `0.5 s` |
| Recurso | Mana do Iron's (`baseManaCost=20`, `manaCostPerLevel=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.magelight.MageLight` |
| Auxiliares da mesma raiz | `MageLightCastProfile`, `MageLightCastContext`, `MageLightTorchBlock`, `MageLightTorchBlockEntity`, `MageLightConfigState`, `MageLightServerConfig`, `SyncMageLightConfigPacket`, `LuminousDeviceServerConfig` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("mage_light", MageLight::new)` |
| Config | `UNCOMMON`, nível 1, cooldown `0.5`, `HOLY_RESOURCE`, `CastType.INSTANT` |
| Coeficientes | <init>: `baseSpellPower=100`, `spellPowerPerLevel=25`, `baseManaCost=20`, `manaCostPerLevel=0`, `castTime=0` |
| Alcance | `max(0, min(8.0F * getSpellPower / 100, configuredMaxRange))`; servidor lê `ApprenticeCodexServerConfig.mageLightMaxRange()`, cliente lê `MageLightConfigState.maxRange()` |
| Config de alcance | `MageLightServerConfig.define`: default `32.0`, faixa `[1.0,64.0]`; `MageLightConfigState.set` clampa `[1.0,64.0]` |
| Sync | `SyncMageLightConfigPacket` chama `MageLightConfigState.set(maxRange)` no handler cliente |
| Perfil | `MageLightCastProfile.normalRange`, `effectiveRange=max(normal, requested)`, `manaCostAt(distance)=ceil(base*max(1,distance/normal))`, cap `2.147483647E9` |
| Extensão | `LuminousDeviceServerConfig` declara `mageLightExtendedRange` default `32.0`, faixa `[0.0,64.0]` |
| Colocação | `BlockTools.tryPlaceBlockByEntity(..., BlockRegistry.MAGE_LIGHT_TORCH, Direction.UP)`; partículas `4` END_ROD e `2` FIREWORK |

Bytecode principal: scratch/holy6_evidence/javap1011_holy6.txt (`javap -classpath <JAR> -p -s -c`, 43 classes, 809.552 bytes, EXIT=0, SHA-256 `AE1AD1AD6FEF26DF2180D4347F3A1857839BC3DB4367ACD62796A88061BF46A8`, SHA-1 `0D471FA494EA290D3371086D30FD10380046C4F0`). Bytecode auxiliar: scratch/holy6_evidence/javap1011_holy6_aux.txt (`javap -classpath <JAR> -p -s -c`, 13 classes, 423.389 bytes, EXIT=0, SHA-256 `CBA936B80D02013550229D851BBD12808472BC9A3DB69354D86B113CB69631FC`, SHA-1 `299508128DF82ECFE8F65379DCBDB2C54B11CF1D`). Configuração: scratch/holy6_evidence/javap1011_holy6_config.txt e `javap1011_holy6_config3.txt` (EXIT=0; SHA-256 `8A2FBC2C8C0D4C53452E782C7B3F918A7CD5216CE872E54B6FF79D984E298BB3` e `E6367E6BE468B1B9E46EE792FA3D1478DF0A5A334418C470E3FCE225FC5DE100`). Wiring: scratch/holy6_evidence/javap1011_holy6_wiring.txt (`javap ... -p -s -c`, 256.747 bytes, EXIT=0, SHA-256 `AA7F43F534BEC905AB47D88E7E52048E23B04F424BA52BBBBDCB527E2A9D1242`) e `javap1011_holy6_mixin_v.txt` (`javap ... -p -s -c -v`, 102.475 bytes, EXIT=0, SHA-256 `6A212BE5054C333AAE47814C63F9FC4D4AFBF67AB17858BC16AA5DCC73B01313`). Decompilação de apoio: scratch/holy6_sources.txt (29 fontes Vineflower 1.12.0 das seis raízes e auxiliares, 4.604 linhas, 210.099 bytes, EXIT=0, SHA-256 `01625857F5A416DFC683F8A03AA57C31DECA93097C02BDEF794FF4F00EDC134F`, SHA-1 `689DF3860239D834DC6E76A96EB13F22D7ADEC9C`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` usa `MageLightCastContext.targetFor(entity)` ou `resolveCastTarget` com `getNormalRange`, grava `MageLightCastData.position` e retorna falha com action bar quando não há alvo.
2. `resolveCastTarget` valida alvo pendente do cliente com limite `min(range, BLOCK_INTERACTION_RANGE + 1.0)` ou faz `level.clip` de `COLLIDER`/`NONE` a partir do olho.
3. `validatePlacement` exige `MageLightTorchBlock.defaultBlockState().canSurvive(level, placePos)`.
4. `onCast` reusa a posição salva, tenta `tryPlaceBlockByEntity` com `Direction.UP`, toca `WOOD_PLACE` e emite partículas no servidor.
5. O alcance efetivo é limitado pela config de servidor sincronizada ao cliente; ` MageLightCastProfile.extendsRange()` usa tolerância `1.0E-6`.
6. A torre possui `lightLevel=15`, `strength=0.0`, `noCollission`, `noOcclusion`, `RenderShape.INVISIBLE` e voxel `Block.box(6,4,6,10,16,10)`.
7. `MageLightCastData` serializa `PositionX/Y/Z` em NBT e `BlockPos` no buffer; `reset()` limpa a posição.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | Bloco válido para colocação da tocha dentro do alcance calculado |
| Filtro | `MageLightCastContext` ou `resolveCastTarget`, `canBeReplaced`, `canSurvive` e `tryPlaceBlockByEntity` |
| Geometria | raycast de olho com `ClipContext.Block.COLLIDER`, `Fluid.NONE`, largura padrão; voxel da torre `6/4/6–10/16/10` |
| Alcance | `max(0, min(8*power/100, configuredMaxRange))`, config `[1.0,64.0]` |
| Dano / tipo de dano | N/A — justificativa: a magia coloca bloco e não cria `DamageSource` |
| Tempo | `castTime=0`, `CastType.INSTANT`, cooldown declarado `0.5` s |
| Persistência | bloco + `BlockEntity` no mundo; `MageLightCastData` serializa apenas a posição |

## 5. Resultado

- Efeito primário é placement de bloco luminoso; não há dano, status ou projétil.
- `MageLightCastProfile` é produtor de custo por distância; `baseManaCost=20` é declarado e o custo efetivo depende do poder/config reais.
- `IChargecastStaffbowIncompatibleSpell` e o contexto de dispositivo luminoso são integrações provider-owned, não hooks mutadores demonstrados.
- Sem invocação de entidade ou AOE (`N/A` com justificativa: uma posição de bloco é resolvida por cast).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `100 + 25*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Alcance normal | `max(0, min(8*power/100, configuredMaxRange))` blocos |
| Config de alcance | default `32.0`, faixa `[1.0,64.0]`; cliente sincronizado e clampado |
| Extensão de item | `mageLightExtendedRange` default `32.0`, faixa `[0.0,64.0]` |
| Mana por distância | `ceil(20 * max(1, distance/normalRange))`, cap `2.147483647E9`; efetivo **NÃO VERIFICADO** |
| Cooldown | `0.5` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `0` ticks, coerente com `CastType.INSTANT` |

## 7. Possibilidades de perks

- **A — atributo nativo:** alcance responde a `getSpellPower`; o limite vem de config sincronizada.
- **B — ponto de chamada verificado:** `SyncMageLightConfigPacket` atualiza `MageLightConfigState` no cliente; isso prova sincronização, não hook mutador externo.
- **C — adapter condicionado:** mudar o raycast, o custo por distância ou a geometria da torre exigiria substituir a raiz e o bloco com risco de duplicar placement. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura para transformar o placement em área ou alterar a config em runtime sem mexer no pacote/estado. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`checagem de alvo → raycast/canSurvive → MageLightCastData posicionado → cast instantâneo → tryPlaceBlockByEntity → tocha luminosa e partículas`.

## 9. Concepção de nova magia

Assinatura ocupada: luz posicionável por raycast com alcance escalado por poder e custo por distância. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/1/0.5`, `HOLY_RESOURCE`, `INSTANT`, `100/25/20/0/0`, fórmula de alcance, config `32.0 [1,64]`, sync via pacote, `MageLightCastProfile`, extensão `32.0 [0,64]`, placement, voxel/light da torre e serialização confirmados no artefato 1.0.1.1.
- ✅ `IClientBlockTargetingSpell` e `IChargecastStaffbowIncompatibleSpell` confirmados na assinatura da classe.
- ⚠️ `MageLightConfigState.maxRange()` é estado cliente; o valor efetivo depende do pacote recebido e da config instalada.
- ⚠️ cooldown, mana, nível, poder e custo por distância efetivos permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, placement real, sync real ou teste de dispositivo luminoso.
- ⚠️ Universo integral do provider não encerrado; homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: luz posicionável por raycast com alcance escalado por poder e custo por distância. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
