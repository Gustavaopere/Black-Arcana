# Acolyte 1.0.3 — contratos estáticos SHA-exatos (`goals/`)

## 1. Identidade do artefato e cadeia de evidência

| Campo | Valor verificado |
|---|---|
| Artefato físico | `acolyte-1.0.3.jar`, mod ID `acolyte`, versão runtime `1.0.3` |
| Tamanho | **621837 bytes** |
| SHA-1 | `ad0abc821f3f8a6573ac19a50970fc1bc46b4275` |
| SHA-256 | `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256` |
| ZIP | 469 entradas (359 arquivos, 110 diretórios); 93 classfiles |
| TOML embarcado | `modId="acolyte"`, `version="1.0.3"`, NeoForge `[21.1.205,)`, Minecraft `[1.21,1.21.1]` |
| Publisher | CurseForge `1534642 / 8098233`; Modrinth `S1u5j9dB / r0BSsxdc` |
| Dump `javap` completo | `javap_all.txt`, 93 classes / 649 métodos, SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df` |

O diretório autorizado por `MODS_PATH.txt` é `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods`. O JAR físico lido ali tem os **mesmos** tamanho, SHA-1 e SHA-256 do publisher documentado em [BINARY-CONTRACTS-1.0.3.md](BINARY-CONTRACTS-1.0.3.md): igualdade publisher↔instalado é **evidência suplementar**. O gate canônico permanece `installed_artifact_identity=NOT_VERIFIED`; este dossiê não altera manifesto, validadores ou CI. Leitura somente-leitura; nenhum JAR, config, save ou launcher foi alterado.

Comandos reproduzíveis (JDK 21.0.12, Windows):

```powershell
Get-FileHash -Algorithm SHA1   'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
Get-FileHash -Algorithm SHA256 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
& 'C:\Program Files\Java\jdk-21.0.12\bin\javap.exe' -classpath '<JAR autorizado>' -p -s -c -constants <classe>
Get-FileHash -Algorithm SHA256 'C:\Projetos - IA\OpenCode-GitHub\scratch\acolyte-103-evidence\javap_all.txt'
python 'C:\Projetos - IA\OpenCode-GitHub\scratch\acolyte-103-evidence\verify_goals_batch.py'
python 'C:\Projetos - IA\OpenCode-GitHub\scratch\acolyte-103-evidence\trace_callers.py'
```

Dumps, scripts e relatórios ficam em `scratch/acolyte-103-evidence/` (fora do repositório). O catálogo não publica disassembly, assets nem implementação; registra apenas classe, método, descritor, PC e constante necessários ao contrato.

## 2. Recorte, universo e callers

Este dossiê cobre **5 objetos independentes** da família `goals/`, em ordem alfabética: `fly-combat-helper`, `single-use-spell`, `stay-order`, `universal-ranged`, `warrior-melee`.

| Ficha | Classe | Callers Acolyte observados (dump 93 classes) |
|---|---|---|
| [goals/fly-combat-helper.md](goals/fly-combat-helper.md) | `net.raptorzizi.acolyte.entity.goals.FlyCombatHelper` | **nenhum** (contrato latente; não estende `Goal`, sem flags/prioridade) |
| [goals/single-use-spell.md](goals/single-use-spell.md) | `net.raptorzizi.acolyte.entity.goals.SingleUseSpellGoal` | `DemonArcherEntity.java`, `DemonWarriorEntity.java`, `HumanArcherEntity.java`, `HumanWarriorEntity.java` |
| [goals/stay-order.md](goals/stay-order.md) | `net.raptorzizi.acolyte.entity.goals.GenericStayOrderGoal` | `HumanEntity.java` (prioridade 2) |
| [goals/universal-ranged.md](goals/universal-ranged.md) | `net.raptorzizi.acolyte.entity.goals.UniversalRangedGoal` | `DemonArcherEntity.java`, `HumanArcherEntity.java` (prioridade 3) |
| [goals/warrior-melee.md](goals/warrior-melee.md) | `net.raptorzizi.acolyte.entity.goals.WarriorMeleeGoal` | `DemonWarriorEntity.java`, `HumanWarriorEntity.java` (prioridade 3) |

Nenhum destes objetos registra `AbstractSpell` próprio: **+0 magias semânticas Acolyte**. Goals agendam ações do host; spells, mana, cast, dano/projétil e animações permanecem sob Iron's/vanilla. A ausência de caller de `FlyCombatHelper` não prova voo ativo nem exclui referência reflexiva externa.

Com os 37 objetos de `config/`, `economy/`, `encounters/` e `entities/` já integrados, o recorte certificado passa a **42 de 74 fichas observadas**; as **32 restantes** mantêm o estado anterior. Este lote **não** fecha o universo integral de Acolyte (`provider_universe_closed=false`).

Verificação cruzada: **27 checagens bytecode**, **0 falhas**. A igualdade de hash com o JAR físico é suplementar e não promove QA, hook ou universo integral.

## 3. Bytecode verificado

Cada linha foi resolvida no dump SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df` por classe, fragmento de método e instruções esperadas. `PC final` é o último offset do corpo selecionado; os fatos listados são tokens materialmente relevantes presentes nesse corpo. A seleção de overloads prefere o corpo mais longo quando um fragmento de método é compartilhado (`tick` de `FlyCombatHelper` e `UniversalRangedGoal`). A presença de um token é checagem de bytecode, não prova de aceitação de efeito em runtime.

