# Freddy

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** Tipo de dano independente, não novo cast nem certificação do ataque produtor.

## Identidade e parâmetros declarativos

`alexsmobs:freddy`; AMDamageTypes.<clinit> @14–25, classfile SHA-256 `a2cab97ac1b967031aaad8472dac95af7504a026bc5b91e110504173826c5bd7`. JSON data/alexsmobs/damage_type/freddy.json SHA-256 `6e5afd2e53f12d5450749e388fa8353cb0ecb0ccbaaf14b894863a4c03de9e46`; message_id=freddy, exhaustion=0.1, scaling=never.

## Fábrica, autoria e produtor

causeFreddyBearDamage resolve holder no level e cria DamageSource(holder,Entity) com entidade argumento como fonte. GrizzlyBearAIAprilFools.tick: dist<=6, LOS, flag5, leapTimer>=10. Hardcore solicita hurt(maxHealth−1) e setHealth(1) independentemente de resultado; outro modo solicita hurt(maxHealth+1000); stop. Não é garantia de dano aceito ou morte.

## Lacuna material

Tipo não tem custo autônomo ou targeting próprio. Fechar tags materiais (inclusive indiretas), regras de mitigação/host e condições relevantes do produtor antes de certificar; relatório não prova ausência de tags ou overrides. Não afirmar bypass nem dano final.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
