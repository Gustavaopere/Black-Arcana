# Human Warrior — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classes/recursos: `HumanWarriorEntity`, `ModEntityRegistry`, `WarriorMeleeGoal`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

ID de registro **`acolyte:human_warrior`**, classe `net.raptorzizi.acolyte.entity.mobs.wizards.human.HumanWarriorEntity`, um tipo de entidade. `getArchetypeName()Ljava/lang/String;`, PCs 0–2, devolve `human/warrior`. O comportamento compartilhado de alianças, perfil, callbacks de cast e persistência vive em [human-family](human-family.md); os loadouts ponderados vivem em [profiles/human-warrior](../profiles/human-warrior.md). Não há `AbstractSpell` próprio nem novo ID semântico de magia: **+0 spells Acolyte**. Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`; conflito ARR/MIT registrado sem inferir licença de redistribuição. Nenhum código, disassembly ou asset é reproduzido aqui.

## 2. Ativação, causalidade e condições

`registerArchetypeGoals()V`: perfil selecionado nulo retorna nos PCs 0–7. Com `barrageSpell` não nulo (8–62), `SpellBarrageGoal` do Iron's entra com prioridade 1, níveis 1/1, intervalo `[barrageAttackInterval,barrageAttackInterval+20]` e contagem de projéteis do perfil; descritor `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIIII)V`.

PCs 65–112 instalam o [SingleUseSpellGoal](../goals/single-use-spell.md) na prioridade 2 quando o perfil tem spell, construtor `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIII)V`, níveis 1/1, delay `[singleUseSpellDelay,singleUseSpellDelay+20]`. PCs 115–169 calculam `m=attackInterval/2` (divisão inteira Java) e `m+10`; constroem [WarriorMeleeGoal](../goals/warrior-melee.md) com velocidade 1, combo chance 0,3, intervalo `[m,m+10]`, modificador de movimento 1,3, na prioridade 3. Construtor `(Lio/redspace/ironsspellbooks/entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob;FII)V`. Alcance, frames e `doHurtTarget` pertencem ao goal e à superclasse animated-warlock do Iron's; o atributo 3,5 não substitui a fórmula de alcance do host.

## 3. Efeitos primários e secundários

Esta classe compõe goals e fornece operandos; efeitos de spell do barrage e do single-use pertencem ao Iron's, e o dano final de melee é liquidado no goal/host/vanilla. Sem multiplicador de dano independente, cura, status, teleporte, summon, AOE ou modificação de bloco local.

Apresentação de melee: construtor `(Lnet/minecraft/world/entity/EntityType;Lnet/minecraft/world/level/Level;)V`, PCs 6–45, inicializa fila de animação vazia e controller `keeper_animations` (transição 0) e instala controls locais. `playAnimation(Ljava/lang/String;)V`, PCs 0–27, enfileira RawAnimation nomeada e registra exceções capturadas. `predicate(Lsoftware/bernie/geckolib/animation/AnimationState;)Lsoftware/bernie/geckolib/animation/PlayState;`, PCs 0–32, reseta controller, aplica/limpa animação e retorna CONTINUE. `registerControllers(...)`, PCs 0–14, acrescenta melee aos controllers herdados; `isAnimating()Z`, PCs 0–25, combina estado não-STOPPED do controller de melee com o herdado.

Controle de olhar anônimo `$1.rotateTowards(FFF)F`, PCs 0–10, multiplica o limite por 2,5; `resetXRotOnTick()Z`, PCs 0–15, reseta pitch só sem alvo. `$2.strafe(FF)V`, PCs 0–6, passa valor frontal e força strafe lateral zero; `$2.rotlerp(FFF)F`, PCs 0–60, preserva rotação abaixo de distância² 0,5, senão passa limite×0,25 à vanilla. `createNavigation(Lnet/minecraft/world/level/Level;)Lnet/minecraft/world/entity/ai/navigation/PathNavigation;`, PCs 0–16, retorna NotIdioticNavigation do host com portas habilitadas. Sound getters locais: EVOKER_AMBIENT / EVOKER_HURT / EVOKER_DEATH (PCs 0–3 cada).

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Atributos registrados | `prepareAttributes()...Builder;`, PCs 0–53: ATTACK_DAMAGE=0, MAX_HEALTH=60, FOLLOW_RANGE=24, MOVEMENT_SPEED=0.25, ATTACK_KNOCKBACK=0, ENTITY_INTERACTION_RANGE=3.5. Baseline. |
| Entidade | `ModEntityRegistry.lambda$static$4()Lnet/minecraft/world/entity/EntityType;`, PCs 0–36: MONSTER, 0,6×1,8, tracking range 64. `shouldDespawnInPeaceful()Z` retorna true. |
| Barrage | prioridade 1; níveis 1/1; `[barrageAttackInterval,barrageAttackInterval+20]`; contagem do perfil. |
| Single-use | prioridade 2; níveis 1/1; `[singleUseSpellDelay,singleUseSpellDelay+20]`. |
| Melee | `m=attackInterval/2` (inteiro), `m+10`; velocidade 1; combo 0,3; modificador 1,3; prioridade 3. |
| Apresentação | transição 0; `rotateTowards` ×2,5; limiar distância² 0,5; `rotlerp` ×0,25. |

Todos os valores são construídos no bytecode; não são frequência observada, garantia de acerto ou dano final.

## 5. Grafo técnico e consumidores

Cadeia: perfil de `human/warrior` → `registerArchetypeGoals` → `SpellBarrageGoal` / `SingleUseSpellGoal` / `WarriorMeleeGoal` → cast requests ao Iron's e `doHurtTarget` ao host → colisão/dano vanilla. Consumidores finais: Iron's (spells/animação) e vanilla (dano). Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém composição de goals, operandos de melee/animação e timings; Iron's detém cast, spell e superclasse de melee animada; vanilla detém dano. Fila e estado de animação são apresentação sem writer de NBT local neste role. A base em [human-family](human-family.md) detém alianças, persistência de perfil/pele e o contrato de recrutamento em [recruitment-contract](../systems/recruitment-contract.md).

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Efeitos | Spell effects Iron's-owned; dano final de melee liquidado no host/vanilla. |
| Mana / custos | Nenhum débito de mana local; recrutamento temporário via contrato de esmeralda. |
| Cooldown / duração | Intervalos de role explícitos; cooldown/cast duration do host delegados. |
| Dano / cura | Combo, intervalo e modificador são operandos; sem fórmula final independente. |
| Alvo / equipes | Family target goals/filtro de aliança; follow/tracking são grandezas distintas. |
| Ritual | N/A: nenhum registro, objeto ou callback de ritual. |
| Perks | Nenhum mutador Black Arcana/RPG Skill Tree verificado; pontos observáveis não são hooks homologados. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha e presentes no JAR SHA-exato: as texturas `assets/acolyte/textures/entity/generic_skin/{desert,jungle,plains,savanna,snowy,swamp,taiga}/human{0,1,2}.png`, com hashes no [dossiê §6](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md). A auditoria reexecutou `javap -p -s -c -constants`, 59 checagens SHA-exatas em 10 fichas, 51 recursos e 4 tabelas de loot, todos presentes, 0 falhas.

`NOT_TESTED`: hash instalado, boot dedicado, reload de perfil, ordem de cast do host, frames de hit de melee, dano final, friendly fire, multiplayer, proteção, animações e QA físico. A segunda leitura crítica não encontrou divergência de bytecode nesta ficha.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe e arquétipo no JAR SHA-exato; um tipo registrado. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Goals, divisão de intervalo, combo e animação lidos em bytecode. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Atributos, prioridades, `m=attackInterval/2`, 0,3/1,3 em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Sem AOE própria; alvo de family/goal; tracking 64 ≠ alcance de spell. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | Recrutamento via esmeralda; nenhum custo de mana/XP de perk/Mastery. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (AI/melee) → Iron's (spells/animação) → vanilla (dano). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e assets SHA-exatos; runtime e QA físico pendentes. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §5–6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
