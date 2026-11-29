# Bloodlines 3.0.9 — contratos técnicos estáticos de nível 2 (17 IActions)

**Escopo:** 17 ações das famílias Bloodknight (5), Ectotherm (3), Noble (5) e Zealot (4), lidas do JAR físico SHA-exato. **+0 novas identidades:** as 29 classes `IAction` já estavam provadas como `COUNTED_EXACT` no [dossiê de registro](EXACT-BINARY-PLAYER-ACTIONS-3.0.9.md); este lote cobre 17 das 28 identidades semanticamente contadas. `gravebound_crit_action` permanece **EXCLUÍDO** e as outras 11 ações Gravebound ficam para lote posterior. Números abaixo são **defaults declarados** em `CommonConfig.<clinit>`; não são valores de `config/` implantado, custo debitado ou resultado de gameplay.

## Artefato e reprodutibilidade

- Artefato: `bloodlines-1.21-3.0.9.jar`, **849,399 bytes**.
- SHA-1 `b14ff359c7530c0e40ca289cc023bd1c19a070af`; SHA-256 `bfe0554df759a68d4603e23f05838adf812e8368a2e78d2ffa9b5645a761b1fc`.
- Modlist física `neoforge-rpg-skilltree@9e6436edb0049a8dcc4e47165db0f6850e5efa68`, posição #81: o SHA-1 é idêntico — **sem escolha silenciosa de versão**.
- Source pin `TheDrOfDoctoring/bloodlines@c8fd517d204d09dfcb9a544c17d7df87755eaa5c`; requer Vampirism 1.10.13.
- Comandos reproduzíveis, somente leitura:

```powershell
$jar = 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\bloodlines-1.21-3.0.9.jar'
Get-FileHash -Algorithm SHA1 -LiteralPath $jar
Get-FileHash -Algorithm SHA256 -LiteralPath $jar
javap -classpath $jar -p -c -constants com.thedrofdoctoring.bloodlines.config.CommonConfig
javap -classpath $jar -p -c -constants com.thedrofdoctoring.bloodlines.skills.actions.<Classe>
javap -classpath $jar -p -c -constants com.thedrofdoctoring.bloodlines.skills.actions.BloodlineActions
```

## Contratos declarados por ação

Cada classe registra `IAction` com ID literal `bloodlines` no `DeferredRegister` `BloodlineActions` (metadados verificados no dossiê de registro). `getCooldown`/`getDuration`/`activate` leem campos `CommonConfig`; o `<clinit>` de `CommonConfig` fixa os defaults via `defineInRange`, `define` ou `defineList`. `LISTA_POR_RANK` indica `defineList` com `Arrays.asList` por rank — valores exatos não transcritos neste lote.

