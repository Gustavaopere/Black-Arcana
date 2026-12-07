# Human Archer — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classes/recursos: `HumanArcherEntity`, `ModEntityRegistry`, `UniversalRangedGoal`, `ProjectileUtil.getMobArrow`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

ID de registro **`acolyte:human_archer`**, classe `net.raptorzizi.acolyte.entity.mobs.wizards.human.HumanArcherEntity`, um tipo de entidade. `getArchetypeName()Ljava/lang/String;`, PCs 0–2, devolve `human/archer`. O comportamento compartilhado de alianças, perfil, callbacks de cast e persistência vive em [human-family](human-family.md); os loadouts ponderados vivem em [profiles/human-archer](../profiles/human-archer.md). Não há `AbstractSpell` próprio nem novo ID semântico de magia: **+0 spells Acolyte**. Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`; conflito ARR/MIT registrado sem inferir licença de redistribuição. Nenhum código, disassembly ou asset é reproduzido aqui.

## 2. Ativação, causalidade e condições

`registerArchetypeGoals()V`: perfil selecionado nulo retorna nos PCs 0–7. Com `barrageSpell` não nulo (8–62), `SpellBarrageGoal` do Iron's entra com prioridade 1, níveis 1/1, intervalo `[barrageAttackInterval,barrageAttackInterval+20]` e contagem de projéteis do perfil; descritor `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIIII)V`. PCs 65–112 instalam o [SingleUseSpellGoal](../goals/single-use-spell.md) na prioridade 2 quando o perfil tem spell, construtor `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIII)V`, níveis 1/1, delay `[singleUseSpellDelay,singleUseSpellDelay+20]`. PCs 115–140 instalam o [UniversalRangedGoal](../goals/universal-ranged.md) na prioridade 3 com velocidade 1, `attackInterval` do perfil e argumento de navegação 15; construtor `(Lnet/minecraft/world/entity/PathfinderMob;DIF)V`. O valor 15 limita movimento, não cada disparo.

`performRangedAttack(Lnet/minecraft/world/entity/LivingEntity;F)V` PCs 0–40 cria stack ARROW comum e delega a `ProjectileUtil.getMobArrow` com o float do callback e stack de arma nula; assume perfil selecionado não nulo e não consome flechas de inventário localmente. PCs 41–138 miram de x/z do atirador ao alvo, em `getY(0.3333)` relativo à flecha, com compensação vertical `min(distânciaHorizontal×0,2,alturaAlvo×0,6)`. PCs 139–171 adicionam a flecha ao mundo (resultado booleano ignorado) e tocam ARROW_SHOOT com volume 1 e pitch `1/(randomFloat×0,4+0,8)`. Sem raycast local, checagem de bloco/proteção ou callback de acerto bem-sucedido neste método; alvo vem da família/goal e colisão/dano final da vanilla.

`tick()V` PCs 0–117 chama tick da família e decrementa no servidor o timer de apresentação; a zero limpa release e para uso de item. Timer positivo na entrada ignora o ramo dependente de alvo naquele tick; só com timer não positivo um alvo não nulo define charge=true, e alvo ausente limpa charge/release. `defineSynchedData(...)`, PCs 0–29, inicia ambos os booleanos em false; sem persistência NBT local para esses campos.

## 3. Efeitos primários e secundários

A flecha recebe **dano base** `selectedProfile.getStatOverride("attack_damage",6)/2` (PCs 26–37): entrada de dano, não dano final após velocidade, armadura, encantamentos ou eventos. Velocidade `2.0f` e inaccuracy `3−profile.tier` sem clamp local (tiers 1/2/3 → 2/1/0). Os efeitos de spell do barrage e do single-use pertencem ao Iron's; esta classe apenas compõe goals e fornece operandos. Um pedido de cast não é efeito aceito. Não há cura, status, teleporte, summon, AOE ou modificação de bloco local.

Apresentação: `bowPredicate(Lsoftware/bernie/geckolib/animation/AnimationState;)Lsoftware/bernie/geckolib/animation/PlayState;`, PCs 0–83, prioriza release com ANIMATION_INSTANT_CAST do host, senão charge com BOW_CHARGE_ANIMATION, senão STOP. `registerControllers(...)`, PCs 0–14, acrescenta `bow_controller` aos controllers herdados; construtor `(Lnet/minecraft/world/entity/EntityType;Lnet/minecraft/world/level/Level;)V`, PCs 11–29, usa transição 2. `canFireProjectileWeapon(Lnet/minecraft/world/item/ProjectileWeaponItem;)Z`, PCs 0–19, aceita BowItem e CrossbowItem embora o callback construa flecha comum. Sound getters locais: EVOKER_AMBIENT / EVOKER_HURT / EVOKER_DEATH (PCs 0–3 cada).

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Atributos registrados | `prepareAttributes()...Builder;`, PCs 0–37: ATTACK_DAMAGE=0, MAX_HEALTH=40, FOLLOW_RANGE=32, MOVEMENT_SPEED=0.25. Baseline. |
| Entidade | `ModEntityRegistry.lambda$static$5()Lnet/minecraft/world/entity/EntityType;`, PCs 0–36: MONSTER, 0,6×1,8, tracking range 64. `shouldDespawnInPeaceful()Z` retorna true. |
| Barrage | prioridade 1; níveis 1/1; `[barrageAttackInterval,barrageAttackInterval+20]`; contagem do perfil. |
| Single-use | prioridade 2; níveis 1/1; `[singleUseSpellDelay,singleUseSpellDelay+20]`. |
| Ranged | prioridade 3; velocidade 1; `attackInterval`; argumento 15 limita navegação, não disparo. |
| Mira | PCs 41–138: `getY(0.3333)`; compensação `min(horizontal×0,2,altura×0,6)`. |
| `shoot(DDDFF)V` | velocidade `2.0f`; inaccuracy `3−profile.tier` (tiers 1/2/3 → 2/1/0), sem clamp local. A fórmula `14−4×Difficulty.getId()` pertence ao Demon Archer, não a este role. |
| Apresentação | timer 15 ticks; ARROW_SHOOT volume 1, pitch `1/(random×0,4+0,8)`; `bow_controller` transição 2. |

Todos os valores são construídos no bytecode; não são frequência observada, garantia de acerto ou dano final.

## 5. Grafo técnico e consumidores

Cadeia: perfil de `human/archer` → `registerArchetypeGoals` → `SpellBarrageGoal` / `SingleUseSpellGoal` / `UniversalRangedGoal` → `performRangedAttack` → `ProjectileUtil.getMobArrow` → `Arrow.shoot(DDDFF)V` → `level.addFreshEntity` → colisão/dano vanilla. `defineSynchedData` sincroniza release/charge. Consumidores finais de spell são Iron's; o consumidor de dano é vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém composição de goals, operandos de projétil e timings de apresentação; Iron's detém spells e animação base; vanilla detém flecha, colisão e dano. Booleanos `release`/`charge` e timer são estado de entidade sem writer de NBT local neste role. A base em [human-family](human-family.md) grava `SkinVariant`, `BiomeFolder`, `OrderedToStay`, state de raiva e `ArchetypeProfile`, reconstruindo selectors no load; o contrato de recrutamento em [recruitment-contract](../systems/recruitment-contract.md) é separado. Não há caster jogador neste role.

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Efeitos | Spell effects Iron's-owned; colisão de flecha e dano final vanilla. |
| Mana / custos | Nenhum débito de mana local; recrutamento temporário usa o [contrato de esmeralda](../systems/recruitment-contract.md). |
| Cooldown / duração | Intervalos de role explícitos; 15 ticks são apresentação; cooldown/cast duration do host delegados. |
| Dano / cura | Entrada de dano base da flecha é local; liquidação delegada. |
| Alvo / equipes | Family target goals/filtro de aliança; follow range 32 e tracking 64 são grandezas distintas. |
| Ritual | N/A: nenhum registro, objeto ou callback de ritual. |
| Perks | Nenhum mutador Black Arcana/RPG Skill Tree verificado; pontos observáveis não são hooks homologados. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha e presentes no JAR SHA-exato: as texturas `assets/acolyte/textures/entity/generic_skin/{desert,jungle,plains,savanna,snowy,swamp,taiga}/human{0,1,2}.png`, com hashes no [dossiê §6](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md). A auditoria reexecutou `javap -p -s -c -constants`, 59 checagens SHA-exatas em 10 fichas, 51 recursos e 4 tabelas de loot, todos presentes, 0 falhas.

`NOT_TESTED`: hash instalado, boot dedicado, reload de perfil, ordem de cast do host, dano/colisão da flecha, friendly fire, multiplayer, proteção, animações e QA físico. A segunda leitura crítica confirmou `3−ArchetypeProfile.tier` nesta classe e a divergência do Demon Archer (`14−4×Difficulty.getId()`), sem outras divergências.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe e arquétipo no JAR SHA-exato; um tipo registrado. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Goals, guards, timer e projeção lidos em bytecode; host resolve o efeito. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Atributos, prioridades, mira, velocidade, inaccuracy `3−tier` em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Sem AOE própria; alvo do goal e 15 ticks de apresentação; tracking 64 ≠ alcance. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | Recrutamento temporário via esmeralda; nenhum custo de mana/Mastery. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (AI/projeção) → Iron's (spells) → vanilla (flecha/dano). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e assets SHA-exatos; runtime e QA físico pendentes. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §5–6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