| # | Verificação | Classe | Método | PC final | Fatos observados |
|---:|---|---|---|---:|---|
| 1 | fly: ctor | `net.raptorzizi.acolyte.entity.goals.FlyCombatHelper` | `<init>(NeutralWizard,double,double)` | 20 | `Field mob`, `Field radius`, `Field speedModifier` |
| 2 | fly: reset | `net.raptorzizi.acolyte.entity.goals.FlyCombatHelper` | `reset()` | 20 | `dconst_0` (zera xd/yd/zd/timer) |
| 3 | fly: no target | `net.raptorzizi.acolyte.entity.goals.FlyCombatHelper` | `tick()` | 669 | `Heightmap$Types.MOTION_BLOCKING`, `double 0.1d`, `double 0.85d`, `double -0.15d`, `double 0.02d`, `Math.max`, `setNoGravity:(Z)V`; ramo até PC 129 |
| 4 | fly: renewal | `net.raptorzizi.acolyte.entity.goals.FlyCombatHelper` | `tick()` | 669 | `bipush 40`, `bipush 80`, `RandomSource.nextInt`, `nextGaussian`, `double 0.3d`, `double 0.15d`; até PC 231 |
| 5 | fly: target bias | `net.raptorzizi.acolyte.entity.goals.FlyCombatHelper` | `tick()` | 669 | `double 0.8d`, `Vec3.normalize`, `double 0.4d`, `double 0.2d`; até PC 322 |
| 6 | fly: approach and clamps | `net.raptorzizi.acolyte.entity.goals.FlyCombatHelper` | `tick()` | 669 | `Math.signum`, `double 0.02d`, `double 0.01d`, `double 0.25d`, `double -0.15d`, `setDeltaMovement:(DDD)V`; até PC 485 |
| 7 | fly: yaw/height/look | `net.raptorzizi.acolyte.entity.goals.FlyCombatHelper` | `tick()` | 669 | `float 0.05f`, `Math.atan2`, `float 90.0f`, `double 2.0d`, `double 12.0d`, `float 30.0f`; PC 488–669 |
| 8 | stay: flags | `net.raptorzizi.acolyte.entity.goals.GenericStayOrderGoal` | `<init>(PathfinderMob,Supplier)` | 27 | `Goal$Flag.MOVE`, `Goal$Flag.JUMP`, `setFlags` |
| 9 | stay: canUse | `net.raptorzizi.acolyte.entity.goals.GenericStayOrderGoal` | `canUse()` | 112 | `IRecruitableCompanion`, `isRecruited`, `isInWaterOrBubble`, `onGround`, `double 144.0d`, `getLastHurtByMob`, `isOrderedToStay` |
| 10 | stay: continuation | `net.raptorzizi.acolyte.entity.goals.GenericStayOrderGoal` | `canContinueToUse()` | 40 | `isInWaterOrBubble`, `isOrderedToStay` (sem recrutamento/chão/proximidade/agressor) |
| 11 | stay: start/stop | `net.raptorzizi.acolyte.entity.goals.GenericStayOrderGoal` | `start()` | 10 | `PathNavigation.stop`; `stop()` é vazio em PC 0 |
| 12 | stay: human caller | `net.raptorzizi.acolyte.entity.mobs.wizards.human.HumanEntity` | `registerGoals()` | 328 | `iconst_2`, `GenericStayOrderGoal`, `ownerSupplier`; PC 33–50 |
| 13 | stay: owner supplier | `net.raptorzizi.acolyte.entity.mobs.wizards.human.HumanEntity` | `lambda$new$0()` | 22 | `Field ownerUUID`, `getPlayerByUUID` |
| 14 | single: ctor | `net.raptorzizi.acolyte.entity.goals.SingleUseSpellGoal` | `<init>(IMagicEntity,AbstractSpell,int,int,int,int)` | 105 | `EnumSet.noneOf`, `IllegalStateException`, `nextIntBetweenInclusive`, `float 20.0f`, `fmul` (400) |
| 15 | single: canUse | `net.raptorzizi.acolyte.entity.goals.SingleUseSpellGoal` | `canUse()` | 99 | `getHasUsedSingleAttack`, `getTarget`, `isAlive`, `isCasting`, `iconst_1`, `isub`, `attackRadiusSqr`, `dcmpg` |
| 16 | single: single execution | `net.raptorzizi.acolyte.entity.goals.SingleUseSpellGoal` | `canContinueToUse()` | 1 | `iconst_0` |
| 17 | single: start | `net.raptorzizi.acolyte.entity.goals.SingleUseSpellGoal` | `start()` | 45 | `setHasUsedSingleAttack`, `float 45.0f`, `initiateCastSpell` |
| 18 | ranged: ctor | `net.raptorzizi.acolyte.entity.goals.UniversalRangedGoal` | `<init>(T,double,int,float)` | 49 | `iconst_m1`, `iconst_0`, `Goal$Flag.MOVE`, `Goal$Flag.LOOK` |
| 19 | ranged: weapon gate | `net.raptorzizi.acolyte.entity.goals.UniversalRangedGoal` | `isHoldingRangedWeapon()` | 31 | `Items.BOW`, `Items.CROSSBOW` |
| 20 | ranged: continuation | `net.raptorzizi.acolyte.entity.goals.UniversalRangedGoal` | `canContinueToUse()` | 22 | `canUse()`, `isUsingItem()` |
| 21 | ranged: stop | `net.raptorzizi.acolyte.entity.goals.UniversalRangedGoal` | `stop()` | 10 | `Field seeTime`, `Field attackCooldown` |
| 22 | ranged: tick | `net.raptorzizi.acolyte.entity.goals.UniversalRangedGoal` | `tick()` | 268 | `Math.min`/`bipush 60`, `Math.max`/`bipush -60`, `iconst_5`/`irem`, `PathNavigation.moveTo`, `float 30.0f`, `BowItem.getPowerForTime`, `performRangedAttack`, `MAIN_HAND` |
| 23 | melee: ctor | `net.raptorzizi.acolyte.entity.goals.WarriorMeleeGoal` | `<init>(T,float,int,int)` | 10 | `GenericAnimatedWarlockAttackGoal."<init>"`, `f2d` |
| 24 | melee: moveset | `net.raptorzizi.acolyte.entity.goals.WarriorMeleeGoal` | `tick()` | 45 | `AxeItem`, `AXE_MOVESET`, `SWORD_MOVESET`, `Field wantsToMelee` |
| 25 | melee: movement | `net.raptorzizi.acolyte.entity.goals.WarriorMeleeGoal` | `doMovement(double)` | 116 | `isDeadOrDying`, `meleeRange()`, `fmul`, `iconst_5`, `meleeMoveSpeedModifier` |
| 26 | melee: no local spell | `net.raptorzizi.acolyte.entity.goals.WarriorMeleeGoal` | `doSpellAction()` | 0 | `return` (sem ação local) |
| 27 | melee: animation data | `net.raptorzizi.acolyte.entity.goals.WarriorMeleeGoal` | `<clinit>()` | 150 | `simple_sword_lunge_stab`, `simple_sword_stab_alternate`, `simple_sword_horizontal_cross_swipe`, `simple_sword_downstrike`, `sword_slash_stab`, `bipush 38`/`13`/`33` |

