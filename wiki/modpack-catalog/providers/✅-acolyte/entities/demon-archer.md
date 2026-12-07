# Demon Archer — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classes/recursos: `DemonArcherEntity`, `ModEntityRegistry`, goal de arco, tabela `data/acolyte/loot_table/entities/demon_archer.json`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

ID de registro **`acolyte:demon_archer`**, classe `net.raptorzizi.acolyte.entity.mobs.wizards.demon.DemonArcherEntity`, um tipo de entidade. `getArchetypeName()Ljava/lang/String;`, PCs 0–2, devolve `demon/archer`. O comportamento compartilhado de alianças, perfil, callbacks de cast e persistência vive em [demon-family](demon-family.md); os loadouts ponderados vivem em [profiles/demon-archer](../profiles/demon-archer.md). Não há `AbstractSpell` próprio nem novo ID semântico de magia: **+0 spells Acolyte**.

Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`. O conflito publisher ARR / TOML MIT permanece registrado sem inferir licença de redistribuição. Nenhum código, disassembly ou asset é reproduzido aqui.

## 2. Ativação, causalidade e condições

`registerArchetypeGoals()V`: perfil selecionado nulo retorna nos PCs 0–7. Com `barrageSpell` não nulo (PCs 8–62), `SpellBarrageGoal` do Iron's entra com prioridade 1, limites de nível 1/1, intervalo `[barrageAttackInterval,barrageAttackInterval+20]` e contagem de projéteis do perfil. PCs 65–112 instalam o [SingleUseSpellGoal](../goals/single-use-spell.md) local com prioridade 2 quando o perfil tem spell, níveis 1/1 e delay `[singleUseSpellDelay,singleUseSpellDelay+20]`. PCs 115–140 instalam o [UniversalRangedGoal](../goals/universal-ranged.md) com prioridade 3, velocidade 1, `attackInterval` do perfil e argumento de navegação 15; PCs 143–157 acrescentam stroll aquático com prioridade 5/velocidade 1.

`performRangedAttack(Lnet/minecraft/world/entity/LivingEntity;F)V`, PCs 0–40, constrói uma stack ARROW comum e delega a construção a `ProjectileUtil.getMobArrow`, passando o float do callback e stack de arma nula. PCs 174–205 marcam `release=true`, `charge=false` e `attackAnimationTick=15`. O `tick()V` (PCs 0–117) decrementa esse contador somente no servidor; contador positivo na entrada ignora o ramo dependente de alvo naquele tick. Sem alvo com contador não positivo, charge/release são limpos. A ativação é AI de mob; não há casting de jogador nem porta de entrada Black Arcana.

## 3. Efeitos primários e secundários

A flecha recebe **dano base** `selectedProfile.getStatOverride("attack_damage",6)/2` (PCs 0–40): isso é entrada de dano, não dano final após velocidade, armadura, encantamentos ou eventos. Os efeitos de spell do barrage e do single-use pertencem ao Iron's; esta classe apenas compõe goals e fornece argumentos. O som local é ARROW_SHOOT nos PCs 139–171; os getters de ambiente/dano/morte usam EVOKER_AMBIENT / EVOKER_HURT / EVOKER_DEATH (PCs 0–3 cada). Não há cura, status, teleporte, AOE ou mudança de bloco local.

A solicitação de efeito do host não é registro de efeito aceito: colisão, dano e aplicação são vanilla/Iron's. O `bowPredicate` controla apenas apresentação (release com ANIMATION_INSTANT_CAST, charge com BOW_CHARGE_ANIMATION, senão STOP).

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Atributos registrados | `prepareAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, PCs 0–37: ATTACK_DAMAGE=0, MAX_HEALTH=40, FOLLOW_RANGE=32, MOVEMENT_SPEED=0.25. Baseline; perfil/equipamento alteram o efetivo. |
| Entidade | `ModEntityRegistry.lambda$static$2()Lnet/minecraft/world/entity/EntityType;`, PCs 0–36: MONSTER, 0,6×1,8, tracking range 64. `shouldDespawnInPeaceful()Z` retorna true. |
| Barrage | prioridade 1; níveis 1/1; `[barrageAttackInterval,barrageAttackInterval+20]`; contagem do perfil; descritor `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIIII)V`. |
| Single-use | prioridade 2; níveis 1/1; `[singleUseSpellDelay,singleUseSpellDelay+20]`; descritor `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIII)V`. |
| Ranged | prioridade 3; velocidade 1; `attackInterval`; argumento 15 limita navegação, não cada disparo; descritor `(Lnet/minecraft/world/entity/PathfinderMob;DIF)V`. |
| Mira | PCs 41–138: alvo em `getY(0.3333)` relativo à flecha; compensação `min(distânciaHorizontal×0,2,alturaAlvo×0,6)`. |
| `shoot(DDDFF)V` | velocidade `2.0f`; inaccuracy `14.0f − 4.0f × Difficulty.getId()` (peaceful/easy/normal/hard → 14/10/6/2), **sem `profile.tier` e sem clamp local nesta função**. A fórmula `3−tier` pertence ao Human Archer, não a este role. |
| Apresentação | timer 15 ticks; volume 1; pitch `1/(randomFloat×0,4+0,8)`; controller `bow_controller` com transição 2; `canFireProjectileWeapon` aceita BowItem/CrossbowItem, mas o callback cria flecha comum. |
| Loot | `data/acolyte/loot_table/entities/demon_archer.json`: 2 pools, 1 roll cada, `bonus_rolls=0`; essência 0–4 + looting 0–1; scroll quality 0–0,3 com chance dependente de looting; chifre uniform 0–0,5. Alternativas de uma mesma pool, não drops independentes garantidos. |

