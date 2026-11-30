# Bloodlines 3.0.9 — contratos estáticos SHA-exatos das ações Gravebound

**Escopo:** 12 classes `IAction` registradas no JAR físico SHA-exato; **11 certificadas** como contrato técnico estático de nível 2 e **1 registrada mas `EXCLUÍDA`** da contagem semântica. **+0 novas identidades:** as 12 já estavam provadas como `COUNTED_EXACT` no [dossiê de registro](EXACT-BINARY-PLAYER-ACTIONS-3.0.9.md). Este lote não altera o denominador semântico de 28 ações alcançáveis; apenas converte 11 fichas de `COUNTED_SOURCE_PINNED` para contrato estático certificado. Números abaixo são **defaults declarados** em `HunterBloodlinesConfig.<clinit>`/`CommonConfig.<clinit>`, não valores de `config/` implantado, custo debitado ou gameplay observado.

## 1. Artefato, proveniência e reprodutibilidade

- Artefato físico autorizado: `bloodlines-1.21-3.0.9.jar`, **849,399 bytes**.
- SHA-1 `b14ff359c7530c0e40ca289cc023bd1c19a070af`; SHA-256 `bfe0554df759a68d4603e23f05838adf812e8368a2e78d2ffa9b5645a761b1fc` — idênticos ao publicador e à modlist física `neoforge-rpg-skilltree@9e6436edb0049a8dcc4e47165db0f6850e5efa68`, posição #81. Sem escolha silenciosa de versão.
- Mod ID `bloodlines`, versão runtime `3.0.9`, NeoForge/Minecraft `1.21.1`; source pin `TheDrOfDoctoring/bloodlines@c8fd517d204d09dfcb9a544c17d7df87755eaa5c`; requer Vampirism `1.10.13`.
- Arquivos lidos: apenas o JAR como dados. Nenhum JAR, config, save, launcher ou instalação foi modificado; nenhum código do mod foi executado.

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\bloodlines-1.21-3.0.9.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
javap -classpath $jar -p -c -constants com.thedrofdoctoring.bloodlines.config.HunterBloodlinesConfig
javap -classpath $jar -p -c -constants com.thedrofdoctoring.bloodlines.config.CommonConfig
javap -classpath $jar -p -c -constants com.thedrofdoctoring.bloodlines.skills.actions.BloodlineActions
javap -classpath $jar -p -c -constants com.thedrofdoctoring.bloodlines.skills.actions.hunter.gravebound.<Classe>
```

Os offsets abaixo são do `javap -p -c -constants`, não linhas de source. Os dumps completos ficaram apenas em `scratch/bloodlines-evidence/javap-gravebound/` e não são versionados.

## 2. Cadeia de registro e inventário do recorte

`Bloodlines` → `BloodlineActions.ACTIONS` (`DeferredRegister` com `Keys.ACTION`, namespace `bloodlines`) → 12 `DeferredHolder`s Gravebound. O dump de `BloodlineActions` contém os 12 IDs literais; `GraveboundSoulAction` é a superclasse e **não** é uma identidade registrada adicional. As 11 ações certificadas são as fichas `actions/gravebound-*.md` com exceção de `gravebound-crit-action.md`.

`bloodlines:gravebound_crit_action` (`GraveboundCritStrikeAction`, field `GRAVEBOUND_SORCEROUS_STRIKE`) permanece **registrada, mas `EXCLUÍDA`**: o skill node não está conectado à árvore Gravebound configurada nem aos quatro grants default por rank, logo não há aquisição normal comprovada. O bytecode confirma `sorcerousStrikeDuration=10` e `sorcerousStrikeCooldown=90` (offsets 57 e 116 do dump da classe) e **não** referencia `sorcerousStrikeWitherDuration`; o campo `sorcerousStrikeWitherDuration=8` existe em `HunterBloodlinesConfig` (offset 716), mas a implementação usa `sorcerousStrikeDuration` — divergência estática preservada da auditoria source-pinned, sem promover a ação ao denominador.

## 3. Contratos declarados e marcadores observados

| Estado | ID | Classe | Defaults declarados | Marcadores no bytecode |
|---|---|---|---|---|
| ✅ contada | `bloodlines:gravebound_devour_soul_action` | `GraveboundDevourSoulAction` | `devourSoulCooldownsSeconds`=LISTA_POR_RANK | — |
| ✅ contada | `bloodlines:gravebound_soul_infusion_action` | `GraveboundSoulInfusionAction` | `soulInfusionSoulRequirement`=`4`<br>`soulInfusionCooldown`=`30`<br>`soulInfusionDuration`=`10` | MobEffectInstance |
| ✅ contada | `bloodlines:gravebound_lingering_devour` | `GraveboundLingeringDevourAction` | `lingeringDevourSoulCost`=`2`<br>`lingeringDevourDuration`=`30`<br>`lingeringDevourCooldown`=`250` | MobEffectInstance |
| ✅ contada | `bloodlines:gravebound_soul_claiming` | `GraveboundSoulClaimingAction` | `soulClaimingDuration`=`20`<br>`soulClaimingCooldown`=`3000` | — |
| ⛔ EXCLUÍDA (+0) | `bloodlines:gravebound_crit_action` | `GraveboundCritStrikeAction` | `sorcerousStrikeDuration`=`10`<br>`sorcerousStrikeCooldown`=`90` | — |
| ✅ contada | `bloodlines:gravebound_mist_form_action` | `GraveboundMistFormAction` | `reducedMistFormSoulRequirement`=LISTA_POR_RANK<br>`mistFormSoulRequirement`=LISTA_POR_RANK<br>`mistFormFlightSpeed`=`0.014999999664723873d`<br>`mistFormDuration`=`20`<br>`reducedMistFormCooldown`=`30`<br>`mistFormCooldown`=`90` | playSound, getSouls |
| ✅ contada | `bloodlines:gravebound_end_mist_form_action` | `GraveboundForceEndMistFormAction` | — | — |
| ✅ contada | `bloodlines:gravebound_phylactery_teleport_action` | `GraveboundPhylacteryTeleportAction` | `phylacteryTeleportMistFormSoulCost`=`6`<br>`phylacteryTeleportRegularSoulCost`=`4`<br>`phylacteryTeleportCooldown`=`300` | getPhylactery |
| ✅ contada | `bloodlines:gravebound_ghost_walk_action` | `GraveboundGhostWalkAction` | `ghostWalkSoulCost`=`6`<br>`ghostWalkCooldown`=`400`<br>`ghostWalkDuration`=`20` | — |
| ✅ contada | `bloodlines:gravebound_phylactery_soul_transfer_action` | `GraveboundSoulTransferPhylacteryAction` | `phylacterySoulTransferActionCooldown`=`30` | — |
| ✅ contada | `bloodlines:gravebound_possession_action` | `GraveboundPossessionAction` | `possessionSoulCost`=`3`<br>`possessionCooldown`=`120`<br>`possessionDuration`=`100` | MobEffectInstance, setDeltaMovement, playSound, isInWater |
| ✅ contada | `bloodlines:gravebound_possession_swap_action` | `GraveboundPossessionSwapAction` | `possessionSwapSoulCost`=`2`<br>`possessionSwapCooldown`=`20` | — |

Pontos conferidos na segunda leitura (todos read-only, mesmos dumps):

- `devourSoulCooldownsSeconds`: `Arrays.asList` com `75 / 60 / 40 / 20` (offsets 266/274/282/290 de `HunterBloodlinesConfig`), coerente com a ficha.
- `ghostWalkSoulCost=6`, `ghostWalkCooldown=400`, `ghostWalkDuration=20` (offsets 1305/1324/1345); `mistFormFlightSpeed` é o literal double `0.014999999664723873d` (representação exata de `0.015` em `defineInRange`).
- `GraveboundForceEndMistFormAction` carrega `float 1000.0f` em 53; `GraveboundSoulTransferPhylacteryAction` usa `iconst_5` em 132; `GraveboundPossessionAction` referencia `POSSESSION_WHITELIST` em 54 e `GraveboundMistFormAction` lê `State.getSouls()` em 331.
- Listas por rank (`defineList`) são registradas como `LISTA_POR_RANK`: não transcrevo valores consumidos como se fossem defaults globais. A ficha preserva os valores default da auditoria source-pinned quando presentes, mas a prova bytecode nova cobre a existência da lista e a chave.

## 4. Fronteira funcional e autoridade

- **Provado:** identidade SHA-exata de classe e ID; campos de config lidos por `getConsumedSouls`/`getCooldown`/`getDuration`/`activate`; defaults declarados nos `<clinit>`; marcadores de gate/efeito observados (Souls, Phylactery, MobEffect, submersão, som, velocidade, seleção de alvo). Nada aqui cria cast, custo ou lifecycle no Black Arcana.
- **Não provado:** config efetiva do pack, rank/skill tree carregada, débito real de Souls, duração aplicada em servidor, aquisição/respawn, whitelist efetiva de entidades, networking/multiplayer, interoperabilidade com Vampirism/Werewolves/addons, QA físico e a exceção `crit`. A condição `state.getSouls() > requiredSouls` em Mist Form continua documentada como contrato provider-owned, sem ensaio de reserva.
- **Autoridade:** Vampirism possui `IActionHandler`, timers e settlement; Bloodlines possui `BloodlineManager`, ranks, carteira de skills, Souls/Phylactery e os defaults; RPG Skill Tree é provider irmão de progressão, não executor alternativo. Black Arcana não duplica efeito, custo ou cooldown.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
