# Demon Warrior — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classes/recursos: `DemonWarriorEntity`, `ModEntityRegistry`, `WarriorMeleeGoal`, `data/acolyte/loot_table/entities/demon_warrior.json`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

ID de registro **`acolyte:demon_warrior`**, classe `net.raptorzizi.acolyte.entity.mobs.wizards.demon.DemonWarriorEntity`, um tipo de entidade. `getArchetypeName()Ljava/lang/String;`, PCs 0–2, devolve `demon/warrior`. O comportamento compartilhado de alianças, perfil, callbacks de cast e persistência vive em [demon-family](demon-family.md); os loadouts ponderados vivem em [profiles/demon-warrior](../profiles/demon-warrior.md). Não há `AbstractSpell` próprio nem novo ID semântico de magia: **+0 spells Acolyte**.

Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`. O conflito publisher ARR / TOML MIT permanece registrado sem inferir licença de redistribuição. Nenhum código, disassembly ou asset é reproduzido aqui.

## 2. Ativação, causalidade e condições

`registerArchetypeGoals()V`: perfil selecionado nulo retorna nos PCs 0–7. Com `barrageSpell` não nulo (8–62), `SpellBarrageGoal` do Iron's entra com prioridade 1, níveis 1/1, intervalo `[barrageAttackInterval,barrageAttackInterval+20]` e contagem do perfil; descritor `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIIII)V`.

PCs 65–112 instalam o [SingleUseSpellGoal](../goals/single-use-spell.md) na prioridade 2 quando o perfil tem spell. Construtor `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIII)V` com níveis 1/1 e delay `[singleUseSpellDelay,singleUseSpellDelay+20]`; é um goal local, distinto da política de single-use do wizard do mage.

PCs 115–169 calculam intervalo `m=attackInterval/2` (divisão inteira Java) e `m+10`; constroem [WarriorMeleeGoal](../goals/warrior-melee.md) com velocidade 1, combo chance 0,3, intervalo `[m,m+10]`, modificador de movimento de melee 1,3, instalado na prioridade 3. Construtor `(Lio/redspace/ironsspellbooks/entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob;FII)V`. Alcance, frames de animação e liquidação de `doHurtTarget` pertencem ao goal e à superclasse animated-warlock do Iron's; o atributo 3,5 não é substituído independentemente pela fórmula de alcance do host. PCs 172–202 acrescentam stroll aquático prioridade 4/velocidade 1 e random look prioridade 5.

## 3. Efeitos primários e secundários

Esta classe compõe goals e fornece operandos; os efeitos de spell do barrage e do single-use pertencem ao Iron's. O dano final de melee é liquidado no goal/host/vanilla; a classe não fornece multiplicador de dano independente. Um pedido de cast ou uma animação não é efeito aceito. Não há cura, status, teleporte, summon, AOE ou modificação de bloco local neste role.

Apresentação de melee: construtor `(Lnet/minecraft/world/entity/EntityType;Lnet/minecraft/world/level/Level;)V`, PCs 6–45, inicializa fila de animação vazia e controller `keeper_animations` (transição 0) e instala controls locais de olhar/mover. `playAnimation(Ljava/lang/String;)V`, PCs 0–27, enfileira RawAnimation nomeada e registra exceções capturadas. `predicate(Lsoftware/bernie/geckolib/animation/AnimationState;)Lsoftware/bernie/geckolib/animation/PlayState;`, PCs 0–32, reseta controller, aplica/limpa animação enfileirada e retorna CONTINUE. `registerControllers(...)`, PCs 0–14, acrescenta melee aos controllers herdados; `isAnimating()Z`, PCs 0–25, combina estado não-STOPPED do controller de melee com o estado herdado.

Controle de olhar anônimo `$1.rotateTowards(FFF)F`, PCs 0–10, multiplica o limite de rotação por 2,5; `resetXRotOnTick()Z`, PCs 0–15, reseta pitch somente sem alvo. Controle de movimento `$2.strafe(FF)V`, PCs 0–6, passa o valor frontal e força strafe lateral zero; `$2.rotlerp(FFF)F`, PCs 0–60, preserva rotação enquanto a distância horizontal ao destino ao quadrado for menor que 0,5, senão passa limite×0,25 à vanilla. `createNavigation(Lnet/minecraft/world/level/Level;)Lnet/minecraft/world/entity/ai/navigation/PathNavigation;` retorna NotIdioticNavigation do host sem chamada local de abrir portas (PCs 0–9).

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Atributos registrados | `prepareAttributes()...Builder;`, PCs 0–53: ATTACK_DAMAGE=0, MAX_HEALTH=30, FOLLOW_RANGE=24, MOVEMENT_SPEED=0.25, ATTACK_KNOCKBACK=0, ENTITY_INTERACTION_RANGE=3.5. Baseline. |
| Entidade | `ModEntityRegistry.lambda$static$1()Lnet/minecraft/world/entity/EntityType;`, PCs 0–36: MONSTER, 0,6×1,8, tracking range 64. `shouldDespawnInPeaceful()Z` retorna true. |
| Barrage | prioridade 1; níveis 1/1; `[barrageAttackInterval,barrageAttackInterval+20]`; contagem do perfil. |
| Single-use | prioridade 2; níveis 1/1; `[singleUseSpellDelay,singleUseSpellDelay+20]`. |
| Melee | `m=attackInterval/2` (inteiro), `m+10`; velocidade 1; combo 0,3; modificador de movimento 1,3; prioridade 3. |
| Apresentação | transição 0; `rotateTowards` ×2,5; limiar de distância² 0,5; `rotlerp` ×0,25. |
| Loot | `data/acolyte/loot_table/entities/demon_warrior.json`: 2 pools, 1 roll cada, `bonus_rolls=0`; essência 0–4 + looting 0–1; scroll quality 0–0,3 com killed-by-player e chance dependente de looting; chifre uniform 0–0,5. Alternativas de uma mesma pool, não drops independentes garantidos. |

Todos os valores são construídos no bytecode ou gravados no recurso; não são frequência observada, garantia de spawn, preço ou cooldown efetivo.

## 5. Grafo técnico e consumidores

Cadeia: perfil de `demon/warrior` → `registerArchetypeGoals` → `SpellBarrageGoal` / `SingleUseSpellGoal` / `WarriorMeleeGoal` → cast requests ao Iron's e `doHurtTarget` ao host → colisão/dano vanilla. O som local de hurt compartilhado é VILLAGER_HURT; os demais são herdados. Consumidores finais: Iron's (spells/animação) e vanilla (dano/loot). Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém composição de goals, operandos de melee/animação e tabela de aquisição; Iron's detém cast, spell e superclasse de melee animada; vanilla detém dano e loot. Os booleanos e a fila de animação são estado de apresentação sem writer de NBT local neste role. Persistência de perfil/pele é da base em [demon-family](demon-family.md). Não há owner/recruit, savedata própria nem caster jogador aqui.

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Efeitos | Spell effects Iron's-owned; dano final de melee liquidado no host/vanilla. |
| Mana / custos | Nenhum débito de mana local; nenhuma moeda de recrutamento para este tipo. |
| Cooldown / duração | Intervalos de role explícitos; cooldown/cast duration do host delegados. |
| Dano / cura | Combo, intervalo e modificador são operandos; sem fórmula final independente. |
| Alvo / equipes | Family target goals/filtro de aliança; follow/tracking são grandezas distintas. |
| Ritual | N/A: nenhum registro, objeto ou callback de ritual. |
| Perks | Nenhum mutador Black Arcana/RPG Skill Tree verificado; pontos observáveis não são hooks homologados. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha e presentes no JAR SHA-exato: `data/acolyte/loot_table/entities/demon_warrior.json` e as texturas `assets/acolyte/textures/entity/generic_skin/{desert,jungle,plains,savanna,snowy,swamp,taiga}/demon{0,1,2}.png`, com hashes no [dossiê §6](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md). A auditoria reexecutou `javap -p -s -c -constants`, 59 checagens SHA-exatas em 10 fichas, 51 recursos e 4 tabelas de loot, todos presentes, 0 falhas.

`NOT_TESTED`: hash instalado, boot dedicado, reload de perfil, ordem de cast do host, frames de hit de melee, dano final, friendly fire, multiplayer, proteção, animações e QA físico. A segunda leitura crítica não encontrou divergência de bytecode nesta ficha.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe e arquétipo no JAR SHA-exato; um tipo registrado. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Goals, divisão de intervalo, combo e animação lidos em bytecode. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Atributos, prioridades, `m=attackInterval/2`, 0,3/1,3 e loot em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §3–4 |
| Alvo, área, duração | Sem AOE própria; alvo de family/goal; tracking 64 ≠ alcance de spell. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: nenhum custo de mana/XP/Mastery nesta superfície. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (AI/melee) → Iron's (spells/animação) → vanilla (dano/loot). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e JSON SHA-exatos; runtime e QA físico pendentes. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §5–6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
