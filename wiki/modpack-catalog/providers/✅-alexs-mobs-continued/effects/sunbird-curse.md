# Sunbird Curse

**⚠️ Contrato técnico estático parcial — publisher 2.3.0 — 05/12/2026.** Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:sunbird_curse`; AMEffectRegistry.<clinit> @78–89; factory lambda$static$3()MobEffect, boolean true. Implementação `com.github.alexthe666.alexsmobs.effect.EffectSunbird`, classfile SHA-256 `adba89780bc224731e94844a8a48508438a5e05deed7d9f26250d21f265e78e2`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

HARMFUL, ID separado de Blessing. Callback duration > 0. Em curse=true, @7–25 solicita stopFallFlying apenas para Player em fallFlying. @28–95 soma vY −0.20000000298023224 se fora do chão e (não Player OU Player que não está simultaneamente creative e abilities.flying). Não aplica o ramo positivo; amplifier não é lido.

## Parâmetros, targeting e custos

Aceleração por callback e gate de queda são observáveis; não são velocidade final ou dano garantido. Sem dano direto, mana, cooldown próprio ou AOE interna. Vítima é portador; não há owner armazenado.

## Produtores e aquisição

EntitySunbird.hurt @0–109 após super.hurt true, se source.getEntity é LivingEntity, remove Blessing se presente, aplica Curse 600 ticks amp 0. EntitySunbird.tick @704–783 percorre getScorchingMobs, solicita igniteForSeconds(4); em Phantom aplica Curse 200 ticks amp 0. O fogo é ação do produtor, não dano interno do status.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

EntitySunbird.hurt Code SHA-256 8170fa556247e6a86eb7c48a52fd70875ff45049d72f57ca546b2d21df6fe24e; tick 4bfd7bd060d55cc80211c3eae4512d29e6647f327011f829828983de8a3311c9. EffectSunbird.applyEffectTick @0–98.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Faltam seleção/alcance de getScorchingMobs e gate de cadência de scorch. Não inferir que toda entidade próxima recebe Curse.

static_technical_contract=PARTIAL; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
