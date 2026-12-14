# Ars Creo 5.4.0 — evidência estática do JAR instalado

Status: `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY / NO_MUTATION / RUNTIME QA NOT TESTED`

Este documento é evidência documental própria, produzida por inspeção read-only. Não copia código nem assets do provider. Ele complementa — não substitui — a [matriz causal](PERK-CAUSAL-ENGINEERING-MATRIX-5.4.0.md) e a [auditoria técnica](TECHNICAL-AUDIT.md), que são source-pinned.

[Revisão do Nível 2 e inventário reproduzível](EXACT-5.4.0-N2-SCOPE.md) de 14/12/2026. A prova física de novembro foi preservada. Os offsets abaixo foram reconciliados com o JAR de distribuição de mesmo SHA-256.

## 1. Identidade do artefato

- Artefato físico autorizado: `ars_creo-1.21.1-5.4.0.jar` (diretório lido de `MODS_PATH.txt` no workspace; nada foi modificado).
- SHA-1: `22a6afd4fbe76354acc9c1ba076c89a94d120d94`.
- SHA-256: `50f0fe5c5f855151c1482c1772ea94c2eaadc2b0c85c963bb9aeb421fc801e4f`.
- Tamanho: `95.973` bytes.
- Mod ID: `ars_creo`; versão runtime `5.4.0`; Minecraft/loader: `1.21.1` / NeoForge.
- Modlist física atual do sibling: `PROJECT-INSTRUCTIONS/modlist/Magic + Technology/✅-ars-creo v5.4.0.md`, ordem física #42, com o mesmo SHA-1. A modlist descreve 8 blocos/8 BEs; o registro exato do JAR/source contém 1 bloco/1 BE (`ars_creo:starbuncle_wheel`). A divergência está registrada em `README.md` e não foi resolvida por escolha silenciosa.
- Source pin: `baileyholl/Ars-Creo@6a99d36fab441653478fc49de8f28164f0894eb2`, commit `5.4.0` (24/05/2026). `gradle.properties` nesse revision declara `mod_version=5.4.0`, `mod_id=ars_creo`, `mc_version=1.21.1`.
- Hosts declarados pela modlist: Ars Nouveau `5.14.0`, Create `6.0.10`. A compatibilidade efetiva de ABI/runtime com esses hosts permanece **NÃO VERIFICADA**.

Comandos reproduzíveis (substituir `<JAR>` pelo caminho autorizado):

```powershell
Get-FileHash <JAR> -Algorithm SHA1
Get-FileHash <JAR> -Algorithm SHA256
(Get-Item <JAR>).Length
jar tf <JAR> | Select-String 'com/hollingsworth/ars_creo/.*\.class'
javap -classpath <JAR> -p -c <classe.fully.qualified>
```

Os offsets abaixo são do `javap -p -c`; não são source lines. Os dumps ficaram apenas em `scratch/` e não são versionados.

## 2. Classes presentes no JAR e mapeamento das sete famílias

