# Demon family — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classes/recursos: `DemonEntity`, `DemonModel`, `DemonRenderer`, `ModUtils.checkDemonSpawnRules`, 21 texturas `generic_skin/demon{0,1,2}.png`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Esta é uma ficha de **suporte familiar**, não um ID registrado: não existe `acolyte:demon`. Ela cobre a base abstrata `net.raptorzizi.acolyte.entity.mobs.wizards.demon.DemonEntity`, `DemonModel` e `DemonRenderer`, compartilhados por [demon-mage](demon-mage.md), [demon-warrior](demon-warrior.md) e [demon-archer](demon-archer.md). Cada tipo concreto herda `AbstractSpellCastingMob` do Iron's e a família Enemy. O recorte mantém **8 IDs registrados no total**, sem fabricar um nono.

Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`. Conflito ARR/MIT registrado; nenhuma implementação, disassembly ou asset reproduzido. **+0 spells próprias**; todos os efeitos de spell citados são Iron's-owned.

## 2. Ativação, causalidade e condições

`registerGoals()V`, PCs 0–91: float prioridade 0; goals de role; patrulha do host prioridade 8 com raio 30/velocidade 0,75; look-at-player prioridade 9/alcance 8; recuperação prioridade 10; target goals. `registerTargetGoals()V`, PCs 0–117: alvos mais próximos atacáveis com checagem de visão — `HumanEntity` prioridade 1, jogador 2, `NeutralWizard` do host 4, retaliação por dano 5, golem 6, `Villager` 7. Nenhum raio de alvo novo é fornecido; `FOLLOW_RANGE` de cada role alimenta a seleção host/vanilla. `isLeftHanded()Z` retorna false.

`isAlliedTo(Lnet/minecraft/world/entity/Entity;)Z`, PCs 0–27, aceita aliados herdados, todo `DemonEntity` e `LieutenantEntity`. `hurt(Lnet/minecraft/world/damagesource/DamageSource;F)Z`, PCs 0–27, rejeita dano cuja **entidade causadora** é demon ou lieutenant e delega o valor inalterado ao host. Não há checagem independente de entidade de projétil direto nem chamada ampla a `isAlliedTo` neste filtro local.

`checkDemonSpawnRules(Lnet/minecraft/world/entity/EntityType;Lnet/minecraft/world/level/ServerLevelAccessor;Lnet/minecraft/world/entity/MobSpawnType;Lnet/minecraft/core/BlockPos;Lnet/minecraft/util/RandomSource;)Z` em `ModUtils`, PCs 0–86: se o accessor é `ServerLevel`, a gamerule de spawn natural de demônios pode rejeitar; também rejeita `NO_DEFAULT_MONSTERS`, Peaceful, escuridão insuficiente e falha em `Monster.checkMobSpawnRules`. Diferente dos humanos, não há caixa de exclusão de 300 blocos. O predicado não spawna nem garante perfil/bioma.

## 3. Efeitos primários e secundários

Esta base não cria spell nem dano próprio. `initiateCastSpell(Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;I)V`, PCs 0–22, resolve animação de início via `ModUtils`, guarda a spell e repassa o nível inalterado ao host. `castComplete()V`, PCs 0–53, usa animação de fim LONG não pass-through quando disponível, inicia o reset de 20 ticks e chama a conclusão do host. `tick()V`, PCs 0–32, restaura `animationInstantCast` quando o delay zera. Custos, elegibilidade, efeitos e aceitação de cast permanecem no Iron's: callback de animação não é efeito aceito.

`hurt` local pode **rejeitar** dano aliado; o dano aceito segue para o host. Não há cura, controle, teleporte, summon ou modificação de bloco nesta família.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado |
|---|---|
| Goals | prioridades 0/8/9/10; raio de patrulha 30, velocidade 0,75; look 8; delay de reset de animação 20 ticks. |
| Targets | prioridades 1, 2, 4, 5, 6, 7 conforme §2; nenhum raio fixo novo. |
| Aliança / dano | aliados herdados + `DemonEntity` + `LieutenantEntity`; causador demon/lieutenant é rejeitado; som `VILLAGER_HURT` por padrão. |
| `finalizeSpawn(...)` | PCs 0–203: captura atributos base; skin 0–2; roll ponderado de perfil; aplica stats; XP do perfil ou 15; sync; limpa/reconstrói ambos os selectors; equipa; nome customizado; resolve biome folder; finalização do host. |
| Equipamento | `populateDefaultEquipmentSlots(Lnet/minecraft/util/RandomSource;Lnet/minecraft/world/DifficultyInstance;)V`, PCs 0–146: perfil nulo não faz nada; cabeça ausente escolhe uniformemente 4 `DEMON_HORNS`; mão principal só se vazia; `applySlot` delega a `ArchetypeUtils`; sem offhand local. |
| NBT | `addAdditionalSaveData`, PCs 0–67: host + `SkinVariant`, `BiomeFolder`, `ArchetypeProfile` não nulo. `readAdditionalSaveData`, PCs 0–112: restaura skin/bioma, resolve perfil por role, aplica/synca stats e reconstrói selectors; não restaura XP do perfil, nome customizado nem equipamento. |
| Spawn rules | gamerule dedicada, `NO_DEFAULT_MONSTERS`, Peaceful, escuridão e `Monster.checkMobSpawnRules`; sem caixa 300. |
| Texturas | 21 PNG: `assets/acolyte/textures/entity/generic_skin/{desert,jungle,plains,savanna,snowy,swamp,taiga}/demon{0,1,2}.png`. |

**Divergência exata registrada:** `DemonEntity.<clinit>()V`, PCs 0–9, fixa `acolyte:textures/entity/generic_skin/plains/human0.png` como fallback. `getTextureLocation()Lnet/minecraft/resources/ResourceLocation;`, PCs 0–22, passa espécie `demon` a `ArchetypeUtils`, mas a constante de fallback aponta para a textura humana. A ficha registra o binário; não presume fallback demon.

## 5. Grafo técnico e consumidores

`captureBaseAttributes()V` (PCs 0–8) e `applyProfileStats()V` (PCs 0–12) delegam a `ArchetypeUtils`; o pipeline está em [archetype-loadout-pipeline](../systems/archetype-loadout-pipeline.md). `DemonModel.getTextureResource` e `getAnimationResource`, ambos `(Lio/redspace/ironsspellbooks/entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob;)Lnet/minecraft/resources/ResourceLocation;`, PCs 0–20 cada, selecionam textura/animação correntes ou fallback. `DemonRenderer(Lnet/minecraft/client/renderer/entity/EntityRendererProvider$Context;)V`, PCs 0–12, usa `DemonModel` e o renderer do host. Consumidores finais: Iron's e vanilla; nenhum consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém alianças, filtros de dano de entrada, ciclo de perfil, seleção de pele e arquivos de apresentação. Iron's detém cast, spell, animação base e `AbstractSpellCastingMob`. O estado salvo localmente cobre apenas `SkinVariant`/`BiomeFolder`/`ArchetypeProfile`; goal selectors são reconstruídos no load. Não há owner/recruit, savedata própria, sincronização de rede adicional nem regra de mudança de dimensão nesta base. Unload/reload, classe cliente/servidor e multiplayer permanecem `NOT_TESTED`.

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Efeitos | Spell effects e liquidação de dano SCSI-Iron's/vanilla; animação é apresentação. |
| Mana / recursos | Nenhum preço ou débito local; nenhum contrato de recrutamento para demônios. |
| Cooldown / duração | Reset de animação 20 ticks é local; delays de goals nas fichas de role; cooldown de spell delegado. |
| Dano / cura | Rejeição local explícita; dano aceito vai a `AbstractSpellCastingMob.hurt`; sem fórmula de cura. |
| Alvo / equipes | Regras locais precedem host/vanilla; observadores devem separar pedido, animação e efeito final. |
| Ritual | N/A: nenhuma identidade, altar, custo ou callback de ritual. |
| Perks | Nenhum callback verificado; potencial conceitual não é hook homologado. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha, presentes no JAR SHA-exato: as 21 texturas `assets/acolyte/textures/entity/generic_skin/{desert,jungle,plains,savanna,snowy,swamp,taiga}/demon{0,1,2}.png` e o fallback `assets/acolyte/textures/entity/generic_skin/plains/human0.png`, com hashes no [dossiê §6](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md). A auditoria reexecutou 59 checagens bytecode sobre o dump SHA-exato e validou 51 recursos, 0 ausentes, 0 falhas.

`NOT_TESTED`: perfis reais após reload, cast/host ordering, dano de projétil, friendly fire, posse em multiplayer, regiões protegidas, exatidão de efeito once-only e carregamento cliente/servidor. Nenhum destes resultados é inferido do bytecode.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Base compartilhada identificada; nenhum ID `acolyte:demon` fabricado. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | Goals, alvos, aliança, hurt e callbacks lidos em bytecode; efeito host delegado. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Prioridades, skin 0–2, XP 15, reset 20, chaves NBT e 21 texturas em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Sem AOE própria; alvos host/vanilla; 20 ticks são apresentação. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: sem custo de mana, XP de perk ou Mastery; XP de mob é comportamento do perfil. | Esta ficha, §4 |
| Integração e autoridade | Acolyte (base/perfil) → Iron's (cast) → vanilla (dano); fallback humano registrado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e assets SHA-exatos; runtime QA pendente. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §5–6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
