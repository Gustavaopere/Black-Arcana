# Cataclysm Spellbooks — Auditoria de artefato físico 1.1.15-1.21 (instalado)

- **Status:** evidência estática exata do JAR físico instalado; catálogo nível 2 por spell.
- **Mod ID:** `cataclysm_spellbooks`
- **JAR físico inspecionado:** `cataclysm_spellbooks-1.1.15-1.21.jar`
- **Local (MODS_PATH):** `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\cataclysm_spellbooks-1.1.15-1.21.jar`
- **SHA1:** `2083d49ebb1d222b682f5082e315277a17365342`
- **SHA256:** `46e66d47204a5e4d68e146b23920255d6958a22b10371f7365716b427c75d290`
- **Size:** `1184270` bytes
- **mods.toml:** `version="1.1.15-1.21"`, `displayName="Cataclysm: Spellbooks"`, loader `[1,)`, license All Rights Reserved.
- **Dependências declaradas (mods.toml):** irons_spellbooks [1.21.1-3.15.3,), cataclysm [3.16,), curios, aces_spell_utils (range declarado), geckolib.

## Divergência de versão (registrada)
- **Modlist (autoridade de presença/instalação declarada):** `cataclysm_spellbooks-1.1.14-1.21.jar` (neoforge-rpg-skilltree `PROJECT-INSTRUCTIONS/modlist/modlist.md`, linha 087).
- **JAR físico presente no MODS_PATH:** `cataclysm_spellbooks-1.1.15-1.21.jar` (hashes acima).
- **Resolução:** o universo de spells por identidade de registro permanece 59/59 idêntico ao catálogo 1.1.14 anterior (mesmos 59 IDs de `SpellRegistries` / 59 classes concretas em `spells/**` excluindo `CSSpellAnimations`). O contrato estático desta passada foi extraído do JAR físico 1.1.15. Não afirmar paridade binária 1.1.14==1.1.15; afirmar paridade de universo de IDs e reextração de evidência no 1.1.15.

## Fechamento de universo (bytecode)
- `SpellRegistries` (javap): 59 campos `Supplier<AbstractSpell>`, 59 `registerSpell(...)`, 59 `new <SpellClass>()` instâncias.
- Pacote `net/acetheeldritchking/cataclysm_spellbooks/spells/`: 59 classes concretas de spell (+ `CSSpellAnimations.class` utilitário, não spell registrável).
- Nenhum branch condicional observado no registro (padrão de registro estático/field supplier no initializer conforme dump; confirmar por leitura completa se necessário).

## Tabela de contratos extraídos (DefaultConfig + hooks)

