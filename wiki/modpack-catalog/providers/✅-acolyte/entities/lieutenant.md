# Lieutenant — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classes/recursos: `LieutenantEntity`, `LieutenantAnimatedWarlockAttackGoal`, `LieutenantEntity$AttackType`, `LieutenantModel`/`Renderer`, `data/acolyte/loot_table/entities/lieutenant.json`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

ID de registro **`acolyte:lieutenant`**, classe `net.raptorzizi.acolyte.entity.mobs.lieutenant.LieutenantEntity`, estendendo `AbstractSpellCastingMob` do Iron's, implementando Enemy e host IAnimatedAttacker. Esta ficha também cobre `LieutenantAnimatedWarlockAttackGoal`, `LieutenantEntity$AttackType`, controls locais de olhar/mover, model e renderer. É uma entidade e **nenhuma nova identidade de spell**: **+0 spells Acolyte**. Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`; conflito ARR/MIT registrado sem inferir licença de redistribuição. Nenhum código, disassembly ou asset é reproduzido aqui.

## 2. Ativação, causalidade e condições

`ModEntityRegistry.lambda$static$7()Lnet/minecraft/world/entity/EntityType;`, PCs 0–41: MONSTER, 0,85×2,3, eye height 2,3, tracking range 64. `LieutenantEntity.<init>(EntityType,Level)V`, PCs 6–65: lista vazia de UUIDs de summon, controller `lieutenant_animations` transição 0, fila de animação vazia, XP reward 25 e controls locais.

`registerGoals()V`, PCs 0–134: Float prioridade 0; ataque animated-warlock local prioridade 4 com velocidade 1 e intervalos 10/30; stroll aquático prioridade 4/velocidade 1; random look prioridade 6. Seletor de alvo: hurt-by prioridade 1, jogador mais próximo prioridade 2 com checagem de visão, Mob mais próximo prioridade 3 com visão e predicado que exclui `DemonEntity`. `lambda$registerGoals$0(Lnet/minecraft/world/entity/LivingEntity;)Z`, PCs 0–12, só testa essa exclusão; outras alianças são tratadas à parte. Follow range 25 e tracking 64 têm finalidades distintas.

`createBodyControl()` retorna BodyRotationControl vanilla (PCs 0–8). Look local `$1.rotateTowards(FFF)F`, PCs 0–10, escala o limite vanilla por 2,5. Movimento local `$2.rotlerp(FFF)F`, PCs 0–58, mantém rotação abaixo de distância horizontal ao quadrado 0,5; senão escala por 0,25. `createNavigation(Level)`, PCs 0–9, retorna NotIdioticNavigation do host.

`isAlliedTo(Lnet/minecraft/world/entity/Entity;)Z`, PCs 0–40, aceita aliados herdados, `DemonEntity`, `LieutenantEntity` e tipos marcados com `ModTags.INFERNAL_ALLIES` do host. `hurt(DamageSource;F)Z`, PCs 0–65, rejeita entidade causadora de família demon ou lieutenant. Uma entidade direta que seja qualquer Projectile multiplica o dano de entrada por **0,75** antes do hurt do host. Nos primeiros 10 ticks de entidade, dano IN_WALL também invoca `Utils.doMobBreakSuffocatingBlocks` do host; o dano aceito ainda delega ao host. Isto é uma fronteira real de mutação de bloco, sem veto local de `WorldEffectPolicy` da Black Arcana. `fireImmune()Z`, PCs 0–1, retorna true. `isInvulnerableTo(DamageSource;)Z`, PCs 0–23, aceita invulnerabilidade herdada ou dano marcado IS_FALL; não implica imunidade a toda escola de magia do host.

## 3. Efeitos primários e secundários

`LieutenantAnimatedWarlockAttackGoal.<init>(LieutenantEntity;DII)V`, PCs 0–44, delega mob/velocidade/intervalos ao WarlockAttackGoal do host; inicializa cooldowns de stomp/blood-step em 0, timer de melee em −1, escolhe ataque inicial com operando de distância 0 e define `wantsToMelee=true`. `isActing()Z` e `canContinueToUse()Z`, PCs 0–19 cada, aceitam resultado herdado **ou** `meleeAnimTimer>0`. `stop()V`, PCs 0–14, chama stop do host, timer=−1 e limpa combo enfileirado; não reseta os dois contadores de cooldown de spell localmente.

Em `handleAttackLogic(D)V`, o double de entrada é tratado como distância ao quadrado, convertido por sqrt para comparações (0–10); `meleeRange()F` é herdada, sem substituir o atributo 3,5 por uma fórmula de alcance provada. `isMeleeing` é atribuído de `timer>0` antes de outras mudanças de estado (12–28). Contadores positivos de stomp/blood-step decrementam uma vez por **chamada deste método** (31–62), não por timer independente sempre ativo.

