# Bunfungus

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:bunfungus`, AMEntityRegistry.<clinit> @1528–1539 #283, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityBunfungus SHA-256 a594204b5e98a41f686f681da151f851a68e9b300264a14531a15b9efdcd400f. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`tick` Code f9ff3beebbf78d9475a0df64a194cc745921eddd16a462856de733a11bb7058b @431–518 launch e pedido de dano ATTACK_DAMAGE.getBaseValue; @524–681 slam d<2.5, AABB inflate2, gates, knockback e dano base solicitado. @709–724 heal1 a cada tickCount%40; @1070–1097 servidor decrementa transformsIn positivo. Getter 46f5dea931a877f5ea506d79e513602e60acdb1748061f8c1a655bf9791afe1f min(50,valor). mobInteract d1ea2a570e698ad8fdfb98e9d086d759710058d8c9f9f3f475e39d5d02b334a4: super/item sem sucesso, mão da criatura vazia, isCarrot, copia count1 e shrink1 salvo criativo; retorna super.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Gates completos, transformação, targeting e persistência. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Fronteira AoE e impulso

`tick` @330–724 executa o ramo ofensivo no servidor; alvo não nulo vivo, acorda se dormindo, animationTick==5. BELLY distância ao alvo <3.5; SLAM <2.5. Ambos consultam LivingEntity em AABB próprio inflado 2, permitem o alvo selecionado ou Monster (sem inferir filtro geral de facção) e excluem tipo na tag BUNFUNGUS_IGNORE_AOE_ATTACKS; aplicam dano mobAttack pelo valor BASE de ATTACK_DAMAGE, ignoram retorno hurt. SLAM usa AMCompat.knockback força 0.20000000298023224 com diferenças X/Z; BELLY usa `launch(LivingEntity)V` Code `0ba411a45b15935b6d37f52c1b828302e7ea55d82c1f17a697d396b748c81ae2`: só alvo onGround, dx/dz=alvo-self, D=max(dx²+dz²,.001), fator=6+2*nextFloat, push(dx/D*fator, .6+.7*nextFloat, dz/D*fator), sorteios separados; sem normalização euclidiana. `defendsMungusAgainst` Code `4c4befdf2b071eba72b23338c273a293efd6d041d0367b53ee392275451dbb13`: retorna true se alvo não Player ou criatura carroted. Não confundir com autorização universal de dano. Ainda falta seleção de animação, transformação, estado carroted e persistência.

**Evidência adicional:** artifact 16215315329, CI [48159353536](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48159353536) SUCCESS no HEAD `9b6e36b1cd0b02bd86e46473854ac417346aa5e1`, ZIP SHA-256 `3be4dfb024e166d9dc8e2f2fbe530e6d4b12d21b3ec99d13ced87feb0ded388f`; JSON SHA-256 `ed336779526e732486aebcc98c5622662c43db77d892c4eec73141c04fa9a902`, grupo additional_gameplay_candidates. Hashes recalculados e digest Actions conferido. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED.

### Consumo da cenoura e reforço temporário — 09/12/2026

`tick()V` Code `f9ff3beebbf78d9475a0df64a194cc745921eddd16a462856de733a11bb7058b` @725–755: sem animação e mão principal satisfaz isCarrot, seleciona ANIMATION_EAT. Durante EAT, a cada animationTick%4==0 solicita evento EAT/som; @796–874, animationTick>=18 e stack principal não vazio: shrink(1), setCarroted(true), solicita DAMAGE_BOOST por 1000 ticks pelo ctor de dois argumentos e REGENERATION por 1000 ticks amplifier 1 (ambos booleanos de addEffect descartados), solicita heal(8). O gate de servidor do bloco ofensivo anterior não abrange automaticamente este ramo; o corpo não retesta isCarrot no consumo tardio, não afirmar autoridade adicional nem efeito aceito. Não presumir que Strength afeta a AoE documentada: ela lê o valor base do atributo. @1472–1548 no servidor, dia, sem alvo, !begging, !inWaterOrBubble, tickCount%10==0 e nextInt(300)==0 → setSleeping(true); caso as quatro condições de ambiente/alvo falhem, limpa sleeping se ativo. O custo de oferta do jogador permanece distinto do consumo da mão da criatura. Falta confirmar seleção do ataque, produtores/limites da transformação e semântica/persistência de carroted.

**Evidência:** [CI 48170481198](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48170481198) SUCCESS no HEAD `374bb6e5f8e7f3c36fa1f9b3e6e578665862600c`; artifact 16221264919 ZIP SHA-256 `80a52ad813c975a6d0fd875614af2071e56869c60ecbb5acfb6be167d0da093b`, interoperability-followup.json `8d3a07ed5d394974100d85cc3dcce8f7aae1d38f92a6faa79ac7ce008a187692`, hashes recalculados e digest Actions conferido. Grupo additional_gameplay_candidates e resources, reprodução docs/qa/alexsmobs_230_differential.py no HEAD citado. PARTIAL, NO_MUTATION / hook NOT_VERIFIED / QA NOT_TESTED.

### Tags de exclusão e alimento publicados — 09/12/2026

`data/alexsmobs/tags/entity_type/bunfungus_ignore_aoe_attacks.json` SHA-256 `91124638eaa6df9d927549bc75de4adc245496478bd8080d89b3ebdc1ef18a89`, replace=false: `#alexsmobs:bunfungus_ignores`, `minecraft:creeper`. Tag referenciada `bunfungus_ignores.json` SHA-256 `defa0d03992084b7057876548683d50374914a65596ec53116b205082e2536f2` declara `creeperoverhaul:mushroom_creeper` com required=false. `data/alexsmobs/tags/item/bunfungus_foodstuffs.json` SHA-256 `983ca1271ffbf8d90b7360dd7ab7f1c53043114688dae4c84af3cc05fbb7bdb2`, replace=false: carrot, golden_carrot no namespace minecraft. Composição publicada; não deduzir sem o consumidor que isCarrot sempre resolve exatamente essa tag, nem converter o comentário do JSON em prova de pacificação permanente.

**Evidência:** [CI 48170481198](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48170481198) SUCCESS no HEAD `374bb6e5f8e7f3c36fa1f9b3e6e578665862600c`; artifact 16221264919, ZIP SHA-256 `80a52ad813c975a6d0fd875614af2071e56869c60ecbb5acfb6be167d0da093b`, JSON SHA-256 `8d3a07ed5d394974100d85cc3dcce8f7aae1d38f92a6faa79ac7ce008a187692`, digest Actions conferido; grupos additional_gameplay_candidates e resources. PARTIAL, NO_MUTATION / hook NOT_VERIFIED / QA NOT_TESTED.
