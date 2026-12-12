# Soulsteal

**✅ Contrato técnico estático certificado — publishers 2.1.13 e 2.3.0 (provas separadas) — 05/12/2026.** Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:soulsteal`; AMEffectRegistry.<clinit> @162–172; factory lambda$static$8()MobEffect. Implementação `com.github.alexthe666.alexsmobs.effect.EffectSoulsteal`, classfile SHA-256 `cdfda43dc99b806069f456563d17d62c14a388d60c768b7d80970deae32b4107`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

BENEFICIAL, cor 9698815. Tick próprio retorna true sem alteração, com predicado duration > 0. O efeito real está em ServerEvents.onLivingDamageEvent(LivingIncomingDamageEvent)V @80–229: resolve source.getEntity como LivingEntity; exige amount > 0, Soulsteal presente e getEffect não nulo; define n = amplifier + 1; exige health < maxHealth. ThreadLocalRandom.current().nextFloat() deve ser estritamente menor que 0.25f + 0.25f×n. Em caso positivo, solicita heal ao atacante.

## Parâmetros, targeting e custos

Cura pedida H = min((amount/2)×n, 2 + 2n), em pontos de vida. Amount é o valor atual do evento, não dano final aceito. Nível I (amp 0): chance nominal 50%, cura min(0.5×amount,4); nível II (amp 1): 75%, min(amount,6). Nível III (amp 2) limiar 1.0; não há clamp explícito do limiar, respeitar comparação float e range do RNG. Não há teste de hurt aceito no trecho; cura pode anteceder mitigação/cancelamento posterior. Sem raio ou custo próprio.

## Produtores e aquisição

Poções alexsmobs:soulsteal, long_soulsteal, strong_soulsteal; registry @515–557 e factories $29/$30/$31: 3600 amp 0; 9600 amp 0; 1800 amp 1. Receitas @544–585 AWKWARD + SOUL_HEART; @588–621 base + REDSTONE; @624–657 base + GLOWSTONE_DUST. Targeting do proc: entidade causadora da fonte, não necessariamente atacante direto; nenhuma cura do alvo vítima e nenhum dano adicional próprio.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

ServerEvents.onLivingDamageEvent Code SHA-256 bf6c9480377e4598381948b289a9c51137394f995af9bc34d2303926849c92c1; applyEffectTick 95ef737cd8a13db65e3eb3c18e8816a5179dcbdf341309522ab00e95d5aae6d2; shouldApplyEffectTickThisTick 48da22d507575dd3e0b196ed94fd77206c87e9fde11bede229c3370029b092ed.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Nível 2 do proc nativo fechado; cura efetiva, clamps do host, ordem entre mods, cancelamento e autoria de projéteis exigem QA, sem repetir proc em evento pós-dano.

static_technical_contract=COMPLETE; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Reancoragem N2 no publisher 2.1.13 — 05/12/2026

Publisher primário da modlist, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`.

Classfile do efeito idêntico. ServerEvents.onLivingDamageEvent Code bf6c9480377e4598381948b289a9c51137394f995af9bc34d2303926849c92c1 e projeções iguais. Registry, 44 métodos retidos e bootstraps iguais; recipes e três parâmetros diretamente confirmados no antigo. ProperBrewingRecipe.isInput antigo Code 44b6776a250c5311b2f707419b344514cc9d1885ce6be7d4b8caef13d81ec99c. Cura solicitada, não settlement garantido.

CI 47596734222 job 145915367503 SUCCESS; artifact 15965670524 ZIP SHA-256 dc779351e07146a3322ef755ea1d792389939a97d9e1036d4c257e326f1aad58; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. Comparação direta com independent.json 2.3.0 (artifact 15962321343). O registro de 2.3.0 acima permanece histórico válido; a seleção do ledger agora é 2.1.13. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