| spell id | classe | school | cast | max | cooldown | mana | power | castTime |
|---|---|---|---|---:|---:|---|---|---:|
| `abyssal_blast` | `AbyssalBlastSpell` | ABYSSAL | LONG | 3 | 450.0s | baseMana=200+50/lvl | basePower=10+5/lvl | castTime=60 |
| `abyssal_predator` | `AbyssalPredatorSpell` | ABYSSAL | INSTANT | 3 | 40.0s | baseMana=55+25/lvl | basePower=30+8/lvl | castTime=0 |
| `abyssal_slash` | `AbyssalSlashSpell` | ABYSSAL | LONG | 8 | 40.0s | baseMana=35+20/lvl | basePower=5+3/lvl | castTime=15 |
| `depth_charge` | `DepthChargeSpell` | ABYSSAL | INSTANT | 3 | 40.0s | baseMana=50+50/lvl | basePower=10+10/lvl | castTime=10 |
| `dimensional_rift` | `DimensionalRiftSpell` | ABYSSAL | LONG | 6 | 120.0s | baseMana=500+10/lvl | basePower=1+1/lvl | castTime=40 |
| `tidal_grab` | `TidalGrabSpell` | ABYSSAL | CONTINUOUS | 5 | 50.0s | baseMana=10+1/lvl | basePower=0+5/lvl | castTime=100 |
| `void_beam` | `VoidBeamSpell` | ABYSSAL | INSTANT | 3 | 20.0s | baseMana=100+10/lvl | basePower=5+5/lvl | castTime=0 |
| `gravitation_pull` | `GravitationPullSpell` | ENDER | CONTINUOUS | 5 | 30.0s | baseMana=10+5/lvl | basePower=1+5/lvl | castTime=100 |
| `gravity_storm` | `GravityStormSpell` | ENDER | LONG | 3 | 40.0s | baseMana=100+15/lvl | basePower=10+5/lvl | castTime=30 |
| `void_bulwark` | `VoidRuneBulwarkSpell` | ENDER | LONG | 5 | 50.0s | baseMana=50+5/lvl | basePower=4+2/lvl | castTime=20 |
| `void_rune` | `VoidRuneSpell` | ENDER | INSTANT | 10 | 20.0s | baseMana=50+5/lvl | basePower=3+1/lvl | castTime=0 |
| `pilfer` | `PilferSpell` | EVOCATION | LONG | 3 | 100.0s | baseMana=110+1/lvl | basePower=1+1/lvl | castTime=20 |
| `abyss_fireball` | `AbyssFireballSpell` | FIRE | INSTANT | 8 | 50.0s | baseMana=130+15/lvl | basePower=1+1/lvl | castTime=0 |
| `ashen_breath` | `AshenBreathSpell` | FIRE | CONTINUOUS | 5 | 30.0s | baseMana=15+10/lvl | basePower=1+2/lvl | castTime=100 |
| `piercing_bone` | `BonePierceSpell` | FIRE | INSTANT | 8 | 50.0s | baseMana=80+10/lvl | basePower=1+1/lvl | castTime=0 |
| `bone_storm` | `BoneStormSpell` | FIRE | CONTINUOUS | 5 | 80.0s | baseMana=15+10/lvl | basePower=0+1/lvl | castTime=100 |
| `comet_shower` | `CometShowerSpell` | FIRE | INSTANT | 8 | 30.0s | baseMana=40+5/lvl | basePower=3+1/lvl | castTime=0 |
| `conjure_ignited_reinforcement` | `ConjureIgnitedReinforcement` | FIRE | LONG | 3 | 150.0s | baseMana=150+20/lvl | basePower=10+5/lvl | castTime=80 |
| `hellish_blade` | `HellishBladeSpell` | FIRE | LONG | 5 | 90.0s | baseMana=150+15/lvl | basePower=15+2/lvl | castTime=20 |
| `incineration` | `IncinerationSpell` | FIRE | LONG | 5 | 40.0s | baseMana=120+10/lvl | basePower=10+5/lvl | castTime=30 |
| `infernal_strike` | `InfernalStrikeSpell` | FIRE | INSTANT | 8 | 20.0s | baseMana=110+10/lvl | basePower=2+2/lvl | castTime=0 |
| `meteor_spew` | `MeteorSpewSpell` | FIRE | LONG | 3 | 100.0s | baseMana=40+10/lvl | basePower=5+5/lvl | castTime=30 |
| `tectonic_tremble` | `TectonicTrembleSpell` | FIRE | LONG | 1 | 50.0s | baseMana=150+0/lvl | basePower=15+0/lvl | castTime=15 |
| `conjure_koboldiator` | `ConjureKobolediatorSpell` | HOLY | LONG | 1 | 200.0s | baseMana=250+20/lvl | basePower=10+5/lvl | castTime=80 |
| `summon_koboleton` | `ConjureKoboletonSpell` | HOLY | LONG | 5 | 80.0s | baseMana=75+10/lvl | basePower=5+2/lvl | castTime=30 |
| `monolith_crash` | `MonolithCrashSpell` | HOLY | LONG | 8 | 40.0s | baseMana=50+10/lvl | basePower=1+1/lvl | castTime=40 |
| `pharaohs_wrath` | `PharaohsWrathSpell` | HOLY | INSTANT | 3 | 120.0s | baseMana=95+20/lvl | basePower=10+5/lvl | castTime=0 |
| `thoths_witness` | `ThothsWitnessSpell` | HOLY | LONG | 1 | 600.0s | baseMana=650+20/lvl | basePower=10+5/lvl | castTime=100 |
| `conjure_thralls` | `ConjureThrallsSpell` | ICE | LONG | 10 | 120.0s | baseMana=50+15/lvl | basePower=10+5/lvl | castTime=80 |
| `cursed_rush` | `CursedRushSpell` | ICE | LONG | 3 | 20.0s | baseMana=100+5/lvl | basePower=5+2/lvl | castTime=10 |
| `forgone_rage` | `ForgoneRageSpell` | ICE | INSTANT | 3 | 120.0s | baseMana=55+25/lvl | basePower=5+5/lvl | castTime=0 |
| `malevolent_battlefield` | `MalevolentBattlefieldSpell` | ICE | LONG | 10 | 60.0s | baseMana=100+20/lvl | basePower=10+1/lvl | castTime=80 |
| `phantasmal_blade` | `PhantasmalBladeSpell` | ICE | LONG | 10 | 25.0s | baseMana=50+10/lvl | basePower=5+2/lvl | castTime=16 |
| `amethyst_puncture` | `AmethystPunctureSpell` | NATURE | INSTANT | 5 | 5.0s | baseMana=15+5/lvl | basePower=1+1/lvl | castTime=0 |
| `conjure_amethyst_crab` | `ConjureAmethystCrabSpell` | NATURE | LONG | 1 | 200.0s | baseMana=200+20/lvl | basePower=10+5/lvl | castTime=80 |
| `desert_winds` | `DesertWindsSpell` | NATURE | INSTANT | 10 | 5.0s | baseMana=20+10/lvl | basePower=2+2/lvl | castTime=0 |
| `sandstorm` | `SandstormSpell` | NATURE | LONG | 3 | 30.0s | baseMana=60+10/lvl | basePower=2+2/lvl | castTime=25 |
| `aerial_assault` | `AerialAssaultSpell` | TECHNOMANCY | CONTINUOUS | 10 | 25.0s | baseMana=5+1/lvl | basePower=10+2/lvl | castTime=160 |
| `atomic_laser` | `AtomicLaserSpell` | TECHNOMANCY | LONG | 3 | 300.0s | baseMana=600+100/lvl | basePower=15+15/lvl | castTime=60 |
| `construct_prowler` | `ConstructProwlerSpell` | TECHNOMANCY | LONG | 1 | 180.0s | baseMana=250+20/lvl | basePower=10+5/lvl | castTime=80 |
| `construct_watchers` | `ConstructWatchersSpell` | TECHNOMANCY | LONG | 5 | 80.0s | baseMana=75+10/lvl | basePower=5+2/lvl | castTime=20 |
| `ddos` | `DDoSSpell` | TECHNOMANCY | LONG | 8 | 24.0s | baseMana=150+15/lvl | basePower=10+2/lvl | castTime=25 |
| `disabling_swipe` | `DisablingSwipeSpell` | TECHNOMANCY | LONG | 5 | 2.0s | baseMana=30+10/lvl | basePower=5+3/lvl | castTime=10 |
| `dos_swarm` | `DoSSwarmSpell` | TECHNOMANCY | LONG | 5 | 100.0s | baseMana=90+10/lvl | basePower=5+2/lvl | castTime=35 |
| `emp_blast` | `EMPSpell` | TECHNOMANCY | LONG | 5 | 45.0s | baseMana=90+5/lvl | basePower=5+5/lvl | castTime=15 |
| `flash_bang` | `FlashBangSpell` | TECHNOMANCY | INSTANT | 8 | 20.0s | baseMana=25+5/lvl | basePower=2+2/lvl | castTime=0 |
| `gear_shift` | `GearShiftSpell` | TECHNOMANCY | LONG | 8 | 20.0s | baseMana=35+5/lvl | basePower=5+2/lvl | castTime=10 |
| `hardware_update` | `HardwareUpdateSpell` | TECHNOMANCY | INSTANT | 3 | 50.0s | baseMana=50+10/lvl | basePower=5+2/lvl | castTime=0 |
| `hijack` | `HijackSpell` | TECHNOMANCY | LONG | 3 | 120.0s | baseMana=190+20/lvl | basePower=1+1/lvl | castTime=60 |
| `intrusion_prevention_system` | `IntrusionPreventionSystemSpell` | TECHNOMANCY | LONG | 1 | 260.0s | baseMana=150+15/lvl | basePower=10+1/lvl | castTime=15 |
| `laserbolt` | `LaserboltSpell` | TECHNOMANCY | INSTANT | 10 | 5.0s | baseMana=20+5/lvl | basePower=5+2/lvl | castTime=0 |
| `lock_on` | `LockOnSpell` | TECHNOMANCY | LONG | 5 | 30.0s | baseMana=25+10/lvl | basePower=1+1/lvl | castTime=5 |
| `missile_launch` | `MissileLaunchSpell` | TECHNOMANCY | INSTANT | 8 | 20.0s | baseMana=20+5/lvl | basePower=5+2/lvl | castTime=0 |
| `overcharged` | `OverchargedSpell` | TECHNOMANCY | LONG | 1 | 90.0s | baseMana=150+20/lvl | basePower=15+2/lvl | castTime=20 |
| `reboot` | `RebootSpell` | TECHNOMANCY | INSTANT | 8 | 50.0s | baseMana=20+5/lvl | basePower=5+1/lvl | castTime=10 |
| `rewire` | `RewireSpell` | TECHNOMANCY | INSTANT | 8 | 30.0s | baseMana=25+5/lvl | basePower=5+2/lvl | castTime=0 |
| `shutdown` | `ShutdownSpell` | TECHNOMANCY | LONG | 5 | 30.0s | baseMana=25+10/lvl | basePower=1+1/lvl | castTime=5 |
| `software_update` | `SoftwareUpdateSpell` | TECHNOMANCY | INSTANT | 3 | 50.0s | baseMana=50+10/lvl | basePower=5+2/lvl | castTime=0 |
| `surveillance_drone` | `SurveillanceDroneSpell` | TECHNOMANCY | LONG | 8 | 25.0s | baseMana=50+3/lvl | basePower=5+1/lvl | castTime=40 |

## Comandos de reprodução
```powershell
Get-FileHash "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\cataclysm_spellbooks-1.1.15-1.21.jar" -Algorithm SHA256
# SHA1 via Python hashlib (usado nesta auditoria): 2083d49ebb1d222b682f5082e315277a17365342
jar tf "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\cataclysm_spellbooks-1.1.15-1.21.jar" | Select-String "SpellRegistries|/spells/"
& "C:\Program Files\Java\jdk-21.0.12\bin\javap.exe" -private -c -s -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\cataclysm_spellbooks-1.1.15-1.21.jar" net.acetheeldritchking.cataclysm_spellbooks.registries.SpellRegistries
```

## Limites
- Contrato estático nível 2 por evidência de bytecode da classe do spell; fórmulas finais de dano/área/entidades delegadas podem exigir leitura de entidades Cataclysm/Irons.
- Sem QA físico, sem hook mutador, sem runtime dispatch verificado.
- NO_MUTATION / fail-closed.
