# Forsaken

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:forsaken` (registro de criaturas `entity_offset` 1030; `egg_offset` 4094; `attribute_factory_offset` 726).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.ForsakenEntity` extends `Monster`, implements `IAnimatedEntity`, `ShakesScreen`.
- Atributos: MOVEMENT_SPEED 0.25, MAX_HEALTH 250.0, FOLLOW_RANGE 64.0, ATTACK_DAMAGE 10.0, KNOCKBACK_RESISTANCE 0.6.
- Dimensões: 3.0 × 3.5 (fábrica `lambda$static$59`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_forsaken`.
- Artefato-alvo: `alexscaves-1.0.10-neoforge+1.21.1.jar` (75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `72981b25b3af251b3ee66b6ef16b650997359ff94673ad500256b2d1cee0cde1` (idêntico ao 1.1.3).
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (forsaken), `trace-batch2.txt`, `digest-batch2-batch2.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: `checkForsakenSpawnRules` exige `checkMonsterSpawnRules` e `random.nextInt(20) == 0` (chance 1/20 adicional).
- Navegação: `GroundPathNavigatorNoSpin`.
- Alvos: players (`NearestAttackableTargetGoal(Player,...)`) e mobs filtrados por `TARGETING` (`lambda$static$0` exclui tipos em `ACTagRegistry.FORSAKEN_IGNORES`).
- Interação de ambiente: `customServerAiStep` quebra blocos destruíveis (não `UNMOVEABLE`, `ACPlatform.canEntityGrief`, `EventHooks.onEntityDestroyBlock`) quando dentro de parede; `destroyBlocksTick` controla cadência (20).
- Evidência: `trace-batch2.txt`; digest-batch2.

## 3. Efeitos primários e secundários

- Animações/ataques (IAnimatedEntity): SUMMON(50), PREPARE_JUMP(15), BITE(15), LEFT/RIGHT_SLASH(33), GROUND_SMASH(30), SONIC_ATTACK(35), SONIC_BLAST(45), LEFT/RIGHT_PICKUP(48).
- Salto: PREPARE_JUMP em chão → `setLeaping(true)`, som `FORSAKEN_LEAP`, aplica impulso; `timeLeaping`/`leapPitch` rastreiam.
- Sonic: durante SONIC_ATTACK/SONIC_BLAST emite partículas `FORSAKEN_SONAR`/`FORSAKEN_SONAR_LARGE` e ativa `screenShakeAmount`.
- Ground smash: no tick 12 gera partículas de bloco no solo e tremor de tela.
- Pickup/held mob: animações LEFT/RIGHT_PICKUP seguram alvo (define `heldMobId`, som `FORSAKEN_GRAB`, move entidade para `getPickupPos()`).
- Escuridão: com vida < 50% e baixo nível de luz (`getLightLevel()`), aumenta `darknessTime` (ou reduz com luz), cura 1 a cada 30 ticks quando em escuridão; partículas darkness/underzealot smoke.
- Sonic damage: `getSonicDamageAgainst` retorna 45.0f para alvos com tag `WEAK_TO_FORSAKEN_SONIC_ATTACK`, senão 4.0f.
- Resistência/reações: imune a dano `SONIC_BOOM` (retorna false) e ganha `sonicCharge`; dano reduzido a 0.5× de `AbstractGolem`.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 4. Parâmetros e fórmulas

- Synched: `RUNNING`, `LEAPING`, `SONIC_CHARGE` (bool), `DARKNESS_TIME`, `SONAR_ID`, `HELD_MOB_ID` (int).
- Progresso animado: run/leap/arms/darkness/screenShake com prev/cur e interpolação.
- Corrida: quando `isRunning` e sem atributos de corrida, seta MOVEMENT_SPEED para 0.45d; ao parar volta a 0.25d.
- `maxUpStep`: 1.1f correndo, 0.6f normal. `getWaterSlowDown() = 0.98f`.
- Sons: IDLE/HURT/DEATH/LEAP/GRAB/STEP (`ACSoundRegistry.FORSAKEN_*`), volume 2.5f.
- Loot: `alexscaves:pure_darkness` (7–12).
- Tags/dados: `forsaken_ignores`, `moth_dust_enrages`, `resists_totem_of_possession`; advancement `defeat_forsaken`.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 5. Grafo técnico

- Goals: 0 `FloatGoal`, 1 `ForsakenAttackGoal`, 2 `ForsakenRandomlyJumpGoal`, 3 `RandomStrollGoal(1d,30)`, 4 `LookAtPlayerGoal(Player,8.0f)`, 4 `RandomLookAroundGoal`. Targets: 1 `HurtByTargetGoal` (alerta outros Forsaken), 2 `NearestAttackableTargetGoal(Player)`, 3 `NearestAttackableTargetGoal(Mob,TARGETING)`.
- Implementa `ShakesScreen` (`canFeelShake` true, amount por animações).
- Produz/consome: `ACParticleRegistry` (FORSAKEN_SPIT/UNDERZEALOT_MAGIC/FORSAKEN_SONAR/FORSAKEN_SONAR_LARGE), `ACSoundRegistry`, `ACCompat`, tags `FORSAKEN_IGNORES`/`WEAK_TO_FORSAKEN_SONIC_ATTACK`/`UNMOVEABLE`.
- Paridade 1.1.3: IDENTICAL.

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alexs Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Estado-chave em synched data (running/leaping/sonic/darkness/sonar/heldMob) e campos de animação.

## 7. Interoperabilidade / perks

- Pontos de integração: tags de targeting/sonic-weakness/ignore/totem-resist, loot `pure_darkness`, avanço de derrota, efeitos de escuridão e sonic, grief controlado por plataforma.
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10.
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.
- Pendências: nenhuma material para Nível 2.