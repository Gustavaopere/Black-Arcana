# Void Worm

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:void_worm`, AMEntityRegistry.<clinit> @1086–1097 #257, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityVoidWorm SHA-256 7092a8cb80feaffae1dad8c5d327c45ee28632552bfc9b4fdfbd4e2ed349bbd3. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`createPortal(Vec3,Vec3,Direction)` 6f261b22acc83981d36ed6c87373cbe25fa54596ae7e91bfe17b75610f9cd779 servidor portalTarget null, ray COLLIDER/NONE, hit pos ou self + normal BlockHitResult, factory VOID_PORTAL, facing do vetor relativo, lifespan10000, addFreshEntity ignorado, grava portalTarget, setDestination AMBlockPos.fromCoords, cooldown300. wormAttack d903173aa527f6ccd17e7a6e55e29d4a74eff110a07bb63ac4d09c3c51a0f791 multiplica config voidWormDamageModifier, EnderDragon reallyHurt metade senão hurt, retorna bool.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Produtores, partes, settlement portal/projétil, persistência e config. Distinto da invocação e Carver. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Gatilhos de portal, projétil e política de mundo nativa

`tick()V` Code `b23fd35e4e65fb117f0a5e25fb31ecea85a560e8f1b8c89f12d9956b1fb5fb72` @222–396: se deslocamento absoluto de cada eixo entre posição anterior e atual <.009999999776482582, stillTicks++, senão zera. stillTicks>40 e makePortalCooldown0 → createStuckPortal; depois decrementa cooldown positivo. Idle cooldown positivo decrementa; zero e nextInt(100)==0 → createPortalRandomDestination, rearma 200+nextInt(1000) independentemente de criação aceita. @937–1039: portalTicks positivo decrementa; se novo valor==2 e teleportPos não nulo solicita setPos(teleportPos.x/y/z), limpa campo; portalTarget não nulo e lifespan<5 limpa referência. Atualiza boss progress HP/maxHP e chama breakBlock.

`createStuckPortal()V` Code `0f772d0c67167a3fdca9d34317cf1d618817d3820dc39b859674994ccc264dbb`: target presente → destino target.position + (nextInt(8)-4,2+nextInt(3),nextInt(8)-4); senão heightmap MOTION_BLOCKING na posição própria acima 10+nextInt(10), centro do BlockPos. `createPortalRandomDestination()V` Code `092680b00858be38843da282597e6a89ba7de5bd45e9c804d588731a0541e198`: 15 tentativas (não encerra no primeiro acerto), X/Z próprios+nextInt(60)-30, altura MOTION_BLOCKING; se height<10 acima50+nextInt(50), senão acima nextInt(30); conserva último isEmptyBlock e, se não nulo, chama createPortal(position+look*20,destino,null). `spit(Vec3,Z)V` Code `30daaa213aeef380f92a1dbfb56108d90e06bcf6868f00e2691517bb6c5a8064`: gira vetor por -yaw*.017453292, cria EntityVoidWormShot(level,self), solicita shoot(dx,dy+.35f*sqrt(float(dx²+dz²)),dz,.5f,3f), evento/som salvo silent, openMouth(5), addFreshEntity ignorado. O parâmetro boolean não é lido nesse corpo; sem inferir modo alternativo.

`breakBlock()V` Code `c0bdee34ebb97cd183ece130827c39749a796f75d4958ebbcd56b045071d2663`: contador positivo decrementa e retorna. Servidor/counter0/mobGriefing; x/z round(AABB.min)..round(max), y round(minY)-1..min(round(maxY)+1,127), estado não ar, shape não vazia, tag VOID_WORM_BREAKABLES, fluido vazio e bloco!=AIR → delta X/Z*.6000000238418579, flag true, destroyBlock(pos,true) ignorado. Se estado anterior tag ICE, solicita setBlockAndUpdate(pos,WATER) mesmo sem verificar retorno da destruição. Flag candidato true → counter10. Não inferir transação atômica ou proteção de mundo. Remanescentes: seleção de ataques, partes e impacto EntityVoidWormShot, portal consumidor específico, NBT e config. PARTIAL, sem duplicar raiz de invocação/Carver.

**Evidência adicional:** CI [48159353536](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48159353536) SUCCESS no HEAD `9b6e36b1cd0b02bd86e46473854ac417346aa5e1`, artifact 16215315329, ZIP SHA-256 `3be4dfb024e166d9dc8e2f2fbe530e6d4b12d21b3ec99d13ced87feb0ded388f`, interoperability-followup.json SHA-256 `ed336779526e732486aebcc98c5622662c43db77d892c4eec73141c04fa9a902`, grupo additional_gameplay_candidates. Ambos recalculados nesta retomada; fingerprint interno confere com publisher 2.1.13. Reprodução: `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output`. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

### Filtro de destruição publicado — 09/12/2026

`data/alexsmobs/tags/block/void_worm_breakables.json` SHA-256 `65464ac1f1c9903a37bca25ac61cd9e89b26de298c937312280a71d7ee9cd4de`, replace=false: `#minecraft:leaves`, `minecraft:bamboo`, `minecraft:chorus_plant`, `minecraft:chorus_flower`. É o conjunto declarado, não a resolução da tag em um mundo; o ramo ICE do bytecode continua condicional, não inferir que gelo é quebrável por padrão. Sem autorização genérica para destruir blocos.