Verificação complementar: `speedModifier` de `FlyCombatHelper` tem **0 leituras `getfield`** no dump — é armazenado no construtor, sem consumer observado. A segunda leitura crítica revisou os PCs 488–669 de `tick` de `FlyCombatHelper` (yaw `atan2−90`, correção `2/12`, olhar `30/30`) e os PCs 986–1139 do dump de `WarriorMeleeGoal` (moveset, `meleeRange²`, sete entradas de animação).

## 4. Fronteira funcional comprovada

A cadeia causal destas fichas para em limites comprovados: `IMagicEntity.initiateCastSpell`, `RangedAttackMob.performRangedAttack`, `GenericAnimatedWarlockAttackGoal`, `PathNavigation`, `Heightmap`/física vanilla e `IRecruitableCompanion`. Acolyte controla agendamento de IA, elegibilidade, timers locais, movesets e parâmetros de perseguição. Iron's mantém spells, mana, cast, combos e animações; vanilla resolve projétil, dano final, navegação, colisão e gravidade. Black Arcana mantém o runtime próprio e `WorldEffectPolicy`.

Não há hook mutador homologado, implementação na `main`, QA física, homologação de perk, promoção de Stage ou cópia de código/assets. Um timer de IA não é cooldown de spell; uma chamada `initiateCastSpell`/`performRangedAttack` é tentativa, não dano aceito; um par de animação não é ID de spell nem confirmação de hit; `radius`/`meleeRange` não são alcance de efeito. `FlyCombatHelper` permanece contrato latente sem caller.

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`. Conflito de licença (ARR nos publishers vs. MIT no TOML) permanece registrado sem inferir permissão de redistribuição. Cast real, cadência, dano, voo efetivo, moveset ao vivo, persistência, multiplayer e proteção continuam `NOT_TESTED`.