PCs 79–141: se `timer<0`, mob não está casting, blood-step ≤ 0 e distância > 8, solicita BLOOD_STEP_SPELL do host no **nível 1**, define contador 180 e retorna; sem teste local de LOS neste ramo. PCs 640–736: quando ocioso, distância abaixo de `meleeRange` (ou 3× para o próximo Lunge), `hasLineOfSight` herdado verdadeiro e `meleeAttackDelay` decrementando atinge exatamente zero, contador de stomp disponível e mob não casting solicitam STOMP_SPELL do host no **nível 1**, definem contador 120 e resetam intervalo de melee; senão inicia a ação de melee (739–743). Atrasos de melee expirados sem alvo/sem LOS são resetados pelo host; a distância pode rerolar o próximo ataque (746–787). Estes são **contadores de IA do Acolyte**, distintos de cooldown de spell ou política de mana; as spells solicitadas permanecem sob o Iron's.

`fireImmune`, `isInvulnerableTo` e o fator de projétil 0,75 são defesas locais; nenhum efeito de spell é implementado nesta classe.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Registro / atributos | `lambda$static$7` PCs 0–41: MONSTER, 0,85×2,3, eye 2,3, tracking 64. `prepareAttributes()` PCs 0–71: ATTACK_DAMAGE=0, MAX_HEALTH=180, FOLLOW_RANGE=25, KNOCKBACK_RESISTANCE=0,8, ATTACK_KNOCKBACK=2, STEP_HEIGHT=1, ENTITY_INTERACTION_RANGE=3,5, MOVEMENT_SPEED=0,19. |
| Equipamento / spawn | `populateDefaultEquipmentSlots` PCs 0–17: KEEPER_FLAMBERGE do host na mão principal; zero attack base ≠ dano final da espada. `finalizeSpawn` PCs 0–10: só equipa com `Utils.random` e retorna group data; **não** chama finalizeSpawn do host, não rola arquétipo nem aplica stats. XP reward 25. |
| Goals | ataque local prioridade 4, velocidade 1, intervalos 10/30; stroll prioridade 4; look prioridade 6; alvos hurt-by 1, player 2, Mob 3 (exclui DemonEntity); `rotateTowards` ×2,5; `rotlerp` limiar 0,5 e ×0,25. |
| Defesas | dano de Projectile ×0,75; IN_WALL nos primeiros 10 ticks → `doMobBreakSuffocatingBlocks`; fire immune; IS_FALL. |
| Cooldowns de IA | blood-step 180 e stomp 120, decrementados por chamada de `handleAttackLogic`; limiares distância>8 (blood-step), `meleeRange`/3× (stomp), `meleeAttackDelay==0`; 240 ticks modulo para summon. Não são cooldowns de spell. |
| `doMeleeAction()V` | PCs 0–78: próximo ataque vira atual, swing, timer = `AttackAnimationData.lengthInTicks`, limpa flags de lunge e envia `SyncAnimationPacket(String,Entity)` com **currentAttack.toString()** (nome do enum), não ID de spell novo. `playAnimation(String)` PCs 0–39: resolve via `AttackType.valueOf`, usa `data.animationId`, enfileira RawAnimation.thenPlay; predicate reseta/aplica/limpa e retorna CONTINUE. `isAnimating()` PCs 0–25. |
| Hit frames | timer>0 (142–213): force face antes do lunge, decrementa timer, testa `isHitFrame` em `timer−4` primeiro; verdadeiro pula o teste de timer para **ambas** as kinds; só não-Lunge toca swing. Timer−4 falso alcança o teste direto de timer. Entradas de countdown para a API de frames do host, não afirmação de que marcadores são acertos aceitos. |
| Não-lunge | 226–385: push com vetor normalizado×0,550000011920929; a `dist<=meleeRange` e `Utils.hasLineOfSight(level,mob,target,true)`, chama `doHurtTarget(Entity)Z`,e redefine `invulnerableTime` do alvo para **0 mesmo quando o retorno é false**. Acerto bem-sucedido toca som de impacto; se `isSingleHit`, enfileira `randomizeNextAttack(0)` com `randomFloat<0,75` **ou alvo bloqueando**. Sem multiplicador de dano independente. |
| Lunge | 388–563: primeiro frame elegível empurra uma vez por vetor normalizado×(2,4;0,5;2,4)+(0;0,15;0), salva posição antiga, para navegação, toca swing. Até `hasHitLunge`, `dist<=0,45×meleeRange` chama `doHurtTarget`, toca impacto no sucesso e aplica knockback força 1 com `oldLungePos−targetPosition`, definindo `hasHitLunge=true` **independentemente do retorno**. Sem checagem local de LOS neste ramo. |
| Fim / reroll | 566–607: combo enfileirado com alvo não nulo e vivo executa `doMeleeAction` imediatamente; senão timer==0 rerrola, chama `resetMeleeAttackInterval` do host com o double de distância² e timer=−1 (610–634). `randomizeNextAttack(F)`: exclui Lunge quando `dist<1,5×meleeRange`; além disso, `random<0,25` e `dist>2,5×meleeRange` escolhe Lunge; senão uniforme entre seis. Probabilidade além de 2,5×: 0,25+0,75/6 = **0,375**; entre 1,5× e 2,5×: 1/6. Chamadas do construtor/combo usam distância 0. |
| Movimento / face | `doMovement(D)V` PCs 0–60: para navegação para alvo morto/morrendo; acima de `meleeRange²` chama `moveTo(target,speedModifier×1,2999999523162842)`; dentro do alcance não há stop local nesse ramo. `forceFaceTarget()V` PCs 0–83: retorna após `hasLunged`; senão sincroniza yaw de corpo/cabeça/entidade com a direção horizontal do alvo. |
| Loot | `data/acolyte/loot_table/entities/lieutenant.json`: pool 1 com 1 roll, `bonus_rolls=0`, essência uniform 0–8 + looting 0–1; pool 2 com 1 roll, alternativas scroll quality 0,25–0,85 com killed-by-player e chance looting, ou `acolyte:dark_horn` uniform 1–1,2; pool 3 com rolls 1–3 delegando a `irons_spellbooks:magic_items/good_ink`. Alternativas em uma pool, não drops independentes garantidos. |

