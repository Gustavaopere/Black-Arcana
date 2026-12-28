# Ferrouslime

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:ferrouslime` (registro de criaturas `entity_offset` 163; `egg_offset` 3554; `attribute_factory_offset` 96).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.FerrouslimeEntity` extends `Monster` (não `DeepOneBaseEntity`).
- Atributos base (`Monster.createMonsterAttributes`): ATTACK_DAMAGE 2.0, MOVEMENT_SPEED 0.35, MAX_HEALTH 10.0 (escalados dinamicamente por head count).
- Dimensões: 0.85 × 0.85 (fábrica `lambda$static$8`, `sized_offset` 17), escaladas por `getSlimeSize`.
- Ovo: `alexscaves:spawn_egg_ferrouslime`.
- Artefato-alvo: `alexscaves-1.0.10-neoforge+1.21.1.jar` (75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `edae8c5da6ba553f04039bfc49d421392dd99327e634b43c34b62d9307a2302f` (idêntico ao 1.1.3). Internas `$FormGoal/$MeleeGoal/$MoveController` IDENTICAL.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (ferrouslime), `trace-batch2.txt`, `digest-batch2-batch2.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn natural: bioma `magnetic_caves` (peso 200, min/max 1).
- `finalizeSpawn`: define `headCount` inicial como `1 + random.nextInt(2)` (1–2).
- `canForm()`: vivo, `mergeCooldown <= 0`.
- Sem gravidade (`isNoGravity() = true`); queda sem dano (`checkFallDamage` no-op); navegação voadora (`AdvancedPathNavigateNoTeleport`, `FLYING`).
- Evidência: `trace-batch2.txt`; digest-batch2.

## 3. Efeitos primários e secundários

- Combate: `MeleeGoal` persegue alvo (1.0d), olha, ataca quando dentro de alcance (`1f + slimeSize`) e com linha de visão; cooldown 10 ticks; usa `ACCompat.doHurtTarget`.
- Ataque por contato: `tick()` quando `attackProgress >= 3.0` e alvo próximo aplica `damageSources().mobAttack()` com dano `4.0f + headCount*2`.
- Fusão: `FormGoal` procura outro Ferrouslime próximo (AABB 30) que possa formar; ao encostar soma `headCount`s, remove o outro (`DISCARDED`), toca `FERROUSLIME_COMBINE`, define `mergeCooldown=600`.
- Divisão: `split()` divide em dois quando `headCount >= 2` (cada metade), cria slimes com `mergeCooldown=1200` e remove original; `remove()` ao morrer também divide em duas entidades se `headCount >= 2`.
- Escalonamento por cabeças: ao mudar `prevHeadCount`, atualiza MAX_HEALTH base para `clamp(headCount*10,10,100)` e ATTACK_DAMAGE para `clamp(headCount*2,2,10)`; cura diferença se saúde atual < novo máximo.
- `noMoveTime`: se parado perto de alvo por >40 ticks e `mergeCooldown <= 0`, chama `split(1200)`.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 4. Parâmetros e fórmulas

- Synched: `HEADS` (int), `ATTACK_TICK` (int).
- Tamanho: `getSlimeSize = min((log(headCount-1 + mergeProgress) + 1) * 1.2f, 3.2f)`.
- `mergeProgress` (0..5) anima fusão; `attackProgress` (0..5) anima ataque.
- `getBaseExperienceReward() = 2`.
- Imune a `ACEffectRegistry.MAGNETIZING` (`canBeAffected` retorna false para esse efeito).
- Sons: `FERROUSLIME_HURT`, `FERROUSLIME_DEATH`, `FERROUSLIME_COMBINE`; passo sem som.
- Loot: `alexscaves:ferrouslime_ball` (0–1, looting +0–1).
- Tags: `notor_ignores`, `fall_damage_immune`.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 5. Grafo técnico

- Goals: 0 `FloatGoal`, 1 `MeleeGoal`, 2 `FormGoal`, 2 `RandomStrollGoal(1d,20)`, 3 `LookAtPlayerGoal(Player,8.0f)`, 3 `RandomLookAroundGoal`. Targets: 1 `HurtByTargetGoal`, 2 `MobTarget3DGoal(Player,1)`.
- `MoveController` custom: navegação por deslizamento (eixo cardinal) com `slideStop/lastSlideDirection`.
- Produz/consome: `ACParticleRegistry.FERROUSLIME`, `ACEntityRegistry.FERROUSLIME`, `ACSoundRegistry`, `ACCompat`.
- Paridade 1.1.3: classe e 3 internas IDENTICAL.

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alexs Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Estado-chave em synched data (`HEADS`, `ATTACK_TICK`) e campos runtime (`mergeCooldown`, `noMoveTime`).

## 7. Interoperabilidade / perks

- Pontos de integração: escalonamento por `headCount`, imunidade a MAGNETIZING, loot `ferrouslime_ball`, tags `notor_ignores`/`fall_damage_immune`, comportamento de fusão/divisão.
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10.
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.
- Pendências: nenhuma material para Nível 2.