# Debilitating Sting

**✅ Contrato técnico estático N2 certificado — publisher primário 2.1.13.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:debilitating_sting`; AMEffectRegistry.<clinit> @245–256; factory $13; `com.github.alexthe666.alexsmobs.effect.EffectDebilitatingSting`, classfile SHA-256 `3bfe76655900657a5977a7bd65b27baeb23ae7a49a5d0d64a466e4a9fa284bbf`.

## Comportamento, parâmetros, targeting e produtores

NEUTRAL; modifier MOVEMENT_SPEED −1 ADD_MULTIPLIED_BASE. shouldApplyEffectTickThisTick grava lastDuration e retorna duration>0. applyEffectTick: não artrópode perde paralisia presente; se health>0.5×maxHealth solicita 1 magic por callback. Artrópode: dentro de bloco opaco zera movimento e ativa noPhysics; ajusta noGravity e jumping; certos Mob não passageiros com subclasse MoveControl recebem (0,−1,0). No tick terminal lastDuration==1 solicita 30×(amplifier+1) magic; se amplifier>0 cria uma Tarantula Hawk bebê, busca posição até limite literal Y=256, x/z da vítima e y+0.1f, finalizeSpawn BREEDING e addFreshEntity no servidor; restaura gravidade/noPhysics.

## Lacuna material

Tarantula Hawk AIMelee e handler de mensagem são candidatos materiais. Fechar isArthropod, isEntityInsideOpaqueBlock, produtor completo, despawn e condições de execução. lastDuration é campo da instância do efeito; não presumir isolamento por entidade. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE_PERK_READY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Complemento primário 2.1.13 — targeting e opacidade

Publisher primário 2.1.13: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Minecraft 1.21.1, NeoForge. Modlist documentada; não afirmar fingerprint físico atual. Preservar prova 2.3.0 como histórica.

AMCompat.isArthropod(LivingEntity)Z Code 19209a2af70c8eacadbeb56c348b26751aab360251c3f1ce9cb860e2e0ca7883 consulta EntityType.builtInRegistryHolder().is(EntityTypeTags.ARTHROPOD); não é comparação por classe. EffectDebilitatingSting.isEntityInsideOpaqueBlock(Entity)Z Code d26e442b5e580ee168b25498dc02811f12c02c7c02f050f10e8309456a9f4831 cria AABB.ofSize no eyePosition com X/Z=0.8f*width(pose), Y=1e-6; Level.getBlockStates, filtro e anyMatch. Lambda Code d4f71e9ba9a047a3bde80dd0c3a0c6fca109ff161942c235031ad5ac2eeced96 verifica isSuffocating(level, AMBlockPos.fromVec3(eyePosition)), collisionShape deslocada pelas coordenadas do eyePosition (não pela origem do bloco) e Shapes.joinIsNotEmpty com BooleanOp.AND. Não substituir por teste genérico de colisão do corpo. Mantém lacunas do produtor e handler; PARTIAL.

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.

## Fechamento N2 por evidência residual — 06/12/2026

Publisher primário 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; sem nova confirmação física.

**identity:** alexsmobs:debilitating_sting; AMEffectRegistry.<clinit> @245–256 factory $13; EffectDebilitatingSting class 3bfe76655900657a5977a7bd65b27baeb23ae7a49a5d0d64a466e4a9fa284bbf, NEUTRAL cor 16774021, lastDuration=-1. PARALYSIS_MODIFIER inicializado por AMCompat.rl(alexsmobs,paralysis), <clinit> Code fb68993fdc42fbbcb5bdf755a7a5c420040cb43cede55f10cfb3d75f43aa2862.

**behavior:** applyEffectTick(LivingEntity,I)Z Code cd1b50a94a7cf0905c5969a1543c6255d1e607909848e960ea00016f53a66bec. Não artrópode @0–65: remove modifier PARALYSIS_MODIFIER se atributo e modifier presentes; health>0.5*maxHealth pede 1 magic, sem dano terminal desse ramo. Artrópode @68–145: se teste de opacidade verdadeiro zera delta e seta noPhysics; setNoGravity(opaco), setJumping(false); Mob não passageiro com getMoveControl().getClass()!=MoveControl recebe delta=(0,-1,0), inclusive se opaco. @145–325 lastDuration==1 pede 30*(amp+1) magic, se amp>0 busca acima até bloco vazio ou Y>=256, cria UMA Tarantula Hawk, setBaby(true), posição (x vítima, float(Y)+0.1f, z vítima), server finalizeSpawn(BREEDING) e addFreshEntity; não condiciona criação a hurt aceito. Restaura noGravity/noPhysics a false nesse ramo terminal, não restauração do estado original.

**parameters:** Construtor Code 4c376da165d97f23a4afe149bdb08760d91f0c8bd60920d9be70f8da619c223f, MOVEMENT_SPEED -1 ADD_MULTIPLIED_BASE, attrModId gera alexsmobs:paralysis, escala host sem curva -1*(amp+1). shouldApplyEffectTickThisTick Code 76bf1e1ff37cf30fbc70f5ca57a8f69224558f0312aad34afc7eb99290519490 grava duration e retorna duration>0. 2400 ticks artrópode, 600 não artrópode; amp1 quando bredBuryFlag, senão 0. Terminal 30/60 nominal para amps0/1, não garante morte ou dano final. Sem mana/cooldown próprio.

**targeting:** AMCompat.isArthropod consulta EntityTypeTags.ARTHROPOD; teste de opacidade no olho detalhado acima. AIMelee.tick Code 43a19441fba8e635e3ff1669fff0ccc1cae04dcd16f3bc786e8b932e368457ca @8–86 distingue artrópode com status, !noPhysics e amp>0; @132–284 orbitCooldown>0 impede rota de ataque, @465–831 alvo não nulo e não enterramento elegível, distância < width+2.5; ATTACK_TICK=7 quando anterior 0 e attackProgress=0; quando attackProgress==5 pede doHurtTarget, ignora retorno, se bredBuryFlag e health<=1 pede heal5, então addEffect acima. @740–778 servidor + artrópode envia MessageTarantulaHawkSting com IDs de entidade. Handler.lambda$handle$0 Code ac19c9b176b1e9e65a315628b86a70385271d85d210f9ca11d76f3a6f43b7a37 resolve sender ou client player, level, hawk tipo TarantulaHawk e vítima LivingEntity artrópode, solicita 2400 amp0. Não supor autorização de direção/rede ou repetir aplicação.

**costs:** Sem débito de item, mana ou custo autônomo do MobEffect; dano/heal pedido pelo ataque nativo separado. A condição bredBuryFlag determina amplificação, não pagamento por cast. Sem duplicar ataque, aplicação ou spawn.

**integration:** ServerEvents.onEntityDespawnAttempt Code 3533d45aefb46d5791208fa419489cee46cfe879290ffd5e3b5d993d25648e2c @0–82 seta DENY se Mob com efeito não nulo e amp>0. Não significa imunidade a remoção geral. lastDuration campo da instância do efeito; sem isolamento por portador comprovado, cleanup terminal explícito somente; não presumir restauração em remoção antecipada. Atribuição do dano magic sem caster explícito no efeito. Parâmetros observáveis: duração, amp, dano solicitado, filtro, spawn e flags de física; não modificar nem replicar. NO_MUTATION; sem homologação de AI integral, rede ou runtime.

CI 47713944491 no HEAD c479365f481684eea3c1b025b5ea512a9613e926: jobs 146285763329 e 146285763590 SUCCESS; artifact 16015359633 ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61, residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; artifact 16016359009 ZIP SHA-256 19df3e951319902eb9b37b3952c069d6f0aa358aa57e5135aa55c6f549465f82, host-residual.json SHA-256 b1018baea1c466ad700fa2ef55177c405458ff6007af5ad2b38c37406ef6b7a6. ZIP e JSON recalculados. Reproduzir docs/qa/alexsmobs_230_differential.py --residual-output ou --host-residual-output com os pins registrados no workflow existente. Evidência anterior primária old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee.

As lacunas históricas de versão e consumidores acima são superadas neste escopo estático. Não homologar hooks/QA ou universo integral.