## 5. Grafo técnico e consumidores

Cadeia de cast: `handleAttackLogic` → BLOOD_STEP_SPELL / STOMP_SPELL via IMagicEntity no nível 1 → Iron's resolve aceitação/efeito. Cadeia de melee: `doMeleeAction` → `SyncAnimationPacket` → `playAnimation` → `isHitFrame` do host → `doHurtTarget` → dano vanilla com espada equipada. Cadeia de summon: `customServerAiStep` → `spawnDemonWarrior` → `EntityType` registrado → `finalizeSpawn(MOB_SUMMONED)` → `addFreshEntity` → UUID salvo. Consumidores finais: Iron's (spells/frames/animação) e vanilla (dano/entidades). Sem consumidor Black Arcana na `main`.

Tabela de identidades de ataque — `LieutenantEntity$AttackType.<clinit>()V`, PCs 0–205, entradas `AttackAnimationData(ILjava/lang/String;[I)V`; enum com nome/ordinal sintéticos `(Ljava/lang/String;IILjava/lang/String;[I)V`; interpretação delegada ao Iron's:

| Enum / string do pacote | String de animação | Comprimento | Marcadores de frame | PC |
|---|---|---:|---|---|
| Double_Slash | sword_double_slash | 43 | 13,29 | 0–27 |
| Single_Upward | sword_single_upward | 26 | 13 | 30–52 |
| Single_Horizontal | sword_single_horizontal | 28 | 12 | 55–77 |
| Single_Horizontal_Fast | sword_single_horizontal_fast | 24 | 12 | 80–102 |
| Single_Stab | sword_stab | 21 | 11 | 105–127 |
| Lunge | sword_lunge | 76 | 56,57,58,59,60,61,62,63,64 | 130–196 |

Nenhum asset ou implementação de animação é reproduzido; entrega de pacote e compatibilidade visual permanecem `NOT_TESTED`.

## 6. Autoria, estado e persistência

`customServerAiStep()V`, PCs 0–86, chama primeiro AI do host. Somente enquanto agressivo, em `tickCount%240==0` e em ServerLevel, conta UUIDs salvos que resolvem na mesma ServerLevel para um `DemonWarriorEntity` vivo; se forem menos de **2**, spawna um warrior com booleano aleatório esquerda/direita. Não remove UUIDs mortos/ausentes, não preenche duas vagas numa chamada, não varre outras dimensões nem aplica o limite dentro do método público de spawn.

`spawnDemonWarrior(Z)V`, PCs 0–179: exige ServerLevel, constrói diretamente o `DemonWarriorEntity` registrado, escolhe ±90° pelo booleano, calcula offset lateral de forward×(3,0,3), raycast dos olhos com Fluid.NONE, resolve solo com argumento 4, move spawn point y+0,1, copia yaw, chama finalizeSpawn com MOB_SUMMONED, adiciona entidade e anexa o UUID **sem testar o booleano de `addFreshEntity`**. A finalização normal de perfil/equipamento de demônio se aplica; não há atribuição explícita de alvo/dono neste método.