| Família certificada | Classes inspecionadas no JAR | Achado material com offset `javap` |
|---|---|---|
| Moving Spell Turrets | `ITurretBehavior`, `BasicTurretBehavior`, `TimerTurretBehavior`, `EnhancedTurretBehavior`, `ContraptionCaster`, `ContraptionUtils`, `CreateCompat` | `ITurretBehavior.castSpell`: `ANFakePlayer` em 37; `spell_caster`/`Spell.isValid()` em 72/94; `ContraptionCaster` em 126; `removeSourceFromContraption` em 144; fallback `SourceUtil.hasSourceNearby`/`takeSourceMultipleWithParticles` com `bipush 6` em 152/159/171/178; `MethodProjectile` em 190; `MethodTouch` em 235; `EntityProjectileSpell.shoot(...,0.4f,0)` com argumento em 198 e chamada em 202. `ContraptionCaster.getCasterType` devolve `CasterType.OTHER` em 0; `expendMana` é apenas `return` em 0. `TimerTurretBehavior.tick`: `isClientSide` 21, salto em 24, `time>0` 28, `getGameTime()` 32, `lrem` 37, comparação 40. `EnhancedTurretBehavior.visitNewPosition` chama `castSpell` em 13; `BasicTurretBehavior.handlePlayerInteraction` chama em 125. `CreateCompat.setup` registra Basic/Timer/Enchanted/Source Jar/Portal/Ritual como behaviors; Rotating aparece somente nos registros de Display Source, sem behavior de cast/movimento nesse `setup`. |
| Source on contraptions | `ContraptionSource`, `SourceJarInfo`, `CreativeSourceJarInfo`, `SourceJarBehavior`, `SourceUtilMixin`, `CreateCompat` | `SourceJarInfo`: NBT `SourceJarTile.SOURCE_TAG` em 10, `getInt` em 13; `sipush 10000` em 20; `getTransferRate()` retorna `maxSource`. `CreativeSourceJarInfo`: `int 1000000` em 6; `removeSource`/`addSource` não debitam. `ContraptionSource.lambda$getTransferRate$0` usa `Math.max` em 8; `hasInfiniteSource` itera em 13 e `lambda$hasInfiniteSource$6` detecta `CreativeSourceJarInfo` por `instanceof` em 8. `SourceUtilMixin.contraptionInfiniteSource`: `instanceof ContraptionSource` 2, `hasInfiniteSource()` 17, estorno de `takenFrom` via `ISourceTile.addSource` 87, `setReturnValue(List.of(...))` 103; variante booleana em 17/29. `SourceJarBehavior.addIfMissing`: guarda `isClientSide` em 28, `SourceManager.getSetForLevel` em 42 e `addInterface` em 123; `stopMoving` remove em 100. |
| Moving Portals | `PortalBehavior`, `PortalBehavior$PortalData`, `CreateCompat` | `PortalBehavior.handleEntity`: lê `warpPos`/`dimID`, chama `PortalTile.getServerLevel` em 59/82 e `PortalTile.teleportEntityTo` em 70; feedback se retorno não nulo e segundo nível resolvido. `entity.fallDistance = 0` em 198, exceto retornos em 24 e 92. `visitNewPosition` e `tick` têm guarda `isClientSide` e consultam células locais; `handleEntity` é reutilizado nos callbacks de colisão. |
| Moving Rituals | `RitualBehavior`, `RitualBehavior$RitualData`, `CreateCompat` | `RitualBehavior`: `setTemporaryData` carrega `ritualID` em 8; `onEnd` em 157; `writeToTag` em 200/350; `getGameTime()` 220, `long 5l`/`lrem` 223/226; `new AABB(BlockPos).inflate(dconst_1)` 241/245; `SourceUtil.takeSourceMultipleWithParticles` em 326 com alcance `bipush 6` em 322; `AbstractRitual.tryTick` em 346; `canConsumeItem`/`onItemConsumed` em `tryBurnStack` nos offsets 20/28. `onEnd`/`tryTick` não são protegidos por um guard geral `!isClientSide` no próprio método. |
| Potion Jar fluid bridge | `PotionTank`, `CreateCompat` | Construtor: `getMaxFill()` 2 e `ldc2_w 2.5d` 6. `isFluidValid` exige `DataComponents.POTION_CONTENTS` e `PotionJarTile.canAccept`. `getFluid` chama `PotionFluidHandler.getFluidFromPotion`. `getFluidAmount`: `2.5d` em 8. `fill`: `0.4d`/`Mth.ceil` em 106/110 e 153/157; `drain`: `0.4d`/`Mth.ceil` em 48/52. Os limites de `PotionJarTile` 5.14.0 constam na ficha de poções, nenhum teste de conservação foi executado. |
| Starbuncle Wheel | `StarbuncleWheelTile`, `StarbuncleWheelBlock`, `CreoConfig`, `ModBlockRegistry`, `CreateCompat` | `CreoConfig` static block: `wheelBaseSpeed=16` em 16, `wheelMaxSpeed=24` em 35, `wheelStressCapacity=16.0d` em 54. `StarbuncleWheelTile.findGoldBlock`: `Direction.getClockWise()` 45, `Tags.Blocks.STORAGE_BLOCKS_GOLD` 54, bônus em 63, base em 75; UP/DOWN/level nulo vão para base. `onLoad` chama `findGoldBlock` em 5 e `updateGeneratedRotation` em 9; `getGeneratedSpeed` usa `convertToDirection` em 17. Não há busca de entidade Starbuncle viva nessa classe. |
| Create Display Sources | `CreateCompat`, `TurretDisplaySource`, `SourceJarDisplaySource` | `CreateCompat.<clinit>` carrega `ars_creo` em 3, `turret` em 14 e `source_jar` em 30. Os registros são em 21 e 37. `TurretDisplaySource` lê `SpellCaster.getSpell()` em 33 e usa chaves `ars_creo.display_source.turret.no_spell`, `.spell_name`, `.spell`, `.not_enough_space`; `SourceJarDisplaySource` usa `ars_creo.display_source.source_count`, `getSource()` em 35, `Stream.empty()` em 21 e `provideText` lê `maxRows()` em 1. Nenhum corpo dessas classes chama `spell.cast`, `takeSource`, teleporte ou ritual. |

