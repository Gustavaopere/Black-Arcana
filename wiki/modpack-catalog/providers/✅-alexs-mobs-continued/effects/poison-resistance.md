# Poison Resistance

**✅ Contrato técnico estático certificado — publisher 2.3.0 — 05/12/2026.** Objeto independente MobEffect, não novo cast.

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
