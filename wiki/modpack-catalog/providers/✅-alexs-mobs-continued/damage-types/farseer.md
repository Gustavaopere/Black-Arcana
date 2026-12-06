# Farseer

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** Tipo de dano independente, não novo cast nem certificação do ataque produtor.

## Identidade e parâmetros declarativos

`alexsmobs:farseer`; AMDamageTypes.<clinit> @0–11, classfile SHA-256 `a2cab97ac1b967031aaad8472dac95af7504a026bc5b91e110504173826c5bd7`. JSON data/alexsmobs/damage_type/farseer.json SHA-256 `f602630f0a9da8121c275ca9fc64042c743d9311b18783f71885d88e946a6288`; message_id=farseer, exhaustion=0.1, scaling=when_caused_by_living_non_player.

## Fábrica, autoria e produtor

causeFarseerDamage(LivingEntity)DamageSource resolve registry/holder no level, cria DamageSourceRandomMessages(Holder,Entity) e delega construtor. Entidade argumento é fonte. Mensagem de morte usa nextInt(3) no RNG vítima e killCredit. EntityFarseer$AttackGoal.tick @69–252: target, willLaserHit, laserCooldown=0, attackDecision=true, distância>2, laserUseTime incrementado>10 reseta; solicita nextInt(2)+max(6,0.1×target.maxHealth). Após hurt aceito e alvo morto flag87; lasersShot postincrement anterior>5, cooldown80+nextInt(40).

## Lacuna material

Tipo não tem custo autônomo ou targeting próprio. Fechar tags materiais (inclusive indiretas), regras de mitigação/host e condições relevantes do produtor antes de certificar; relatório não prova ausência de tags ou overrides. Não afirmar bypass nem dano final.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