## 3. Grau de evidência e limites

- Grau aplicado às sete fichas: `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`. O source revision fixa a autoria/causalidade; o SHA-1/SHA-256 fixa a identidade do artefato físico. O `javap` confirma que os pontos materiais listados estão presentes nos bytes do JAR instalado.
- Não se afirma equivalência byte-a-byte entre todo o source e todo o JAR, nem paridade integral de todos os métodos, CFG, resources ou networking. Onde o source e o bytecode foram confrontados nos pontos acima, não houve divergência material.
- `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`.
- Configuração efetiva do pack, Ars `5.14.0`/Create `6.0.10`, servidor dedicado, cliente e Survival permanecem pendentes. Possíveis perdas de Source em `castType` não suportado, arredondamento de poções e execução cliente de ritual são hipóteses de QA, não comportamento observado em execução.
- A prova de escopo de dezembro fecha as sete famílias de integração. Não há glyph/registro mágico próprio no JAR examinado; 0 IDs novos. O inventário de 8 blocos da modlist é divergência editorial histórica já registrada, não base para contagem.

## 4. Inventário do recorte e denominador

As sete famílias certificadas têm os seguintes IDs de ficha no ledger:

1. `✅-ars-creo/systems/contraption-source-provider.md`
2. `✅-ars-creo/systems/display-sources.md`
3. `✅-ars-creo/systems/moving-portals.md`
4. `✅-ars-creo/systems/moving-rituals.md`
5. `✅-ars-creo/systems/moving-spell-turrets.md`
6. `✅-ars-creo/systems/potion-jar-fluid-bridge.md`
7. `✅-ars-creo/systems/starbuncle-wheel.md`

**Alteração de denominador documentada (29/11/2026):** os índices canônicos detectavam seis fichas porque `check_perk_ready_indexes.py::is_card()` exclui nomes iniciados por `source-` (`IGNORED_NAME`/prefixo `source-`), embora `README.md` e a matriz de engenharia já declarassem sete famílias. A ficha `systems/source-on-contraptions.md` foi renomeada, sem alterar ferramentas ou regras, para `systems/contraption-source-provider.md`: ela documenta comportamento provider-owned independente (`ContraptionSource`, `SourceJarBehavior`, `SourceUtilMixin`) e não é diretório de código-fonte. Denominador anterior: **6 fichas detectadas, 0 certificadas**. Novo: **7 fichas detectadas, 7 certificadas**. O link da matriz foi atualizado e nenhuma outra referência ao nome antigo permanece no checkout. O provedor **não** é declarado de universo fechado: trata-se do recorte observado de sete famílias de bridge, com +0 glyphs/IDs mágicos próprios.