`addAdditionalSaveData(CompoundTag)V`, PCs 0–65: chama host e grava `summonedDemons` como lista de int arrays do NbtUtils.createUUID. `readAdditionalSaveData` com o mesmo descritor, PCs 0–58: chama host, limpa lista e recarrega com tipo de elemento 11. Contadores de spell, timer de animação, seleção de ataque e flags de lunge são estado de goal sem writer de NBT local. `die(DamageSource)V`, PCs 0–46: chama host e, em ServerLevel, visita UUIDs salvos e limpa a lista; `lambda$die$2(ServerLevel,UUID)V`, PCs 0–22, chama kill só quando o UUID resolve para DemonWarriorEntity naquele nível. Entidades descarregadas/em outra dimensão não são resolvidas por este loop local.

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Efeitos / blocos | Push/knockback, reset de `invulnerableTime`, summon/limpeza na morte e quebra antecipada de bloco sufocante são explícitos; efeitos de spell do host delegados. Sem `WorldEffectPolicy` ou veto provado. |
| Mana / custos | Nenhum débito de mana ou moeda nos métodos de ataque/summon; host possui a semântica de recurso de cast. |
| Cooldown / duração | Contadores 120/180 por chamada de `handleAttackLogic`; verificação de summon a cada 240 ticks de entidade; intervalo de melee e cooldown/duração de spell do host são separados. |
| Dano / cura | Fator 0,75 de projétil e defesas de queda/fogo locais; melee chama `doHurtTarget` do host/vanilla com espada equipada. Sem fórmula de cura independente. |
| Alvo / equipes | Aliança por família/tag, seleção de alvo mais próximo, LOS condicional e alcance herdado devem ser preservados; Lunge não tem LOS local. |
| Ritual | N/A: summon de minions é método de AI de entidade, sem registro de ritual, altar ou contrato de recurso de ritual. |
| Perks | Nenhum callback Black Arcana/RPG Skill Tree verificado. Não tratar pacote, animação, pedido de cast ou reset de invulnerabilidade como liquidação de dano bem-sucedida. |
| Persistência / rede | UUIDs de summon salvos, pacote de animação do host a jogadores que rastreiam e estado herdado; cooldowns e estado de ataque não são serializados localmente. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha e presentes no JAR SHA-exato: `data/acolyte/loot_table/entities/lieutenant.json`, `assets/acolyte/geo/entity/lieutenant.geo.json` e `assets/acolyte/textures/entity/lieutenant.png`, com hashes no [dossiê §6](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md). `LieutenantModel` não tem override local de recurso de animação: `getTextureResource` e `getModelResource`, ambos `(AbstractSpellCastingMob;)Lnet/minecraft/resources/ResourceLocation;`, PCs 0–3 cada, retornam constantes de `<clinit>()V` PCs 0–20 (`acolyte:textures/entity/lieutenant.png` e `acolyte:geo/entity/lieutenant.geo.json`). `LieutenantRenderer` PCs 0–18 usa model e shadow radius 0,65; `preRender` PCs 0–31 escala pose 1,3 em todos os eixos antes do host — escala visual distinta das dimensões de colisão registradas; `getRenderType` PCs 0–4 retorna entityTranslucent; `getPackedOverlay` PCs 0–22 empacota u com v(deathTime>0), sem usar hurtTime no teste local. Ambient/hurt/death usam KEEPER_IDLE/HURT/DEATH do host; `playAmbientSound` PCs 0–23 volume 1 pitch inteiro 5–10×0,1; `playStepSound` PCs 0–17 KEEPER_STEP volume 0,25/pitch 1; `nextStep()` PCs 0–8 moveDist+0,8; `playSwingSound`/`playImpactSound` PCs 0–36 KEEPER_SWING/KEEPER_SWORD_IMPACT volume 1 pitch inteiro 9–13×0,1. Auditoria: 59 checagens SHA-exatas, 51 recursos, 0 falhas.

`NOT_TESTED`: hash/host instalado, dano final da espada empunhada, resolução enum pacote→animação visual, interpretação de countdown/frames de hit, resets repetidos de invulnerabilidade, lunge através de LOS obstruído, aceitação de cast do host versus contadores, limite de dois summons sob unload/restart, rejeição de adição de entidade, limpeza na morte em outra dimensão, mutação de bloco/proteção e coexistência com multiplayer/Epic Fight. **Nenhum hook de runtime ou certificação é promovido.**

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe, enum de ataque e assets no JAR SHA-exato; nenhuma spell nova. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Goals, defesas, contadores, melee/lunge, summon e limpeza lidos em bytecode. | Esta ficha, seções 2–3 e §6 |
| Parâmetros e escala | 0,75; 120/180; 240; 0,375; frames e comprimentos em §4; loot. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §3–4 |
| Alvo, área, duração | Sem spell própria; alcance herdado, LOS condicional e timers de IA ≠ cooldown de spell. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | Nenhum custo de mana/XP de perk/Mastery nos métodos locais. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (AI/melee/summon) → Iron's (spells/frames) → vanilla (dano/entidades). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode, JSON e assets SHA-exatos; runtime e QA físico pendentes. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §5–6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
