# Clinging

**⚠️ Contrato técnico estático parcial — publisher 2.3.0 — 05/12/2026.** Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:clinging`; AMEffectRegistry.<clinit> @178–188; factory lambda$static$9()MobEffect. Implementação `com.github.alexthe666.alexsmobs.effect.EffectClinging`, classfile SHA-256 `da69b681c9a76ac137ec2524b9fd53765fb276b0993548c104df6424745587a3`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

BENEFICIAL, cor 12405579. Cada callback com duration > 0 chama refreshDimensions e setNoGravity(false) @0–6. isUpsideDown verifica bloco na posição de x,z e maxY da caixa +1.5099999904632568; retorna (verticalCollision OU face DOWN sturdy) E !onGround. Se invertido, zera fallDistance; se !isShiftKeyDown, soma +0.30000001192092896 ao Y quando !horizontalCollision e multiplica X/Z por 0.9980000257492065, Y por 1. isFlippedUpsideDown exige status presente e o predicado geométrico.

## Parâmetros, targeting e custos

Aceleração vertical e amortecimento horizontal são por callback, não velocidade final; não existe alcance de conjuração nem dependência explícita do amplifier. O alvo é LivingEntity portadora; não há dano próprio.

## Produtores e aquisição

Poções alexsmobs:clinging (3600 ticks, amplifier 0) e alexsmobs:long_clinging (9600, amplifier 0), factories $32/$33, registry @563–589. Receita AWKWARD + DROPBEAR_CLAW @660–701; base + REDSTONE @704–737. O custo da poção pertence ao host de brewing/consumo.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

applyEffectTick Code SHA-256 10b42a0a935a79e79ee0629789ba47f73cd4cf7e234a45e7cff105d8fcebf9ae; isUpsideDown 9cc74886c31cb4000247859664f667bd8da8028c17da6f26ef1a2f8d5e237e6e; getPositionUnderneath 710f93275f5b031930f438a6d9c80ca517601609f5081364521600bbdaa9e5ea.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Fechar AMBlockPos.fromCoords, alterações de dimensões/orientação relacionadas ao predicado e eventuais consumidores fora do scan (incluindo mixins). Não inferir caminhar no teto como garantia física.

static_technical_contract=PARTIAL; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
