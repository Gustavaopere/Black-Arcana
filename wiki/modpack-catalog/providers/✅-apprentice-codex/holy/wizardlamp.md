# Wizardlamp

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:wizardlamp` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IClientBlockTargetingSpell`, `IClientBlockTargetCaptureSpell`, `IChargecastStaffbowIncompatibleSpell` |
| Escola | `SchoolRegistry.HOLY_RESOURCE` (Holy) |
| Raridade mínima declarada | `RARE` |
| Níveis declarados | 1 (`setMaxLevel(1)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `0.5 s` |
| Recurso | Mana do Iron's (`baseManaCost=50`, `manaCostPerLevel=0`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.wizardlamp.Wizardlamp` |
| Auxiliares da mesma raiz | `Wizardlamp$WizardlampCastData`, `WizardlampLanternBlock`, `WizardlampLanternBlockEntity`, `BlockRegistry.WIZARDLAMP_LANTERN`, `BlockTargetingHelper`, `ClientBlockTargetingHelper`, `BlockTools.tryPlaceBlockByEntity`, `SoundRegistry.SET_MAGE_LIGHT_TORCH` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("wizardlamp", Wizardlamp::new)` |
| Config | `RARE`, nível 1, cooldown `0.5`, `HOLY_RESOURCE`, `CastType.INSTANT` |
| Construtor | `baseSpellPower=0`, `spellPowerPerLevel=0`, `baseManaCost=50`, `manaCostPerLevel=0`, `castTime=0` |
| Alcance | `getRange() = 6.0`, também retornado por `getClientBlockTargetingRange` |
| Pré-cast | `checkPreCastConditions` resolva posição ou envia `ui.apprenticecodex.cant_place` em action bar |
| Cast data | `WizardlampCastData.position`, serializado em buffer e NBT (`Position`, `long`) |
| Servidor | `findServerPlacePos`: raycast de olhos com `ClipContext.Block.COLLIDER`, `Fluid.NONE`, alcance `6` |
| Colocação | `BlockTools.tryPlaceBlockByEntity(level, entity, placePos, state, Direction.UP)` |
| Bloco | `strength(0.3)`, `noOcclusion`, `SoundType.LANTERN`, `lightLevel=15`, `RenderShape.INVISIBLE`, `WATERLOGGED` |

Bytecode principal: scratch/holy5_evidence/javap1011_holy5.txt (`javap -classpath <JAR> -p -s -c`, 85 classes, 1.956.829 bytes, EXIT=0, SHA-256 `054398E7450EC63C0B7F8B6CCA6973F0A55658D758A227FEE2B9B7B85963C7EB`). Decompilação de apoio: scratch/holy5_sources.txt (55 fontes Vineflower 1.12.0, 480.288 bytes, EXIT=0, SHA-256 `53C0F1D93895026DB5F938107D7B29E56F3A254902C8272BC932DD6001A985FE`; ferramenta SHA-256 `1DFCFE974395734FA467CE620661C7623D05BA83670DE0529B1FBD63FF548B9D`). Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `getEmptyCastData` cria `WizardlampCastData`; `checkPreCastConditions` resolve a posição e a grava em `MagicData` antes do gasto.
2. `onCast` reutiliza a posição do cast data ou refaz `findPlacePos`; sem posição válida, nada é colocado.
3. `findPlacePos` usa captura do cliente (`ClientBlockTargetingHelper.captureRaycastTarget`), alvo pendente validado pelo servidor (`BlockTargetingHelper.getPendingTargetForCustomValidation`) ou raycast de servidor.
4. `findServerPlacePos` usa o bloco acertado quando substituível, ou o vizinho na direção do impacto; `MISS` usa `BlockPos.containing(end)`.
5. `resolveClientPlacePos` limita o deslocamento pedido ao alcance `6` e rejeita vetores degenerados (`<1.0E-8`).
6. `canPlaceAt` exige limites do mundo, bloco substituível e `canSurvive`; o estado final aplica `WATERLOGGED` conforme `Fluids.WATER`.
7. `BlockTools.tryPlaceBlockByEntity` é o gate: somente após aceitação tocam `SoundEvents.WOOD_PLACE` e são emitidas `4` partículas `END_ROD` e `2` `FIREWORK`.
8. A interface `IChargecastStaffbowIncompatibleSpell` declara incompatibilidade com charge cast de staff/bow; nenhuma implementação de runtime foi alterada.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alcance | `6.0` blocos, tanto no cliente quanto no fallback de servidor |
| Origem do raycast | `entity.getEyePosition(1.0F)` |
| Contexto | `ClipContext.Block.COLLIDER`, `ClipContext.Fluid.NONE` |
| Escolha do bloco | `canBeReplaced() ? hitPos : hitPos.relative(hit.getDirection())` |
| `MISS` | `BlockPos.containing(hit.getLocation())` |
| Validação final | `isInWorldBounds`, `canBeReplaced`, `defaultBlockState().canSurvive` |
| Clamp do alvo do cliente | se `offset.lengthSqr() > 36`, reposiciona para `eye + offset.normalize()*6` |
| Direção de colocação | `Direction.UP` passada a `BlockTools.tryPlaceBlockByEntity` |
| Dano / status | N/A — justificativa: criação de bloco, sem `DamageSource` ou efeito |

## 5. Resultado

`baseSpellPower=0` e `spellPowerPerLevel=0`: nenhuma escala de power participa da geometria ou do bloco.
`baseManaCost=50`, `manaCostPerLevel=0`, cooldown `0.5` e cast time `0` são valores declarados; efetivos `NÃO VERIFICADOS`.
`WATERLOGGED` é calculado no momento da colocação a partir do fluido na posição; o estado padrão é `false`.
`FLOATING_OFFSET=0.25` e o deslocamento do shape/collision são propriedades do bloco, não do alcance do feitiço.

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
- Pontos observáveis: alcance `6`, validação `canPlaceAt`, clamp do alvo do cliente, serialização `Position`, `WATERLOGGED` e o gate `tryPlaceBlockByEntity`.
- O bloco e o block entity pertencem à mesma raiz semântica; não são novos feitiços.
- Nenhum hook mutador foi homologado; a incompatibilidade com charge cast é declaração de interface, não implementação de runtime.
- Sem dano, cura, invocação de entidade ou debuff (`N/A` com justificativa: fluxo de colocação de bloco).

## 7. Possibilidades de perks

| Spell power | `0 + 0*(level-1)` declarado; nenhuma escala consumida |
| Mana | `50 + 0*(level-1)` declarado; efetivo `NÃO VERIFICADO` |
| Cooldown | `0.5` s declarado; efetivo `NÃO VERIFICADO` |
| Cast time | `0` ticks, coerente com `INSTANT` |
| Alcance | `6.0` blocos |
| Partículas | `4` `END_ROD` e `2` `FIREWORK`, somente após colocação aceita |
| Bloco | luz `15`, força `0.3`, offset visual/colisão `+0.25Y` |

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

1. `SpellRegistry` registra `wizardlamp`; a raiz implementa três interfaces de targeting/cliente.
2. `checkPreCastConditions` valida e congela a posição no cast data antes da execução.
3. `onCast` recupera a posição e monta o estado do bloco com `WATERLOGGED` adequado.
4. `BlockTools.tryPlaceBlockByEntity` autoriza a colocação; falha impede som e partículas.
5. `WizardlampLanternBlock` fornece iluminação, render invisível e colisão deslocada; o block entity acompanha o bloco.
6. Bloco, block entity e cast data pertencem à mesma raiz, sem contagem dupla.

## 9. Concepção de nova magia

Feitiço instantâneo de colocação de lanterna flutuante com validação de alvo no cliente e no servidor. A ficha distingue a posição pedida do cliente, o clamp por alcance e o gate real de colocação. Nenhuma modificação de mundo fora da colocação validada é atribuída ao feitiço.

## 10. Verificação e pendências

Bytecode SHA-exato confirma `wizardlamp`, `0/0/50/0/0`, cooldown `0.5`, alcance `6.0`, constantes `1.0E-8`, `0.1`/`0.01`/`0.02` das partículas e as três interfaces implementadas. O JAR contém o bloco e o block entity na mesma raiz. Config efetiva, QA físico, hook mutador e universo integral permanecem `NÃO VERIFICADOS`.

## Localizadores para Codex — resumo operacional

Feitiço instantâneo de colocação de lanterna flutuante com validação de alvo no cliente e no servidor. A ficha distingue a posição pedida do cliente, o clamp por alcance e o gate real de colocação. Nenhuma modificação de mundo fora da colocação validada é atribuída ao feitiço.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