Todos os valores são construídos no bytecode ou gravados no recurso; não são frequência observada, garantia de spawn, preço ou cooldown efetivo.

## 5. Grafo técnico e consumidores

Cadeia: perfil de `demon/archer` → `registerArchetypeGoals` → `SpellBarrageGoal` / `SingleUseSpellGoal` / `UniversalRangedGoal` → `performRangedAttack` → `ProjectileUtil.getMobArrow` → `Arrow.shoot(DDDFF)V` → `level.addFreshEntity` → colisão/dano vanilla. O sistema sincronizado é `defineSynchedData(Lnet/minecraft/network/syncher/SynchedEntityData$Builder;)V`, PCs 0–29, com `release` e `charge` iniciando em false. Consumidores finais de spell são Iron's; o consumidor de dano é vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém a composição de goals, os operandos de projétil e a tabela de aquisição; Iron's detém spells e animações; vanilla detém flecha, colisão e dano. Os booleanos `release`/`charge` e o timer de animação são estado de entidade sem writer de NBT local nesta classe. A base compartilhada em [demon-family](demon-family.md) grava `SkinVariant`, `BiomeFolder` e `ArchetypeProfile` e reconstrói selectors no load. Não há ownerUUID, contrato de recrutamento, caster jogador ou savedata própria neste role.

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Efeitos | Spell effects Iron's-owned; colisão de flecha e dano final vanilla. |
| Mana / custos | Nenhum débito de mana local; nenhuma moeda de recrutamento para este tipo. |
| Cooldown / duração | Intervalos de role explícitos; 15 ticks são apresentação; cooldown/cast duration do host delegados. |
| Dano / cura | Entrada de dano base da flecha é local; liquidação delegada. |
| Alvo / equipes | Base familiar e filtros de goals; follow range 32 e tracking 64 são grandezas distintas. |
| Ritual | N/A: nenhum registro, objeto ou callback de ritual. |
| Perks | Nenhum mutador Black Arcana/RPG Skill Tree verificado; pontos observáveis não são hooks homologados. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recurso citado nesta ficha e presente no JAR SHA-exato: `data/acolyte/loot_table/entities/demon_archer.json` (hash no [dossiê §6](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md)). A auditoria reexecutou `javap -p -s -c -constants`, 59 checagens SHA-exatas em 10 fichas, 51 recursos e 4 tabelas de loot, todos presentes, 0 falhas.

`NOT_TESTED`: hash instalado, boot dedicado, reload de perfil, ordem de cast do host, dano/colisão da flecha, friendly fire, multiplayer, proteção, animações e QA físico. A correção da inaccuracy foi feita por segunda leitura do bytecode atual (`float 14.0f`, `float 4.0f`, `fmul`, `fsub`, sem `ArchetypeProfile.tier` neste método); a ficha anterior continha a fórmula do Human Archer.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe e arquétipo no JAR SHA-exato; um tipo registrado. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Goals, guards, timer e projeção verificados em bytecode; host resolve o efeito. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Atributos, prioridades, intervalos, mira, velocidade, inaccuracy e loot em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §3–4 |
| Alvo, área, duração | Sem AOE própria; alvo do goal e 15 ticks de apresentação; tracking 64 ≠ alcance de spell. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: nenhum custo de mana/XP/Mastery nesta superfície. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (AI/projeção) → Iron's (spells) → vanilla (flecha/dano). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e JSON SHA-exatos; runtime e QA físico pendentes. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §5–6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
