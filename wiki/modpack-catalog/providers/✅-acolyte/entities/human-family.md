# Human family — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classes/recursos: `HumanEntity`, `HumanModel`, `HumanRenderer`, `ModUtils.checkHumanSpawnRules`/`resolveAnimFile`/`resolveBiomeFolder`, 21 texturas `generic_skin/.../human{0,1,2}.png`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Esta é uma ficha de **suporte familiar**, não um ID registrado: não existe `acolyte:human`. Cobre a base abstrata `net.raptorzizi.acolyte.entity.mobs.wizards.human.HumanEntity`, `HumanModel` e `HumanRenderer`, compartilhados por [human-mage](human-mage.md), [human-warrior](human-warrior.md) e [human-archer](human-archer.md). Todas derivam de `AbstractSpellCastingMob` do Iron's; `HumanEntity` também implementa contratos de companheiro e mob neutro. O recorte mantém **8 IDs registrados no total**, sem fabricar um nono. **+0 spells próprias**; efeitos referenciados são Iron's-owned. Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`; conflito ARR/MIT registrado sem inferir licença de redistribuição. Nenhuma implementação, disassembly ou asset é reproduzido aqui.

## 2. Ativação, causalidade e condições

`HumanEntity.registerGoals()V` instala float e open-door na prioridade 0 (PCs 0–30), [stay order](../goals/stay-order.md) na 2 (33–50), depois os goals de role (53–61). Follow-owner prioridade 6 com velocidade 1,399999976158142, distâncias 10 e 3, booleano false, distância final 20 (64–94); patrulha prioridade 7 com raio 30 e velocidade 0,75 (97–116); recuperação do host prioridade 8 (119–133); stroll aquático prioridade 9 velocidade 1 (136–151); look-at-player prioridade 10 alcance 8 e random look na 10 (154–189).

O seletor de alvo usa goals de owner-hurt-by, owner-hurt-target e copy-owner-target do host nas prioridades 1/2/3; hurt-by do host na 4 com predicado de aliança e array vazio de exclusão de alerta; protect-owner na 5; e um target nearest `Mob` vanilla na 4 com intervalo 5 e booleanos false/false (PCs 192–325). `lambda$registerGoals$2(Lnet/minecraft/world/entity/LivingEntity;)Z`, PCs 0–26, admite `Enemy` exceto `Creeper` apenas enquanto não recrutado. `lambda$registerGoals$1` com o mesmo descritor, PCs 0–5, retorna `isAlliedTo` para o hurt-by do host. Follow range é atributo, não raio de spell recém-fixado.

`createNavigation(Lnet/minecraft/world/level/Level;)Lnet/minecraft/world/entity/ai/navigation/PathNavigation;`, PCs 0–16, constrói NotIdioticNavigation do host e habilita abrir portas. `isLeftHanded()Z` retorna false. Tempo de raiva é sincronizado; `startPersistentAngerTimer()V`, PCs 0–22, amostra `200 + nextInt(200)`, isto é, 200–399 ticks; getters/setters de UUID de alvo de raiva e serialização herdada de mob neutro estão presentes; o `tick()V` local não invoca explicitamente rotina de atualização de raiva.

`isAlliedTo(Lnet/minecraft/world/entity/Entity;)Z`, PCs 0–119: aliados herdados, todo `AbstractVillager` e `IronGolem`; enquanto recrutado, o jogador exato dono e companheiros `HumanEntity` recrutados com o mesmo UUID não nulo também são aliados. Um humano não recrutado **não** é automaticamente aliado de todo outro humano por este método. `setTarget(Lnet/minecraft/world/entity/LivingEntity;)V`, PCs 0–50, recusa HumanEntity, `PriestEntity` do host, villagers, golems e outros aliados não nulos; alvos nulos/aceitos delegam ao setter do host. `hurt(Lnet/minecraft/world/damagesource/DamageSource;F)Z`, PCs 0–129, rejeita dano quando entidade causadora **ou** entidade direta é HumanEntity, PriestEntity, IronGolem ou AbstractVillager; rejeita ainda causador aliado ou entidade direta aliada distinta antes de passar o valor inalterado ao host. Estas checagens de fonte direta são mais amplas que a aliança de dono sozinha.

## 3. Efeitos primários e secundários

`initiateCastSpell(Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;I)V`, PCs 0–22, escolhe `currentAnimFile` pela animação de início de cast da spell via `ModUtils.resolveAnimFile`, retém a referência e repassa o **nível solicitado inalterado** ao host no PC 19. `castComplete()V`, PCs 0–53, opcionalmente resolve animação de fim para spell LONG com holder não pass-through, define `animResetDelay=20` e chama a conclusão do host. `tick()V`, PCs 0–40, chama tick do host e do contrato de companheiro, decrementa o delay e restaura `animationInstantCast` do host ao zerar. Nenhum callback prova acerto, débito de recurso ou efeito once-only.

