# Sunbird Blessing

**⚠️ Contrato técnico estático parcial — publisher 2.3.0 — 05/12/2026.** Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:sunbird_blessing`; AMEffectRegistry.<clinit> @61–72; factory lambda$static$2()MobEffect, boolean false. Implementação `com.github.alexthe666.alexsmobs.effect.EffectSunbird`, classfile SHA-256 `adba89780bc224731e94844a8a48508438a5e05deed7d9f26250d21f265e78e2`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

BENEFICIAL. Classe compartilhada com Curse, mas ID e boolean curse são distintos. Callback duration > 0. Ramo curse=false @101–201 zera fallDistance sempre; quando isFallFlying e XRot < −10°, soma ao vY 0.02 + 0.02×(abs(XRot)/90.0f). Em voo sem essa inclinação não soma. Sem fallFlying, se !onGround, !isCrouching e vY<0, multiplica Y por 0.6 (X/Z intactos). Não altera o ramo curse=true.

## Parâmetros, targeting e custos

Coeficientes fixos por callback, amplifier não lido; sem dano ou custo próprio. Alvo é portador. A redução de queda não é declaração de cancelamento absoluto de dano do host.

## Produtores e aquisição

EntitySunbird.tick @263–385 consulta Player em getScorchArea com alwaysTrue; aplica Blessing 600 ticks, amp 0, somente se não possui Blessing nem Curse. EntitySunbird.hurt @37–78 remove Blessing do atacante LivingEntity quando hurt de super foi aceito; aplica Curse em seguida. Sem poção própria entre 15 factories registradas.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

EntitySunbird.tick Code SHA-256 4bfd7bd060d55cc80211c3eae4512d29e6647f327011f829828983de8a3311c9; hurt 8170fa556247e6a86eb7c48a52fd70875ff45049d72f57ca546b2d21df6fe24e. EffectSunbird.applyEffectTick @101–201.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Falta obter getScorchArea e gates externos da seção do tick que determina aquisição (alcance/periodicidade). Não presumir raio de aura.

static_technical_contract=PARTIAL; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
