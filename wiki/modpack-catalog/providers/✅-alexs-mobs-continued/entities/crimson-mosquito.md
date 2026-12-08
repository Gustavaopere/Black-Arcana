# Crimson Mosquito

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:crimson_mosquito`, AMEntityRegistry.<clinit> @202–213 #205, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityCrimsonMosquito SHA-256 d88f2fb4652969695bfd573e4e2e05e31daa60ca2d513af33860298fb1aceb9c. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`spit` acd8d696bdf7fdd28885086f0aeebf911cbb61e412901a3b408f9e08c0c7ef4d retorna se sick; cria EntityMosquitoSpit(level,this), direção relativa ao alvo Y em getY(1/3) menos projY + .2f*sqrt(dx²+dz² float), shoot1.5/inaccuracy10. Som/evento salvo silent; bloodLevel>0 decrementa1 antes de addFreshEntity cujo retorno é ignorado. Não exige bloodLevel positivo nesse método.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Produtor, impacto, targeting, recursos, ride/lifecycle; não duplicar Fly ou efeitos. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Consumidor exato do projétil

`EntityMosquitoSpit` class SHA-256 `103a06073f0aff7d2db2802dbac951467f1728adf8a463ce666cafc614107cb5`. `onEntityHit(EntityHitResult)V` Code `10c65b1c5a777b23096243c4aac0001f114b9d0060f928ef7de895098ca2a6fa` @0–35, owner LivingEntity → pede hurt(mobProjectile(self,owner),4f) ao alvo, descarta boolean; @36–71 se alvo CrimsonMosquito e servidor aumenta bloodLevel em 1 por setter, independentemente de hurt aceito e mesmo sem owner vivo resolvido. Não interpretar como dano final ou cura. `canHitEntity` Code `261bbfb0eed7ddb7e93aa0ab6fdbe15af0ad08a183e8973b82c3cd75325fe5be`: exclui spectator, não vivo, não pickable; owner ausente ou leftOwner ou não passageiro do mesmo veículo permite. `setShooter` Code `a3beed4a5211bb35d1b6ab3224b7261ec60eabae018e9f178fd7abaea5389948` grava UUID e network id para entidade não nula. `getOwner` Code `e3baa92d9c2938f1cfcf74edbfb44874c77ac9a2de084f8e1df450f182efeb9c`: UUID e ServerLevel → lookup UUID, caso contrário network ID não zero → lookup ID, senão null. Save/read Code `02a1c118ed45a504fa0a93971be42d5eb543859c080bd82b1cc6e2bacf073d5c` / `a1d9a3564ae9797d55555a33bfa7152dd2dc0aa09f994f739ecb75ff9c720a38`: Owner UUID condicional, LeftOwner, não network id. `tick` Code `89c2185c38f00f2265421ad28ead66fd7ccee7e289133dcbd797188f0537c217` verifica leftOwner, Entity.tick, raycast ProjectileUtil.getHitResultOnMoveVector com canHitEntity; hit não MISS → onImpact. `onImpact` Code `a687a8141d33158a222f0779c2cbf18deee92f57076d8e8eeb42798d4024138b` distingue ENTITY/BLOCK; `onHitBlock` Code `6b28d5db474db8bd07e071b192493049908e4275efb37bd07fc2ceabeeee5731` remove DISCARDED no servidor. `onEntityHit` não remove projétil nesse corpo. tick também remove se em água/bubble, aplica drag 0.9900000095367432 e gravidade -0.05999999865889549 no Y salvo noGravity. Permanecem pendentes produtor de spit, lifecycle de montagem, recursos e clamps, bem como fronteiras não retidas; não contar projétil como nova raiz independente da criatura.

**Evidência adicional:** CI [48159353536](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48159353536) SUCCESS no HEAD `9b6e36b1cd0b02bd86e46473854ac417346aa5e1`; artifact 16215315329 ZIP SHA-256 `3be4dfb024e166d9dc8e2f2fbe530e6d4b12d21b3ec99d13ced87feb0ded388f`, interoperability-followup.json SHA-256 `ed336779526e732486aebcc98c5622662c43db77d892c4eec73141c04fa9a902`; host 16213633607 ZIP SHA-256 `3efd5f24a2745fbff361fc6fd65e0cf407ddde18647ca34094deceb0a213f6aa`, host-followup.json SHA-256 `ba2ffa793a97f1ebabf19b1a65c03251b1794755fae354ecd54dd59635fe47e7`. ZIP e JSON recalculados, digests Actions conferidos. Publisher 2.1.13 exato; NO_MUTATION / hook NOT_VERIFIED / QA NOT_TESTED.
