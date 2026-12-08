# Cosmic Cod

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:cosmic_cod`, AMEntityRegistry.<clinit> @1511–1522 #282, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityCosmicCod SHA-256 fba44a1edc2a8b89e7e15e161e5d86801ffa01f22de41cb8c6d35fc9cfb14011. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`hurt` 127e05cccabb472c4d91f24ab54a9131bd26c92a85f2595714743173c847605f super true → teleportIn5. `tick` 976e4b9d3374631c52b2ba4088e1fc67e6ba4c88eb58be1bfbd1a5831c5fbcb1 @200–389 servidor, timer0, outros CosmicCod AABB ±8; teleport() não nulo → baitballCooldown5 e chamadas dos outros teleport(DDD) com coordenadas originalmente propostas; retorno ignorado. teleport() e337ce4f8e3e7ca6baa5b665308ecddae2a41b13ce293baa6de48d9200e92267 vivo/servidor X/Z+(nextDouble-.5)*64, Y+nextInt64-32; se true limpa circlePos e retorna proposta. teleport(DDD) b7c56c0daeb99c6eb3c1075ae61d9397650f745a89f20db238a6261800780073: air e não água, som antes de EventHooks.onEnderTeleport, cancelado false, senão event46 e teleportTo coords do evento, true. Sem garantia de destino comum ou revalidação explícita. reset baitball120+nextInt100.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Persistência, outros produtores e settlement host. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Complemento causal — grupo e agendamento

`createAndSetLeader(EntityCosmicCod)EntityCosmicCod` Code `d8eee614e8f52743386e36131cebd1ec7c2beaf9b801654c30efa1efde178235` @0–10: atribui groupLeader e chama increaseGroupSize no líder fornecido, devolvendo esse líder. Não equivale a filtro de membership no teleporte de vizinhos. `hurt(DamageSource,F)Z` @0–17: devolve exatamente o resultado de Mob.hurt e rearma teleportIn=5 somente se esse resultado for verdadeiro. `resetBaitballCooldown()V` Code `b3cef5f92067c9c7e23ba11a068fbf4b00726131a49f2c317ae5c6b72ac22858` é o produtor distinto do cooldown de grupo já descrito. Não tratar como teleporte garantido nem como mana. Persistência e settlement host permanecem abertos.

Fonte do complemento: mesmo artifact 16188131615, grupos `additional_gameplay_candidates` ou `open_contract_boundaries`, ZIP e JSON SHA-256 conferidos novamente nesta sessão; nenhum novo certificado, nenhuma mutação runtime.

### NBT e semântica de despacho

`addAdditionalSaveData` Code `96111a4492e8c1705ad5817a8106ad89f94ad34a9edcbc5ef31666fde79928d0` / `readAdditionalSaveData` Code `b2dc11c6461b0457e614699a3dd0004bf9f8ded8afbf3bcc5cf79d27a622ab6c` delegam ao super e registram FromBucket; não serializam teleportIn, baitballCooldown, groupLeader ou circlePos nesses corpos. `saveToBucketTag` Code `c98bfd1d140b44c276b3a9e139ebc9f965f9b8f6ebb90874527c6726ced0caba` guarda nome se presente e saveAdditionalTo em CosmicCodData, depois setTag; `loadFromBucketTag` Code `4710345a52497769a37edc957387af5623da3b1e091b9575a68e36ab71e2eefe` chama readAdditionalFrom somente se a chave existe. `registerGoals` Code `0209e1407879be176ea2e051f3ed25ccc30776ea5c4838f98d846403afd9ef5c` instala EntityCosmicCod$AISwimIdle prioridade 0 e CosmicCodAIFollowLeader prioridade 1. A tentativa no tick ocorre na transição do timer positivo para zero, somente no servidor; falha não rearma automaticamente por esse ramo. A busca de vizinhos precede o teleporte do próprio peixe e não filtra membership. Som precede EventHooks.onEnderTeleport e pode ocorrer mesmo com cancelamento. O overload retorna true após solicitar teleportTo (void); o retorno não comprova chegada. Vizinhos recebem a proposta original, não o destino eventualmente alterado pelo evento. Sem custo de mana/jogador no ramo observado. Ainda faltam produtores adicionais e fronteira host do evento/teleporte.

**Evidência adicional:** CI [48159353536](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48159353536) SUCCESS no HEAD `9b6e36b1cd0b02bd86e46473854ac417346aa5e1`; artifact 16215315329 ZIP SHA-256 `3be4dfb024e166d9dc8e2f2fbe530e6d4b12d21b3ec99d13ced87feb0ded388f`, interoperability-followup.json SHA-256 `ed336779526e732486aebcc98c5622662c43db77d892c4eec73141c04fa9a902`; host 16213633607 ZIP SHA-256 `3efd5f24a2745fbff361fc6fd65e0cf407ddde18647ca34094deceb0a213f6aa`, host-followup.json SHA-256 `ba2ffa793a97f1ebabf19b1a65c03251b1794755fae354ecd54dd59635fe47e7`. ZIP e JSON recalculados, digests Actions conferidos. Publisher 2.1.13 exato; NO_MUTATION / hook NOT_VERIFIED / QA NOT_TESTED.
