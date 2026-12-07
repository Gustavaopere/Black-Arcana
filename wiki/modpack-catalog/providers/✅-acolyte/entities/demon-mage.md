# Demon Mage — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classes/recursos: `DemonMageEntity`, `ModEntityRegistry`, `WizardAttackGoal` do host, tabela `data/acolyte/loot_table/entities/demon_mage.json`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

ID de registro **`acolyte:demon_mage`**, classe `net.raptorzizi.acolyte.entity.mobs.wizards.demon.DemonMageEntity`, um tipo de entidade. `getArchetypeName()Ljava/lang/String;`, PCs 0–2, devolve `demon/mage`. O comportamento compartilhado de alianças, perfil, callbacks de cast e persistência vive em [demon-family](demon-family.md); os loadouts ponderados vivem em [profiles/demon-mage](../profiles/demon-mage.md). Não há `AbstractSpell` próprio nem novo ID semântico de magia: **+0 spells Acolyte**.

Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`. O conflito publisher ARR / TOML MIT permanece registrado sem inferir licença de redistribuição. Nenhum código, disassembly ou asset é reproduzido aqui.

## 2. Ativação, causalidade e condições

`registerArchetypeGoals()V`: perfil selecionado nulo retorna nos PCs 0–7. Com `barrageSpell` não nulo (PCs 8–62), `SpellBarrageGoal` do Iron's entra com prioridade 1, limites de nível 1/1, intervalo `[barrageAttackInterval,barrageAttackInterval+20]` e contagem de projéteis do perfil; descritor `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIIII)V`.

PCs 65–142 criam o `WizardAttackGoal` do Iron's com velocidade 1,25 e intervalo `[attackInterval,attackInterval+20]`; `setSpellQuality(FF)` recebe `[spellsQuality,spellsQuality+0.1]`; `setSpells(Ljava/util/List;Ljava/util/List;Ljava/util/List;Ljava/util/List;)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` recebe listas de ataque, defesa, mobilidade e utilidade nessa ordem. O construtor é `(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;DII)V`. Um spell de uso único não nulo nos PCs 143–186 é configurado **no goal wizard do host** com delay `[singleUseSpellDelay,singleUseSpellDelay+20]` e níveis 1/1; o goal configurado é instalado na prioridade 2 nos PCs 187–193. Este role **não** instancia o `SingleUseSpellGoal` autônomo do Acolyte. A seleção exata de nível por quality, visibilidade/distância, duração e dano/cura de spell pertencem ao Iron's: esta classe fornece fórmula independente para nenhum deles.

## 3. Efeitos primários e secundários

Esta classe apenas compõe goals e fornece operandos. Os efeitos de spell do barrage e do wizard pertencem ao Iron's; o custo de mana, a aceitação de cast, a duração e os efeitos finais são resolvidos no host. Um pedido de cast do goal não é registro de efeito aceito. Não há cura, status, teleporte, summon, AOE ou modificação de bloco local neste role.

Não há override local de ambient/death/hurt: o som de hurt compartilhado de demônio é VILLAGER_HURT e os demais são herdados.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Atributos registrados | `prepareAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, PCs 0–37: ATTACK_DAMAGE=0, MAX_HEALTH=30, FOLLOW_RANGE=24, MOVEMENT_SPEED=0.25. Baseline; perfil/equipamento alteram o efetivo. |
| Entidade | `ModEntityRegistry.lambda$static$0()Lnet/minecraft/world/entity/EntityType;`, PCs 0–36: MONSTER, 0,6×1,8, tracking range 64. `shouldDespawnInPeaceful()Z`, PCs 0–1, retorna true. Tracking ≠ alcance de spell. |
| Barrage | prioridade 1; níveis 1/1; `[barrageAttackInterval,barrageAttackInterval+20]`; contagem do perfil. |
| Wizard | velocidade 1,25; `[attackInterval,attackInterval+20]`; quality `[spellsQuality,spellsQuality+0.1]`; níveis 1/1 do single-use no próprio goal; prioridade 2. |
| Loot | `data/acolyte/loot_table/entities/demon_mage.json`: 2 pools, 1 roll cada, `bonus_rolls=0`; essência 0–4 + looting 0–1; scroll quality 0–0,3 com killed-by-player e chance dependente de looting; chifre uniform 0–0,5. Alternativas de uma mesma pool, não drops independentes garantidos. |

Todos os valores são construídos no bytecode ou gravados no recurso; não são frequência observada, garantia de spawn, preço ou cooldown efetivo.

## 5. Grafo técnico e consumidores

Cadeia: perfil de `demon/mage` → `registerArchetypeGoals` → `SpellBarrageGoal` / `WizardAttackGoal` (com single-use configurado no host) → cast requests ao Iron's → efeitos de spell do host. A seleção de alvo e o follow range vêm da família compartilhada e dos atributos. Consumidores finais de spell são Iron's; dano e liquidação são vanilla. Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém a composição de goals, os operandos de quality/intervalo e a tabela de aquisição; Iron's detém spells, mana, cast e animação; vanilla detém dano e loot. O ciclo de perfil, seleção de pele e as chaves NBT (`SkinVariant`, `BiomeFolder`, `ArchetypeProfile`) são da base em [demon-family](demon-family.md). Este role não declara ownerUUID, savedata própria nem caster jogador. Cast request não é efeito aceito.

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Efeitos | Spell effects Iron's-owned; esta classe não implementa efeito de spell. |
| Mana / custos | Nenhum débito de mana local; nenhuma moeda de recrutamento para este tipo. |
| Cooldown / duração | Intervalos de role explícitos; cooldown/cast duration do host delegados. |
| Dano / cura | Atributos base/perfil/equipamento e spells do host determinam o resultado; sem fórmula final independente. |
| Alvo / equipes | Target goals da família, filtro de aliança e alcance/visibilidade do goal; follow/tracking são grandezas distintas. |
| Ritual | N/A: nenhum registro, objeto ou callback de ritual. |
| Perks | Nenhum mutador Black Arcana/RPG Skill Tree verificado; pontos observáveis não são hooks homologados. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha e presentes no JAR SHA-exato: `data/acolyte/loot_table/entities/demon_mage.json` e as texturas `assets/acolyte/textures/entity/generic_skin/{desert,jungle,plains,savanna,snowy,swamp,taiga}/demon{0,1,2}.png`, com hashes no [dossiê §6](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md). A auditoria reexecutou `javap -p -s -c -constants`, 59 checagens SHA-exatas em 10 fichas, 51 recursos e 4 tabelas de loot, todos presentes, 0 falhas.

`NOT_TESTED`: hash instalado, boot dedicado, reload de perfil, ordem de cast do host, dano de projétil/corpo a corpo, friendly fire, multiplayer, proteção, animações e QA físico. A segunda leitura crítica não encontrou divergência de bytecode nesta ficha.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe e arquétipo no JAR SHA-exato; um tipo registrado. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Goals, guards e composição de wizard lidos em bytecode; efeito host delegado. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Atributos, prioridades, intervalos, quality e loot em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §3–4 |
| Alvo, área, duração | Sem AOE própria; alvo de family/goal; tracking 64 ≠ alcance de spell. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: nenhum custo de mana/XP/Mastery nesta superfície. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (AI) → Iron's (spells/cast/mana) → vanilla (dano/loot). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e JSON SHA-exatos; runtime e QA físico pendentes. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §5–6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