**Evidência:** [CI 48170481198](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48170481198) SUCCESS no HEAD `374bb6e5f8e7f3c36fa1f9b3e6e578665862600c`; artifact 16221264919, ZIP SHA-256 `80a52ad813c975a6d0fd875614af2071e56869c60ecbb5acfb6be167d0da093b`, JSON SHA-256 `8d3a07ed5d394974100d85cc3dcce8f7aae1d38f92a6faa79ac7ce008a187692`, digest Actions conferido; grupos additional_gameplay_candidates e resources. PARTIAL, NO_MUTATION / hook NOT_VERIFIED / QA NOT_TESTED.

### Complemento causal — 09/12/2026

registerGoals Code 1d925b94c534cc8375b8fa7fe5e14d4a35f3c99843ee836aed65578b968884d1: AIEnterPortal, AIAttack, AIFlyIdle; nearest3D Player/EnderDragon intervalo10. NBT add/read Code 5fc9a4bc4dad4b7ac0a71c871b2a1f2206c26947ede160e429d3ed53aae83186/7cbb3e3907dd82f9159ed4dcec9142a8dcd46d02c0466945376f8689648b9783: ChildUUID, PortalTicks, MakePortalTime (makeIdlePortalCooldown), MakePortalCooldown, WormSpeed, Splitter. Não inferir outros campos. Coleta traz VoidWormPart.hurt/die/getWorm/getHealthThreshold e VoidPortal.tick; falta fechar split, fase ataque e impacto de VoidWormShot.

**Evidência adicional:** [CI 48409106349](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48409106349) SUCCESS HEAD `4ad7e08a1b6bf29350e4fea4a692f8f356f10c93`; artifact 16338027106 ZIP SHA-256 `b5c975ee664f38e74a645743f47f765a2fa726d2af889455d889c930acb311c7`, JSON SHA-256 `672a456968c7d598582989a8673ab328abe46b9c52dfacc8e3f1588688e6e226`; host 16335819386 ZIP SHA-256 `feee5537d7f0d29b1bb5597cf7272a9ed2bcd506bb9fb27278f72343e70088d5`, JSON SHA-256 `0b8d556df7fa35a8b460e1498650e126744218e6608b4c65ce3c901b87d99d45`. Grupos partial_entity_settlement/entity_contract_producers, host 21.1.250; hashes recalculados e conferidos com digest Actions. Reproduzir docs/qa/alexsmobs_230_differential.py nesse HEAD com --interoperability-followup-output e --host-followup-output. Complemento, não certificação antecipada. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
