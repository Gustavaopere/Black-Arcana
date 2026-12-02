# Divergência de artefato físico — Alex's Mobs Continued 2.3.0

Data da auditoria: 2026-11-29. Escopo: divergência registrada entre a versão
registrada na modlist e o JAR fisicamente instalado. **Não** certifica o 2.3.0,
**não** transporta valores de configuração entre versões e **não** altera o
universo semântico nem o denominador do provider.

## Identidade das duas fontes

| Fonte | Versão | Artefato | SHA-1 | SHA-256 |
|---|---|---|---|---|
| modlist do sibling `main@55d8baa`, linha física #21 | `2.1.13` | `alexsmobs-2.1.13-neoforge+1.21.1.jar` | `50ddafdf3d12b33331e4eecb4ab514ae451baadd` | `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` |
| instalação local autorizada por `MODS_PATH.txt` | `2.3.0` | `alexsmobs-2.3.0-neoforge-1.21.1.jar` | `334e83466ebbe1f9261cbe0a313066142c283472` | `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898` |

O JAR instalado tem `27.476.475` bytes, `5.606` entradas ZIP e `1.279`
classfiles. `META-INF/neoforge.mods.toml` declara `modId = "alexsmobs"`,
`version = "2.3.0"`, `minecraft [1.21.1]`, `neoforge [1,)` e `codxlib [1.6.0,)`
como dependência obrigatória. A modlist continua registrando `2.1.13`; a
instalação física divergente é registrada aqui, sem escolha silenciosa.