`finalizeSpawn(...)`, PCs 0–203: captura atributos base, amostra uma de três skins, rola o perfil do role com `java.util.Random` semeado do random do host, aplica stats, define XP do perfil ou fallback 15, sincroniza perfil, limpa e registra novamente ambos os selectors, equipa, define/limpa nome customizado, resolve biome folder e chama finalização do host. Pesos, overrides, spell pools e reload pertencem ao [archetype pipeline](../systems/archetype-loadout-pipeline.md). Equipamento aplica cabeça/peito/pernas/pés do perfil; mão principal só quando vazia; sem offhand local.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado |
|---|---|
| Goals / alvo | prioridades 0,2,6,7,8,9,10 e 1/2/3/4/5; follow-owner velocidade 1,399999976158142, distâncias 10/3/20; patrulha raio 30/vel 0,75; look alcance 8; raiva 200–399 ticks. |
| Aliança / dano | aliados herdados + AbstractVillager + IronGolem + dono/companheiros recrutados; `hurt` rejeita HumanEntity/Priest/IronGolem/AbstractVillager e aliados antes de delegar. |
| NBT | `addAdditionalSaveData`, PCs 0–88: host + companheiro + `SkinVariant`, `BiomeFolder`, raiva persistente, `OrderedToStay` e `ArchetypeProfile` não nulo. `readAdditionalSaveData`, PCs 0–147: restaura esses campos, resolve perfil no role, aplica/synca e reconstrói selectors; não repopula equipamento nem restaura XP/nome. |
| Spawn rules | `ModUtils.checkHumanSpawnRules`, PCs 0–111: gamerule dedicada quando ServerLevel, `NO_DEFAULT_MONSTERS`, Peaceful, `Mob.checkMobSpawnRules` e **nenhum HumanEntity em caixa AABB inflada 300 em cada eixo**; sem teste de escuridão local. Caixa ≠ raio esférico de combate. |
| Animação | `animResetDelay=20`; `resolveAnimFile`, PCs 0–29, filtra namespace `irons_spellbooks` (`lambda$resolveAnimFile$0`, PCs 0–17) e mapeia `namespace:path` → `namespace:animations/path.json` (`lambda$resolveAnimFile$1`, PCs 0–16); senão fallback de instant-cast do host. |
| Bioma | `resolveBiomeFolder`, PCs 0–135, por substring do caminho: taiga, desert, jungle, savanna, snowy/frozen→snowy, swamp, badlands→desert, senão plains; biome ausente também dá plains. |
| Texturas | 21 PNG: `assets/acolyte/textures/entity/generic_skin/{desert,jungle,plains,savanna,snowy,swamp,taiga}/human{0,1,2}.png`; fallback `assets/acolyte/textures/entity/generic_skin/plains/human0.png`. |

`HumanModel.getTextureResource(Lio/redspace/ironsspellbooks/entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob;)Lnet/minecraft/resources/ResourceLocation;`, PCs 0–20, retorna o seletor de textura de HumanEntity ou fallback; `getAnimationResource` com o mesmo descritor retorna `currentAnimFile` ou animação instant-cast do host. O construtor de HumanRenderer, PCs 0–12, fornece HumanModel ao renderer do host; geometria/animação genéricas são herdadas do Iron's. Variantes não criam IDs nem loadouts extras.

## 5. Grafo técnico e consumidores

Cadeia: perfil do role → `finalizeSpawn`/load → `ArchetypeUtils` ([archetype pipeline](../systems/archetype-loadout-pipeline.md)) → goals/equipamento → `initiateCastSpell`/`castComplete` → host Iron's → efeito de spell. Contratos de companheiro em [recruitment contract](../systems/recruitment-contract.md) e menu em [confirmation protocol](../systems/recruit-confirmation-protocol.md). Consumidores finais: Iron's (cast/animação) e vanilla (dano/alvo). Sem consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém alianças, rejeição de friendly-fire, ciclo de perfil, seleção de pele e helpers de animação/bioma; Iron's detém cast, spell e `AbstractSpellCastingMob`; vanilla detém alvo/dano. Estado salvo localmente cobre `SkinVariant`/`BiomeFolder`/`ArchetypeProfile`, companheiro, raiva e `OrderedToStay`; selectors são reconstruídos no load. Não há savedata própria, sincronização adicional nem regra de mudança de dimensão nesta base. Unload/reload, carregamento cliente/servidor e multiplayer permanecem `NOT_TESTED`.

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Efeitos | Spell effects e dano final SCSI-Iron's/vanilla; animação é apresentação, não efeito aceito. |
| Mana / recursos | Sem preço ou débito local nos overrides de cast; recrutamento tem contrato de esmeralda separado. |
| Cooldown / duração | Reset de animação 20 ticks e raiva 200–399 são locais; delays de goals nas fichas de role; cooldown de spell delegado. |
| Dano / cura | Rejeição local explícita de friendly-fire; dano aceito vai a `AbstractSpellCastingMob.hurt`; sem fórmula de cura. |
| Alvo / equipes | Regras locais precedem host/vanilla; observador deve separar pedido de cast, animação e efeito final. |
| Ritual | N/A: nenhuma identidade, altar, custo ou callback de ritual nesta família. |
| Perks | Nenhum callback verificado; potencial conceitual não é hook homologado. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha, presentes no JAR SHA-exato: as 21 texturas `assets/acolyte/textures/entity/generic_skin/{desert,jungle,plains,savanna,snowy,swamp,taiga}/human{0,1,2}.png` e o fallback `assets/acolyte/textures/entity/generic_skin/plains/human0.png`, com hashes no [dossiê §6](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md). A auditoria reexecutou 59 checagens bytecode sobre o dump SHA-exato e validou 51 recursos, 0 ausentes, 0 falhas.

`NOT_TESTED`: perfis reais após reload, cast/host ordering, dano de projétil, friendly fire, posse em multiplayer, regiões protegidas, exatidão de efeito once-only e carregamento cliente/servidor. Nenhum destes resultados é inferido do bytecode.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Base compartilhada identificada; nenhum ID `acolyte:human` fabricado. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §2 |
| Comportamento | Goals, aliança, hurt, cast callbacks e spawn lidos em bytecode. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Prioridades, follow 1,399999976158142, raiva 200–399, caixa 300, 21 texturas em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Sem AOE própria; alvos host/vanilla; 20 ticks são apresentação. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | Recrutamento separado; nenhum custo de mana/XP de perk/Mastery. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (base/perfil) → Iron's (cast) → vanilla (dano); fallback plains/human0. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e assets SHA-exatos; runtime QA pendente. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §5–6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
