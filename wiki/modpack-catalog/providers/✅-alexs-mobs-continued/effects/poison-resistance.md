# Poison Resistance

**✅ Contrato técnico estático certificado — publishers 2.1.13 e 2.3.0 (provas separadas) — 05/12/2026.** Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:poison_resistance`; AMEffectRegistry.<clinit> @95–106; factory lambda$static$4()MobEffect. Implementação `com.github.alexthe666.alexsmobs.effect.EffectPoisonResistance`, classfile SHA-256 `84e1c728bccba5ddf9bcbd8180838e43b43eb8c4b806ee14a86790daec3962b2`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

BENEFICIAL, cor 5373871. shouldApplyEffectTickThisTick(II)Z permite callback com duration > 0. applyEffectTick(LivingEntity,I)Z @0–19 testa hasEffect(MobEffects.POISON); se verdadeiro pede removeEffect do mesmo holder, descarta booleano e retorna true. Não cancela diretamente aplicação futura nem dano de outros venenos; a proteção é remoção periódica, condicionada à ordem de ticks e aceitação host.

## Parâmetros, targeting e custos

Sem magnitude escalada, dano, AOE, mana ou cooldown próprio. Amplifier não é lido. Alvo é somente o portador; nenhum caster ou atacante identificado no método. Não confundir com imunidade absoluta ou resistência a todo dano tóxico.

## Produtores e aquisição

Registry de poções @449–477; factories $25/$26: alexsmobs:poison_resistance (3600 ticks amp 0), alexsmobs:long_poison_resistance (9600 amp 0). registerBrewingRecipes0 @269–320 usa POISON_BOTTLE + CENTIPEDE_LEG; @325–376 usa KOMODO_SPIT_BOTTLE + CENTIPEDE_LEG, ambos gerando base. @376–417 base + KOMODO_SPIT gera longa (não redstone). Rota anterior @208–264 POISON + RATTLESNAKE_RATTLE gera POISON_BOTTLE. Custos dos insumos e consumo pertencem à produção/host; sem custo do MobEffect.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

applyEffectTick Code SHA-256 339d47aabc10174f8b2fcd66c0c40b4afe91719f86a77611638073d92e86a4e7; shouldApplyEffectTickThisTick 48da22d507575dd3e0b196ed94fd77206c87e9fde11bede229c3370029b092ed.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Contrato da remoção do status vanilla fechado. Não extrapolar para outros efeitos, proteção entre callbacks, configuração de terceiros ou QA física.

static_technical_contract=COMPLETE; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Reancoragem N2 no publisher 2.1.13 — 05/12/2026

Publisher primário da modlist, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`.

Classfile do efeito idêntico. Projeções resolvidas e bootstraps de 44 métodos retidos de AMEffectRegistry iguais nos publishers; receitas, duração e amplifier diretamente confirmados no antigo. ProperBrewingRecipe.isInput do antigo Code 44b6776a250c5311b2f707419b344514cc9d1885ce6be7d4b8caef13d81ec99c: não nulo, isSameItem e isSameItemSameComponents.

CI 47596734222 job 145915367503 SUCCESS; artifact 15965670524 ZIP SHA-256 dc779351e07146a3322ef755ea1d792389939a97d9e1036d4c257e326f1aad58; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. Comparação direta com independent.json 2.3.0 (artifact 15962321343). O registro de 2.3.0 acima permanece histórico válido; a seleção do ledger agora é 2.1.13. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
