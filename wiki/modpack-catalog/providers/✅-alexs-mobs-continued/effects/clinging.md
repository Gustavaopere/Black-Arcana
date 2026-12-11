# Clinging

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; prova 2.3.0 preservada.** Objeto independente MobEffect, não novo cast.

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

Lacunas materiais complementadas no fechamento N2 abaixo; não inferir caminhar no teto como garantia física.

static_technical_contract=COMPLETE; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Minecraft 1.21.1 / NeoForge / Java 21; prova 2.3.0 separada; instalação atual não inferida.

### Identidade

AMEffectRegistry.<clinit> @178–188, factory $9; EffectClinging class SHA-256 da69b681c9a76ac137ec2524b9fd53765fb276b0993548c104df6424745587a3 igual nos dois publishers; BENEFICIAL, cor 12405579. Registro 2.1.13 class SHA-256 caa7c7ec0234e7f7321fdaf5bdfc557498a434662d5fccf2ed5dfe15b5bac6f1.

### Comportamento e cadeia causal

shouldApplyEffectTickThisTick(II)Z testa duration>0, ignora amplifier. applyEffectTick @0–70: refreshDimensions(), setNoGravity(false) incondicionais. isUpsideDown(LivingEntity) testa (verticalCollision || face DOWN sturdy do blockstate acima) && !onGround. Se verdadeiro, fallDistance=0. Se não shift, soma +0.30000001192092896 ao Y quando !horizontalCollision e multiplica X/Z por 0.9980000257492065, Y por 1. Não fixa velocidade nem inverte gravidade; não promete locomoção física no teto.

### Parâmetros

getPositionUnderneath(Entity) usa X, bbox.maxY+1.5099999904632568, Z → AMBlockPos.fromCoords(DDD)BlockPos. Helper usa d2i (truncamento Java rumo a zero), NÃO floor. Class SHA-256 6bbaaf56af2c7cdd0e6f2ea789dc56b1420cf14f39a9130bc8579a84e86feba1; Code SHA-256 0fa9ddb407df2d17e603092aee0e3b8d513b94dbed7b97be3a750710c605e54e. isFlippedUpsideDown exige status e predicado geométrico. Nenhum dano, raio ou escala por amplifier.

### Targeting

LivingEntity portadora. ClientEvents preRender antigo @372–463 testa isFlippedUpsideDown OU ramo separado de Debilitating Sting (artrópode e largura>altura); pushPose, translate Y=getBbHeight()+0.1f, rotação ZP 180°, flipUpsideDown nega yBodyRotO/yBodyRot/yHeadRotO/yHeadRot. postRender @50–106 aplica popPose e nega novamente sob o predicado. tickClinging cliente é no-op. Isso é transformação visual, não mudança comprovada de hitbox, física ou alcance. Scan tipado retém efeito, registry e ClientEvents; nenhuma garantia de dispatch físico.

### Custos e estado

Poções clinging 3600 ticks amp0 e long_clinging 9600 amp0, factories $32/$33, registry @563–589. registerBrewingRecipes0 antigo @660–701 AWKWARD + AMItemRegistry.DROPBEAR_CLAW; @704–737 base + REDSTONE. ProperBrewingRecipe.isInput antigo exige não nulo, isSameItem e isSameItemSameComponents. Class antiga ef891795731e8295920d28916e6c8549e5031f20c9432211f6220388a5429426; classe nova diferente, predicado equivalente observado. Campo DROPBEAR_CLAW prova ingrediente referenciado, não binding independente de item. Custo/consumo do host; nenhum custo próprio do status.

### Integração e limites

Code SHA-256 applyEffectTick 10b42a0a935a79e79ee0629789ba47f73cd4cf7e234a45e7cff105d8fcebf9ae, isUpsideDown 9cc74886c31cb4000247859664f667bd8da8028c17da6f26ef1a2f8d5e237e6e, getPositionUnderneath 710f93275f5b031930f438a6d9c80ca517601609f5081364521600bbdaa9e5ea. Lifecycle do host, sem propriedade de dano/caster; não duplicar movimento ou renderer. N2 limitado ao efeito e consumidores nativos, não física/QA. NO_MUTATION.

### Evidência reproduzível

CI 47598868027 / job 145922217631 SUCCESS / artifact 15967068079; ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; confronto independent.json 2.3.0 artifact 15962321343. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output e --old-independent-output.