## Comandos reproduzíveis

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\alexsmobs-2.3.0-neoforge-1.21.1.jar'
Get-FileHash -LiteralPath $jar -Algorithm SHA1
Get-FileHash -LiteralPath $jar -Algorithm SHA256
py -3 -c "import zipfile; z=zipfile.ZipFile(r'$jar'); n=z.namelist(); print(len(n), sum(x.endswith('.class') for x in n))"
& 'C:\Program Files\Java\jdk-21.0.12\bin\javap.exe' -classpath $jar -p -s -c com.github.alexthe666.alexsmobs.item.ItemMysteriousWorm
```

O JAR foi tratado como dados: nenhuma entrada foi executada, movida ou
modificada; dumps e recursos foram gravados apenas em `scratch/`.

## Continuidade observada nos métodos que determinam as duas raízes

Os offsets abaixo são do JAR físico 2.3.0 e coincidem com os offsets já selados
pela auditoria 2.1.13 das fichas. Isso é continuidade de contrato nos pontos
auditados, **não** prova de equivalência binária integral entre as versões.

| Classe / método | Offsets 2.3.0 relevantes | Contrato observado |
|---|---|---|
| `MessageTransmuteFromMenu$Handler.lambda$handle$0` | `getSender @1`; `isClientSide @8`; `getId @24`; `playerId @28`; `if_icmpne @31`; `containerMenu @35`; `instanceof MenuTransmutationTable @38`; `ifeq @41`; `choice @55`; `transmute @58` | intenção C2S com checagem de ID e tipo de menu antes do settlement |
| `AMNeoNetwork$1` | `enqueueWork @4`; `getSender @1/@10/@17`; `isClientSide @9` | contexto derivado de `IPayloadContext`; `setPacketHandled` é no-op na implementação concreta |
| `MenuTransmutationTable.clickMenuButton` | `sendMSGToServer @22` | cliente envia `playerId` e `choice`; não decide o resultado |
| `MenuTransmutationTable.transmute` | guards `@47/@54/@61/@71/@78/@87/@97`; `ratio @26–38`; `floor @108`; `max(1, …) @119`; `setCount @122`; `Slot.set @131`; `giveExperienceLevels @138`; `postTransmute @149` | ordem de efeitos e fórmula de quantidade preservadas; custo lido de `AMConfig.transmutingExperienceCost` |
| `TileEntityTransmutationTable.postTransmute` e ciclo de tick | `postTransmute @50`; `totalTransmuteCount @79`; agendamento `@114`; `getPlayerByUUID @25`; `randomizeResults @79`; limpeza `@84` | reroll diferido e dependente da presença do jogador no tick |
| `BlockTransmutationTable.explodeOnDestroy` | gate `@0/@3`; `3.0f @35`; `ExplosionInteraction.BLOCK @39`; `Level.explode @42` | efeito secundário condicionado a `AMConfig.transmutingTableExplodes`, sob autoridade do provider |
| `ItemMysteriousWorm.onEntityItemUpdate` | `voidWormSummonable @0/@3`; dimensão `@20/@29`; `Y < -60 @33/@36/@40`; `isRemoved @43/@47`; `kill @51`; `setSegmentCount @108`; `setXRot @115`; `setBaseMaxHealth @130`; `isClientSide @137/@140`; advancement `@176–191`; `addFreshEntity @200`; retorno `false @204/@205` | raiz de invocação condicional preservada; consumo do item precede o guard de lado servidor |
| `EntityVoidWorm.finalizeSpawn` | `setSegmentCount(25 + random.nextInt(15)) @1–15`; `setXRot(0.0f) @19–20`; `setBaseMaxHealth(AMConfig.voidWormMaxHealth, true) @24–28` | inicialização do boss observada neste método; `setXRot(-90.0f)` e `updatePostSummon=true` pertencem a `ItemMysteriousWorm.onEntityItemUpdate` (linha acima), não a este método |

Fingerprints de classfile do artefato 2.3.0 estão em `scratch/alexs-mobs-230-evidence/CLASS-FINGERPRINTS.md`
(fora do repositório). Exemplos: `MenuTransmutationTable.class` SHA-256
`e4f3700261fe9bbb0a8895359dc98739337595cb07b3c0fe0a9480f6de4d5e76`;
`ItemMysteriousWorm.class` SHA-256
`83a8c485b19d8172d1d767103ad36542375e114cfc10b2a5a474de7af3df1307`;
`MessageTransmuteFromMenu$Handler.class` SHA-256
`b2ebdc3a88d6aecf68290ae2376fa4c3ee8885b3aff71260cbf0b4986f199146`.

## Valores de release 2.3.0 — declarados, não efetivos

`AMConfig.refresh` lê `CommonConfig` e publica, entre outros:
`voidWormSummonable=true`, `voidWormSpawnDimensions=[minecraft:the_end]`,
`voidWormMaxHealth=160.0`, `transmutationBlacklist=[minecraft:beacon]`,
`limitTransmutingToLootTables=false`, `transmutingTableExplodes=false`,
`transmutingExperienceCost=3`, `transmutingWeightAddStep=3.0` e
`transmutingWeightRemoveStep=4.0`. São **defaults da versão 2.3.0**, não
valores da configuração implantada e não valores transportados para a
certificação 2.1.13. A config vigente do pack permanece `NÃO VERIFICADA`.

Recursos 2.3.0 também foram lidos como dados:
`data/alexsmobs/recipe/transmutation_table.json`,
`data/alexsmobs/capsid_recipes/mysterious_worm.json` (`time: 120`),
loot tables `gameplay/transmutation_table_common|uncommon|rare.json` e os
advancements de transmutação/Void Worm. Eles corroboram a cadeia de aquisição,
sem criar novas identidades semânticas.

## Limites

- Certificação individual permanece ancorada no artefato 2.1.13 indicado pela
  modlist; este dossiê apenas registra a divergência física e a continuidade
  observada nos pontos auditados do 2.3.0.
- `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`,
  `perk_certification=NOT_CERTIFIED`, `NO_MUTATION`.
- Replay, atomicidade, sessão/mesa, config implantada, concorrência e
  save/restart permanecem pendências de integração/QA de nível 3.
- Universo integral do provider não foi fechado; nenhuma alteração de
  denominador semântico decorre deste documento.


## Retomada diferencial — 02/12/2026

A modlist publicada mantém #021 em 2.1.13; a evidência de instalação 2.3.0 acima é preservada, não relida localmente nesta sessão. A [release 2.3.0 NeoForge 1.21.1 no Modrinth](https://modrinth.com/project/kYIaHHfw/version/W1GpuQLg) fornece a coordenada `maven.modrinth:kYIaHHfw:W1GpuQLg`; confirma mudanças de spawn, comportamento de mobs aquáticos e domesticação, e a correção de cópia de equipamento do Mimicube. Changelog não comprova equivalência dos contratos das três ações. O terminal não resolve api.modrinth.com; uma única coleta CI é necessária para confrontar os dois artefatos pelos hashes/tamanhos registrados.

Recorte: três raízes existentes (Dimensional Carver, Item Transmutation, Void Worm Summoning), seus consumidores materiais e nove candidatos de combate/mobilidade antes excluídos da métrica estritamente mágica: Blood Sprayer, Enderiophage Rocket, Hemolymph Blaster, Pocket Sand, Shield of the Deep, Squid Grapple, Stink Ray, Tendon Whip, Vine Lasso. O [inventário histórico](INTERACTION-DISPOSITION-2.1.13.md) comprova a origem desta seleção, não o fechamento do universo 2.3.0. A seleção de candidatos não cria nove novos casts nem certificações.

[Coleta diferencial read-only](../../../../docs/qa/alexsmobs_230_differential.py) reutiliza ClassReader/javap já auditados, fixa identidade dos dois ZIPs, compara roster de classes/recursos, fingerprints e projeções de métodos relevantes. Igualdade de classfile isolado ou de Code SHA não prova equivalência transitiva (constant pool, recursos, config e consumidores podem divergir); os deltas orientam a análise causal, sem promoção automática. [Workflow](../../../../.github/workflows/alexsmobs-230-differential.yml). Resultado CI e interpretação ainda pendentes. Preservar 3/3 contratos estáticos históricos, sem alterar denominador nem ledger até haver prova individual. `NO_MUTATION`, `NOT_VERIFIED`, `NOT_TESTED`.
