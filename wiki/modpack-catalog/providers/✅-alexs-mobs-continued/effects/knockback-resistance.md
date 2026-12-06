# Knockback Resistance

**⚠️ Contrato técnico estático parcial — publisher 2.3.0 — 05/12/2026.** Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:knockback_resistance`; AMEffectRegistry.<clinit> @27–38; factory lambda$static$0()MobEffect. Implementação `com.github.alexthe666.alexsmobs.effect.EffectKnockbackResistance`, classfile SHA-256 `e8d4a8c714d88bef606ab44bf3a9a5ab19797bb22a0dd66bf1557c8c07c9bf1e`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

BENEFICIAL, cor 8803127. Construtor @10–26 registra modificador de Attributes.KNOCKBACK_RESISTANCE com magnitude base +0.5, operação ADD_VALUE. Identificador passa por AMCompat.attrModId(UUID histórico 03C3C89D-7037-4B42-869F-B146BCB64D2F, knockback_resistance). Tick próprio retorna true sem alteração; duração positiva autoriza callback. Aplicação/remoção são do MobEffect host.

## Parâmetros, targeting e custos

Magnitude declarada 0.5; não é porcentagem final de resistência nem prova do clamp. O amplifier, a transformação do valor por nível e a composição com atributos existentes pertencem à implementação host de MobEffect. Sem dano, raio, mana ou cooldown próprio.

## Produtores e aquisição

Registry potion @347–392; factories $19/$20/$21: alexsmobs:knockback_resistance 3600 ticks amp 0, long_knockback_resistance 9600 amp 0, strong_knockback_resistance 1800 amp 1. Receitas registerBrewingRecipes0 @0–41 STRENGTH + BEAR_FUR; @44–77 base + REDSTONE; @80–113 base + GLOWSTONE_DUST.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

Construtor Code SHA-256 2247e62be3da85bf13e6f9db8652bb9a3de9c7e3d07915febc73cea54582324e; tick 95ef737cd8a13db65e3eb3c18e8816a5179dcbdf341309522ab00e95d5aae6d2.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Falta comprovação da escala por amplifier e clamp do host exato 1.21.1, além da resolução do ID attrModId. Não declarar 50%/100% de resistência final.

static_technical_contract=PARTIAL; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
