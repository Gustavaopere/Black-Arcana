# Fleet Footed

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; prova 2.3.0 preservada.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:fleet_footed`; AMEffectRegistry.<clinit> @296–307; factory $16; `com.github.alexthe666.alexsmobs.effect.EffectFleetFooted`, classfile SHA-256 `f2593c54ade88d4a8b1a5dc4dcd009747388bb29c393dc0e32f72c62399ebabe`.

## Comportamento, parâmetros, targeting e produtores

BENEFICIAL. SPRINT_JUMP_SPEED_MODIFIER em alexsmobs:fleet_footed_speed, +0.20000000298023224 ADD_VALUE MOVEMENT_SPEED. sprint&&!onGround&&lastDuration>2 adiciona modifier permanente se ausente; removeEffectAfter=5, decrementa por callback; remove quando <=0 ou lastDuration<2. removeAttributeModifiers chama amRemoveBonus com guards null/presença. Jerboa.mobInteract, ramo após super não SUCCESS, !isFood e tag JERBOA_BEGS_FOR, nextFloat<=0.3 solicita 12000 ticks amp0; ramo anterior de cura/befriended é distinto. hurt aceito remove efeito de atacante LivingEntity.

## Lacuna material histórica

Complementada na seção de fechamento N2 abaixo. Limites de host e QA continuam explícitos.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Minecraft 1.21.1 / NeoForge 21.1.250 (modlist) / Java 21. Publisher 2.3.0 anterior permanece evidência separada; não afirmar estado físico atual.

### Identidade

AMEffectRegistry.<clinit> @296–307, factory $16; EffectFleetFooted SHA-256 f2593c54ade88d4a8b1a5dc4dcd009747388bb29c393dc0e32f72c62399ebabe em ambos publishers. Beneficial; registry primário 2.1.13 class SHA-256 caa7c7ec0234e7f7321fdaf5bdfc557498a434662d5fccf2ed5dfe15b5bac6f1.

### Comportamento e cadeia causal

EffectFleetFooted.shouldApplyEffectTickThisTick(II)Z grava duration em lastDuration, retorna duration>0. applyEffectTick @0–35 lê atributo MOVEMENT_SPEED e condição sprint && !onGround && lastDuration>2. @37–53 decrementa removeEffectAfter se positivo ANTES de testar a condição. @54–78 se elegível e modifier ausente chama addPermanentModifier; em todo tick elegível escreve contador=5. @81–103 remove modifier quando contador<=0 OU lastDuration<2. Retorna true. AMCompat.hasModifier(AttributeInstance,ResourceLocation)Z retorna atributo!=null && hasModifier(id). O tick, porém, não protege todas as dereferências do atributo nulo (add/remove), não inferir null-safety. removeAttributeModifiers(AttributeMap)V obtém atributo, chama amRemoveBonus que verifica atributo e modifier não nulos antes de removeModifier, depois super.

### Parâmetros

Modifier ID alexsmobs:fleet_footed_speed; AMCompat.rl(String,String)ResourceLocation delega fromNamespaceAndPath. SPRINT_JUMP_SPEED_BONUS magnitude 0.20000000298023224d, ADD_VALUE sobre MOVEMENT_SPEED; não é +20% relativo. <clinit> @0–24 fornece o ID, magnitude e operação ao helper attributeModifier(ResourceLocation,String,D,Operation). Code hash desse helper nos dois publishers a3d455e546de31b0020aaa3653678ffd5ef1f988c0767eb2a269e115dca9ca86 no report.json 15666579488; no consumers.json 2.3.0 corpo resolve construtor AttributeModifier(ResourceLocation,D,Operation), descarta nome. Para 2.1.13 o Code hash e a assinatura são comprovados; não alegar resolução integral do constant pool desse helper antigo. No efeito antigo os argumentos do callsite são explícitos. Sem escala pelo amplifier. Duração nominal do proc 12000 ticks amp0 (10 min a 20 TPS).

### Targeting

EntityJerboa.mobInteract(Player,InteractionHand)InteractionResult @0–70: stack em mão; (JERBOA_BEGS_FOR || isFood) && (health<maxHealth || !isBefriended) leva a shrink(1) salvo creative, befriended=true, heal(4), SUCCESS, sem Fleet Footed. @71–104 chama super, exige retorno != SUCCESS, !isFood(stack) e tag JERBOA_BEGS_FOR; @105–321 acorda, gameEvent/som/partículas; @322–370 nextFloat<=0.3f pede efeito ao Player, 12000 ticks com overload de duração (amp0), descarta resultado, retorna SUCCESS mesmo se chance falhar. EntityJerboa.isFood(ItemStack)Z testa tag JERBOA_BREEDABLES. JERBOA_BEGS_FOR recurso publicado replace=false, values=[#c:seeds], SHA-256 8c5b6a3dcf4b28ea0479034764b85222ae77e8eae07cfd4cad2696e9722d29f4; resolução das tags no pack não presumida. hurt(DamageSource,F)Z após super true acorda e remove o status de source.getEntity LivingEntity portadora @11–83.

### Custos e estado

Ramo nativo que pede Fleet Footed não executa shrink no corpo após super, ao contrário do ramo de cura/befriended; não inferir consumo zero universal porque Animal.mobInteract roda antes e pode executar lógica própria. Sem custo autônomo do status ou por modifier; não cobrar ou replicar consumo.

### Integração e limites

EntityJerboa class SHA-256 45b43d165aa1e20f1483b5711b49b61f244026e14501fc83619fe348f6ca03ef em ambos. Code SHA-256: mobInteract 985fe4e5e1c64ca9e51e79ae01917c066cd0abbd0c5e45bd7db7981555f2a9e0, hurt c938779e18b82d6705831903a7064d975ec89ddf1ecc821828fff4b634364120, applyEffectTick 56ea2f24626b2fca5f0846417e94e21687835db7f9587928074636c995d785ff, hasModifier 59f8edb2d5a369e7f0924291be902e74972b332df01f960a7547a3ae3ec8e286, isFood b6ee9d2989e4fafc497bdc9811a7121f8ae9094337e47d30883dbb9e8a0fc467. lastDuration e removeEffectAfter são campos da instância de MobEffect, não mapa por entidade nem NBT próprio; não inferir isolamento por jogador ou teardown aceito. Não confundir speed com altura de salto; não duplicar modifier ou ação de consumo. N2 do comportamento pedido; composição de atributos e ordem efetiva host são limites runtime. NO_MUTATION.

### Evidência reproduzível

CI 47598868027 / job 145922217631 SUCCESS / artifact 15967068079; ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. ZIP e membros recalculados nesta sessão; confronto com independent.json 2.3.0 (15962321343) e report.json/consumers.json (15666579488) para helpers. Reprodução no auditor existente docs/qa/alexsmobs_230_differential.py --remaining-output e --old-independent-output.
