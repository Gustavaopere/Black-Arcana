# Farseer

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; prova 2.3.0 preservada.** Tipo de dano independente, não novo cast nem certificação do ataque produtor.

## Identidade e parâmetros declarativos

`alexsmobs:farseer`; AMDamageTypes.<clinit> @0–11, classfile SHA-256 `a2cab97ac1b967031aaad8472dac95af7504a026bc5b91e110504173826c5bd7`. JSON data/alexsmobs/damage_type/farseer.json SHA-256 `f602630f0a9da8121c275ca9fc64042c743d9311b18783f71885d88e946a6288`; message_id=farseer, exhaustion=0.1, scaling=when_caused_by_living_non_player.

## Fábrica, autoria e produtor

causeFarseerDamage(LivingEntity)DamageSource resolve registry/holder no level, cria DamageSourceRandomMessages(Holder,Entity) e delega construtor. Entidade argumento é fonte. Mensagem de morte usa nextInt(3) no RNG vítima e killCredit. EntityFarseer$AttackGoal.tick @69–252: target, willLaserHit, laserCooldown=0, attackDecision=true, distância>2, laserUseTime incrementado>10 reseta; solicita nextInt(2)+max(6,0.1×target.maxHealth). Após hurt aceito e alvo morto flag87; lasersShot postincrement anterior>5, cooldown80+nextInt(40).

## Lacuna material histórica

Complementada na seção de fechamento N2 abaixo. Limites de host e QA continuam explícitos.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Minecraft 1.21.1 / NeoForge / Java 21; prova 2.3.0 separada; instalação atual não inferida.

### Identidade

AMDamageTypes.<clinit> @0–11; class SHA-256 a2cab97ac1b967031aaad8472dac95af7504a026bc5b91e110504173826c5bd7; JSON f602630f0a9da8121c275ca9fc64042c743d9311b18783f71885d88e946a6288. Iguais nos dois publishers. message_id=farseer, exhaustion=0.1, scaling=when_caused_by_living_non_player.

### Comportamento e cadeia causal

causeFarseerDamage(LivingEntity)DamageSource @0–37 obtém level do argumento, registry(DAMAGE_TYPE).Optional.get().getHolderOrThrow(FARSEER), cria DamageSourceRandomMessages(holder,entity) que delega construtor. Fonte é argumento LivingEntity. Subclasse SHA-256 2539d8ce81ad5f24459587c0d4b79f99a523f56f256efdfe1b600b4fd03813be; getLocalizedDeathMessage usa nextInt(3) do RNG da vítima e getKillCredit para nome extra se não nulo; não reatribui autoria da fonte.

### Parâmetros

Tipo não fornece valor absoluto de dano. Consumidor EntityFarseer$AttackGoal.tick()V @69–252: alvo != null, willLaserHit verdadeiro, laserCooldown=0, attackDecision=true, distância>2; incrementa laserUseTime e se >10 reseta e solicita AMCompat.hurt(target,source,nextInt(2)+max(6.0f,0.1f*target.maxHealth)). Flag87 apenas se hurt aceito e alvo não vivo; timeSinceLastSuccessfulAttack=0 no ramo da tentativa. lasersShot postincrement; valor anterior>5 reseta contador, cooldown=80+nextInt(40). Não são propriedades intrínsecas do DamageType.

### Targeting

Goal canUse exige alvo não nulo e vivo; willLaserHit usa calculateLaserHit(target.eyePosition), distância do resultado ao olho <1 e canUseLaser. Farseer é fonte, alvo do produtor é receptor. Tipo não seleciona alvo nem implementa raycast; raytrace e ciclo integral do ataque pertencem a futura unidade de ação, não este certificado.

### Custos e estado

Sem custo, mana, charge ou cooldown próprios do tipo de dano; exhaustion=0.1 é dado declarativo do DamageType, não custo de conjuração. Cadência do goal é do produtor. Não duplicar hurt.

### Integração e limites

O seletor gap_snapshot examina todos os recursos data/*/tags/damage_type/**/*.json e data/*/damage_type/*.json dos dois JARs pinados, inclusive namespaces diferentes. Nos dois relatórios remaining.json, o conjunto retido contém os dois JSONs de DamageType e quatro tags de entidade/item não relacionadas; nenhuma tag de damage_type fornecida pelo provider. Não se infere ausência de tags vanilla, datapack, overrides ou alterações no runtime implantado. Scaling/exhaustion são dados nativos; não se promete dano final, bypass, mitigação ou imunidade. A unidade certificada é o tipo de dano/fábrica nativos, não o ciclo completo da ação do mob. Code SHA-256 factory 4c1ccb88e12c253369dcadbd8b6ddb59b959410ff913a46e8a457f1d95a7211d, death message 4110cf881f3586666f2cd22b10761b5beebb4c0a12439acf5e81bc0afa9a5575; AttackGoal class 7aabdf24249f08ff8bc7b3c5ac6af6205f1072cd772957b1efdec257c304daee e tick e1b6c9e5f7b4444634ecaf76be0fc54e729dd2b8f6496dcca4ffdded7a96206b iguais nos publishers. NO_MUTATION.

### Evidência reproduzível

CI 47598868027 / job 145922217631 SUCCESS / artifact 15967068079; ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; confronto independent.json 2.3.0 artifact 15962321343. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output e --old-independent-output.