| Família | ID | Classe | Defaults declarados (campo `CommonConfig`) | Gates/efeitos no bytecode |
|---|---|---|---|---|
| Bloodknight | `bloodlines:bloodknight_blood_extraction_action` | `BloodknightBloodExtraction` | `bloodknightBloodExtractionCooldown`=`900` | — |
| Bloodknight | `bloodlines:bloodknight_blood_hunt_action` | `BloodknightBloodHunt` | `bloodknightBloodHuntBaseBloodCost`=`3`<br>`bloodknightBloodHuntTimePerBloodLoss`=`140`<br>`bloodknightBloodHuntCooldown`=`30`<br>`bloodknightBloodHuntDuration`=`3000` | getBloodLevel, getBloodStats |
| Bloodknight | `bloodlines:bloodknight_crimson_leap_action` | `BloodknightCrimsonLeap` | `bloodknightCrimsonLeapBloodUse`=`8`<br>`bloodknightCrimsonLeapCooldown`=`20`<br>`bloodknightCrimsonLeapDuration`=`50` | isActionActive, getBloodLevel, VampireActions, BAT, getBloodStats, PacketDistributor |
| Bloodknight | `bloodlines:bloodknight_day_walker_action` | `BloodknightDayWalker` | `bloodknightDaywalkerBaseBloodCost`=`5`<br>`bloodknightDaywalkerTimePerBloodLoss`=`45`<br>`bloodknightDaywalkerCooldown`=`300`<br>`bloodknightDaywalkerDuration`=`180` | getBloodLevel, MobEffectInstance, getBloodStats |
| Bloodknight | `bloodlines:bloodknight_sanguine_infusion_action` | `BloodknightSanguineInfusion` | `bloodknightSanguineInfusionBaseBloodCost`=`3`<br>`bloodknightSanguineInfusionSpeedMult`=`0.75d`<br>`bloodknightSanguineInfusionJumpHeightMult`=`0.25d`<br>`bloodknightSanguineInfusionMiningSpeedMult`=`0.2d`<br>`bloodknightBatSpeedMultiplier`=`1.75d`<br>`bloodknightSanguineInfusionTimePerBloodLoss`=`160`<br>`bloodknightSanguineInfusionCooldown`=`30`<br>`bloodknightSanguineInfusionDuration`=`3000` | getBloodLevel, MobEffectInstance, BAT, getBloodStats |
| Ectotherm | `bloodlines:ectotherm_dolphin_leap_action` | `EctothermDolphinLeap` | `ectothermDolphinLeapCooldown`=`7`<br>`ectothermDolphinLeapDuration`=`5` | MobEffectInstance, isInWater, PacketDistributor |
| Ectotherm | `bloodlines:ectotherm_frostlord_action` | `EctothermFrostLord` | `ectothermLordofFrostIncreasedDamageRank`=`3`<br>`ectothermLordOfFrostDamageMultiplier`=LISTA_POR_RANK<br>`ectothermIceLordCooldown`=`15`<br>`ectothermLordOfFrostDuration`=LISTA_POR_RANK<br>`ectothermLordOfFrostMultiplier`=`2.0d` | — |
| Ectotherm | `bloodlines:ectotherm_ink_splash_action` | `EctothermInkSplash` | `ectothermInkSplashBlindnessLength`=`150`<br>`ectothermInkSplashCooldown`=`60` | MobEffectInstance, isInWater |
| Noble | `bloodlines:noble_celerity_action` | `NobleCelerityAction` | `nobleCeleritySpeedMultipliers`=LISTA_POR_RANK<br>`celerityStepAssistRank`=`3`<br>`celerityCooldown`=`60`<br>`celerityDuration`=`5`<br>`celerityEnabled`=`1` | — |
| Noble | `bloodlines:noble_flank_action` | `NobleFlankAction` | `nobleFlankRange`=`300`<br>`nobleFLankRequirement`=`1`<br>`nobleFlankCooldown`=`15` | isActionActive, playSound, VampireActions, BAT |
| Noble | `bloodlines:noble_invisibility_action` | `NobleInvisibilityAction` | — | — |
| Noble | `bloodlines:noble_leeching_action` | `NobleLeechingAction` | `leechingEnabled`=`1`<br>`leechingDuration`=`10`<br>`leechingCooldown`=`120` | — |
| Noble | `bloodlines:noble_mesmerise_action` | `NobleMesmeriseAction` | `mesmeriseCooldown`=`60`<br>`mesmeriseDuration`=`20`<br>`mesmeriseEnabled`=`1` | — |
| Zealot | `bloodlines:zealot_darkcloak_action` | `ZealotDarkCloakAction` | `zealotDarkCloakLightLevel`=`10`<br>`zealotDarkCloakCooldown`=`0`<br>`zealotDarkCloakDuration`=`2147483647` | — |
| Zealot | `bloodlines:zealot_frenzy_action` | `ZealotFrenzyAction` | `zealotMiningSpeedMultipliers`=LISTA_POR_RANK<br>`zealotFrenzyCooldown`=`60`<br>`zealotFrenzyDuration`=`15` | — |
| Zealot | `bloodlines:zealot_shadowwalk_action` | `ZealotShadowwalkAction` | `zealotShadowwalkLightLevel`=`6`<br>`zealotShadowwalkCooldowns`=LISTA_POR_RANK | isActionActive, playSound, VampireActions, BAT |
| Zealot | `bloodlines:zealot_wall_climb_action` | `ZealotWallClimbAction` | `zealotWallClimbCooldown`=`20`<br>`zealotWallClimbDuration`=`15`<br>`zealotWallClimbSpeed`=`0.3d` | setDeltaMovement |

## Fronteira do contrato

- **Provado:** identidade SHA-exata de classe e ID; campos `CommonConfig` lidos por `getCooldown`/`getDuration`/`activate`; defaults declarados no `<clinit>`; gates observados (blood level, `BAT`, nível de luz, submersão), efeitos locais (`MobEffectInstance`, `setDeltaMovement`, packets, som). Nenhum custo ou cast extra é criado pelo Black Arcana.
- **Não provado:** config efetiva do pack, rank/skill tree carregada, débito real de sangue, duração aplicada em servidor, aquisição/respawn, networking/multiplayer, interoperabilidade com Vampirism/Werewolves/addons e QA físico. `defineList` por rank não foi transcrito para evitar inverter default declarado em valor consumido.
- **Autoridade:** Vampirism possui `IActionHandler`, blood, timers e settlement; Bloodlines possui `BloodlineManager`, ranks, wallet de skills, Souls/Phylactery e os defaults de config; Black Arcana não duplica efeito, custo ou lifecycle.
- **Estado:** `evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.
