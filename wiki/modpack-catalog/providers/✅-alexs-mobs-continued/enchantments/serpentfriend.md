# Serpentfriend

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** Encantamento independente, não novo cast.

## Identidade e parâmetros declarativos

`alexsmobs:serpentfriend`; AMEnchantmentRegistry.<clinit> @16–21; key(String) no registry ENCHANTMENT; classfile SHA-256 `668a1ca58fafdfeb015d49ee21433d4c981efe22db5bfbc658fbe2bdced09bd4`. JSON data/alexsmobs/enchantment/serpentfriend.json SHA-256 `f2c4e41e14cc235549f36c6349d4aa62fb9753009b936b1c6d6e09d2d0b07454`; max_level1, weight2, anvil_cost4, min_cost18+6/level, max_cost21+10/level; supported_items #alexsmobs:straddleboard_enchantable; slot mainhand; sem campo effects. Custos são declarativos do host (incremento por nível acima de 1), não XP de cast.

## Consumidor nativo

EntityStraddleboard.shouldSerpentFriend()Z retorna getEnchant>0. Chamadores materiais não retidos; não presumir pacificação, alcance ou alvo.

## Lacuna material

Fechar getEnchant, conteúdo da tag suportada e gates/consumidores específicos do veículo; não inferir parâmetros do host.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Complemento causal primário 2.1.13 — 06/12/2026 (ainda parcial)

Publisher primário documentado pela modlist: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Prova histórica 2.3.0 preservada separadamente; não representa nova verificação física.

AMEnchantmentRegistry class SHA-256 668a1ca58fafdfeb015d49ee21433d4c981efe22db5bfbc658fbe2bdced09bd4; <clinit> @16–21 associa serpentfriend a STRADDLE_SERPENTFRIEND. JSON SHA-256 f2c4e41e14cc235549f36c6349d4aa62fb9753009b936b1c6d6e09d2d0b07454. Tag publisher #alexsmobs:straddleboard_enchantable replace=false, values=[alexsmobs:straddleboard], SHA-256 cf346bf03e78a6a39cebb774a766a6e284123888ff21360ddcb303868b0d4876.

EntityStraddleboard SHA-256 fef46eed6191b19786f2a89837a81a65b5b6e9bee23b804a0feee612c1eebf13; shouldSerpentFriend()Z Code 9658eb6da814e5ffedf2648db51dfda79f530f55f8f970d23e15e791c2cfbc38 retorna getEnchant(key)>0. getEnchant(ResourceKey)I Code 171c7c391079672bb835e62a8effe24d8b3a1647bcf37f9f82ee05724e16e498 usa getItemBoard()->getItemStack e LevelReader; AMCompat.enchantLevel(ResourceKey,ItemStack,LevelReader)I Code 07a520f3caf2ed7f54b37222999e95bdb5f2e9632deebecb282d9337fe630df8 resolve holder e delega EnchantmentHelper.getItemEnchantmentLevel. Sem custo por consulta.

EntityBoneSerpent SHA-256 0c5263570aea07805e6fde29627a3b4d1ffb17892b7cc307c902d8cc0a39e9e8. <clinit> Code f5c8ebd4061a19e417deb7cdfea29b9c16f02e1221a00692a4e16402ed5b2e99: bootstrap #2 -> lambda$static$0(LivingEntity)Z, NOT_RIDING_STRADDLEBOARD_FRIENDLY, retorna alive && (vehicle ausente OU não Straddleboard OU !shouldSerpentFriend). Bootstrap #3 -> lambda$static$1(EntityStraddleboard)Z, STRADDLEBOARD_FRIENDLY, retorna isVehicle && shouldSerpentFriend. registerGoals()V Code a35699e2fc268289d011bbc75e5ff56a74568c5c5649bda89e57a6835cf85c26 @148–205: se !AMConfig.neutralBoneSerpents, registra Player prioridade2 e AbstractVillager prioridade3, ambos EntityAINearestTarget3D com argumentos (10,true,false,predicado NOT_RIDING...). @205–254 registra WitherSkeleton prioridade4 e EntitySoulVulture prioridade5 com os mesmos argumentos e predicado NOT_RIDING_STRADDLEBOARD_FRIENDLY (@222/@248); estes dois não dependem do flag neutralBoneSerpents, que só limita os goals Player/Villager. @121–145 HurtByTargetGoal permanece separado e não recebe esse predicado; não prometer pacificação de toda a espécie ou remoção automática de alvo preexistente. O inteiro 10 é parâmetro do construtor do goal, não raio físico comprovado.

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.

Lacuna residual: consumidor do segundo predicado STRADDLEBOARD_FRIENDLY além do bootstrap e outros efeitos sobre alvo já adquirido; manter PARTIAL, NO_MUTATION. Não confundir proteção de seleção de alvo com invulnerabilidade.
