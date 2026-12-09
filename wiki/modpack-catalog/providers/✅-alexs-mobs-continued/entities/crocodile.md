# Crocodile

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:crocodile`, AMEntityRegistry.<clinit> @100–111 #199, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityCrocodile SHA-256 f4b1e31cc8ab793c0eabe9c6304e109d6207f1f5b34c078eedb565f00212cd6a. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`tick` 525e4d867f7a7f9ea0c4d7b754fcc34433030e82de5dd33ac0c2ba577317f6f0 @883–942 ramo escudo damageShieldFor/stun25+nextInt20 se stun0; alternativo mobAttack base attack. @965–1102 vivo, alvo não nulo, água, dificuldade e outros gates; ANIMATION_DEATHROLL animationTick%10==0 e d<5 solicita 5 mobAttack; interrompe navegação durante giro.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Produtor, captura, gates completos, escudo e persistência. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Gatilho, captura, escudo e defesa

`doHurtTarget(Entity)Z` Code `680046b12b79f25b8217a4fd67564534fae32b4b1007470f0e351e2e9851e360`: NO_ANIMATION, lista passageiros vazia, stunTicks==0 → seta LUNGE; retorna true inclusive se não iniciou. `tick` @714–840 desloca horizontalmente .02 por yaw, distância alvo <3.5 e LOS; !isBlocking, largura alvo < largura própria, sem passageiros e !shift alvo → pede AMCompat.startRiding(target,self,true), boolean ignorado. @844–942 alvo bloqueando: se Player, damageShieldFor com ATTACK_DAMAGE base; stunTicks próprio se 0 passa a 25+nextInt(20); ramo não bloqueando pede dano mobAttack base, retorno descartado. @965–1102 alive, alvo, água, dificuldade não PEACEFUL ou alvo não Player, alvo montado especificamente na criatura; NO_ANIMATION → DEATHROLL. A cada animationTick%10==0 e distância <5 pede 5f mobAttack; sem confirmar resultado do host.

`damageShieldFor(Player,F)V` Code `c5c4c4d5df8b6044a03e4cc3e7b0ab527c0855551b180014de3c785649c5e49e`: item em uso deve satisfazer AMCompat.canShieldBlock; no servidor awardStat ITEM_USED; valor >=3 → desgaste 1+floor(valor) via AMCompat.hurtAndBreak na mão usada; se stack vazio limpa slot correspondente, som de quebra. `hurt` Code `99526ba55790d98e6ea642b441fe7273b6dd1a5cd099d82dfab4a571aa067f71`: invulnerável → false; senão cancela sit; se fonte getEntity não nula, tame e atacante não Player nem AbstractArrow, passa (dano+1)/3 ao super; retorna boolean super. Não usar getDirectEntity como substituto de getEntity. Ainda falta persistência, posição/liberação da vítima e origem dos gates de animação.

**Evidência adicional:** artifact 16215315329, CI [48159353536](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48159353536) SUCCESS no HEAD `9b6e36b1cd0b02bd86e46473854ac417346aa5e1`, ZIP SHA-256 `3be4dfb024e166d9dc8e2f2fbe530e6d4b12d21b3ec99d13ced87feb0ded388f`; JSON SHA-256 `ed336779526e732486aebcc98c5622662c43db77d892c4eec73141c04fa9a902`, grupo additional_gameplay_candidates. Hashes recalculados e digest Actions conferido. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED.

### Posicionamento e dano periódico da vítima — 09/12/2026

`positionRider(Entity,Entity$MoveFunction)V` Code `1520c9696705e6f2c33d4209f6418d6d159c9cd05d859a94c7892ed549df48a6`: se lista de passageiros não vazia, yBodyRot=wrapDegrees(yaw−180). Se hasPassenger(vítima), `a=yBodyRot*0.017453292f`; posição solicitada via Entity.setPos é (self.x+2*sin(π+a), self.y+0.10000000149011612, self.z+2*cos(a)); parâmetro MoveFunction não é lido. Incrementa passengerTimer em cada chamada nesse ramo; alive e contador>0 múltiplo de40 → pede hurt(mobAttack(self),2f), ignora retorno. Não equiparar automaticamente chamadas a ticks nem pressupor guard servidor dentro deste método. `tick` Code `525e4d867f7a7f9ea0c4d7b754fcc34433030e82de5dd33ac0c2ba577317f6f0` @407–431 zera contador positivo quando lista vazia; @1119–1155 isInLove e alvo presente limpa target; decrementa stunTicks positivo; cliente produz partículas no ramo seguinte. O dano de posição é distinto do pulso DEATHROLL, sem garantia de acúmulo no host. O gate de liberação continua pendente.

Recurso `data/alexsmobs/tags/entity_type/crocodile_targets.json` SHA-256 `4a6490d3cb1d4c1bfeafb4d519c3f4c1c8a6fe20f9fdf0a6e93e30c35dfe5e2d`, replace=false: #alexsmobs:passive_land_animals, #alexsmobs:villagers, alexsmobs:kangaroo, gelada_monkey, catfish, caiman, triops (mesmo namespace). Composição publicada, não resolução efetiva em runtime; produtor de seleção ainda pendente.

**Evidência:** [CI 48170481198](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48170481198) SUCCESS no HEAD `374bb6e5f8e7f3c36fa1f9b3e6e578665862600c`; artifact 16221264919, ZIP SHA-256 `80a52ad813c975a6d0fd875614af2071e56869c60ecbb5acfb6be167d0da093b`, JSON SHA-256 `8d3a07ed5d394974100d85cc3dcce8f7aae1d38f92a6faa79ac7ce008a187692`, digest Actions conferido; grupos additional_gameplay_candidates e resources. PARTIAL, NO_MUTATION / hook NOT_VERIFIED / QA NOT_TESTED.
