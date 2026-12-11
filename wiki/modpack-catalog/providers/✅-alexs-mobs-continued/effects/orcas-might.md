# Orcas Might

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; prova 2.3.0 preservada.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:orcas_might`; AMEffectRegistry.<clinit> @129–140; factory $6; `com.github.alexthe666.alexsmobs.effect.EffectOrcaMight`, classfile SHA-256 `87d09dfaa9bf58c5a8c4756100531f853ebb792e1b22d40a4ae50aaab633f7e8`.

## Comportamento, parâmetros, targeting e produtores

BENEFICIAL; ATTACK_SPEED +3 ADD_VALUE, attrModId. EntityOrca$SwimWithPlayerGoal.tick: isSwimming e nextInt(6)==0, solicita 1000 ticks amp0. EntityOrca.tick @651–701 remove status de target Player.

## Lacuna material histórica (tratada na revisão abaixo)

Fechar canUse/canContinue e gates completos da remoção e modifier host; não interpretar +3 como multiplicador ou velocidade final. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 primário 2.1.13 — 06/12/2026

Publisher primário documentado pela modlist: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Prova histórica 2.3.0 preservada separadamente; não representa nova verificação física.

### Identidade

alexsmobs:orcas_might, AMEffectRegistry 2.1.13 SHA-256 caa7c7ec0234e7f7321fdaf5bdfc557498a434662d5fccf2ed5dfe15b5bac6f1, <clinit> @129–140 factory $6. EffectOrcaMight SHA-256 87d09dfaa9bf58c5a8c4756100531f853ebb792e1b22d40a4ae50aaab633f7e8. BENEFICIAL, cor 4868690; nenhum applyEffectTick próprio.

### Comportamento e produtores

EntityOrca.registerGoals()V @32–48 insere SwimWithPlayerGoal na prioridade 2, speed=4.0. canUse()Z resolve Player mais próximo via PLAYER_PREDICATE e exige não nulo, isSwimming e diferente do target de combate. canContinueToUse()Z exige referência não nula, diferente do target, natação e distância²<256. start()V no-op; stop()V zera targetPlayer e para navegação. tick()V @33–82 para navegação a distância²<10, senão pede moveTo com speed; @83–145 exige isSwimming e nextInt(6)==0 para pedir MobEffectInstance(Holder,1000), amp0 pelo overload host, descarta retorno. EntityOrca.tick()V @400–404 guarda getTarget; @651–701 remove Orcas Might de target não nulo Player com status presente, independentemente de hurt aceito, distância ou animação do ramo de ataque anterior; não há guarda cliente adicional nesta janela.

### Parâmetros

EffectOrcaMight.<init>()V @10–26 ATTACK_SPEED +3.0d ADD_VALUE; attrModId ignora UUID e usa alexsmobs:orca_might_attack_speed. Modifier nominal sem curva = 3.0*(amplifier+1), portanto +3 no produtor nativo; composição e sanitização host impedem prometer velocidade final ou multiplicador. Duração 1000 ticks (50 s nominais), chance 1/6 por chamada elegível do goal, não por tick mundial presumido. Sem cooldown/mana ou dano próprio.

### Targeting

EntityOrca.<clinit>()V @27–39 TargetingConditions.forNonCombat().range(24.0).ignoreLineOfSight(); AMCompat.getNearestPlayer(Level,TargetingConditions,LivingEntity)Player delega Level.getNearestPlayer. A faixa nominal 24 não é garantia de seleção; continuation distance²<256 (<16 blocos euclidianos). Nenhum AOE do efeito, portador é o Player selecionado; alvo de combate tem rota de remoção separada.

### Custos

Sem item, mana, débito, custo de ataque ou cooldown próprio no produtor/efeito. Não duplicar custo de outros sistemas. addEffect e removeEffect são pedidos ao host, retornos ignorados no provider.

### Estado e interoperabilidade

EntityOrca SHA-256 87e5f69105d1fc6f3ca7f00645251b9b48e6a2da54b262388b1ce86fb31c033f; SwimWithPlayerGoal SHA-256 2c79466a620fe453963312d872aa6884fe6167f6ef6be58ad20b174f49b571ad. canUse Code c574617d2ee501237db1c66faf03f92c7d7b46c680cd06ae37e6d189484015a4, canContinueToUse 2c8f346f9ff10ac698ecef255d98351624a5835bd04739ac98ecb23177c03067, tick 1bc10e6e31b2507d2a106c5ca6f775e298455b363f0a8bb47cb793b1dae56dab, EntityOrca.tick f6d764c68e31418aa44321d5c906cc073ef38f26248ae1473554a2561bc994c8. targetPlayer é estado do goal, limpo em stop; sem estado próprio persistido pelo efeito. Observar gates, ID e magnitude do modifier sem duplicar efeito, navegação ou remoção; integração mutadora não homologada. NO_MUTATION.

### Evidência

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.

Fronteira host: NeoForge 21.1.250, relatório `vanilla-boundaries.json` SHA-256 0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b, [artifact 15394443146](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/artifacts/15394443146), ZIP SHA-256 4498f19dde98219597e2cdd8d2e46648024cd214d6f87e29a8d2e1f29cb1f015; `final-consumers.json` SHA-256 a03b06df24e8f4a8d196349b5e963eb809024a429da8de1b4d52bc725e5a47cd, [artifact 15535778983](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46738286785/artifacts/15535778983), ZIP SHA-256 699ca7eb792363f8b785abc99d7652d328302704bfed0f6ee80a96fb1945d12a. Reutilização somente dos classfiles host, não dos contratos do outro provider. MobEffect overlay SHA-256 d9378f0c0b3e34dc81dfc9bc82f8c97743e052bca900ec5c332d075a76e2ee8e: addAttributeModifier(Holder,ResourceLocation,D,Operation) Code 0df4e314dbe67a83e3d2fe2cacb82da31fcb3bcb032ef5e73ec6400d9d09be5c cria AttributeTemplate e o insere no mapa. AttributeTemplate.create(I) Code b43553f6582db0a33bcbe7642ae08de27adb4dfe35d1f04bfaf2f4be00916ada, ramo sem curva @47–63 multiplica amount por (amplifier+1); addAttributeModifiers(AttributeMap,int) Code 7948e0a71fa756076442917320b7df5714a9d8cea49a15602733d423ac448 substitui modifier pelo ID se atributo presente. AttributeInstance.calculateValue() Code 5501cb230450ff3e46b08c64dc26553474911cdbaf31188316a9ee80cb1f9e35 agrega aditivos, multiplicadores de base/total e delega sanitizeValue. Não equivale a valor final de atributo em uma entidade concreta.

Contrato estático do efeito nativo e produtor/remover, não de toda AI da Orca ou valor final de atributo do pack. NO_MUTATION / fail-closed.
