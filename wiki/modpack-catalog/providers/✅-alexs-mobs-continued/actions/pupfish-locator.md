# Pupfish Locator

**Estado:** ⚠️ PARTIAL — registro e ramo funcional observados, N2 não certificado.

## Identidade e versão

- Provider Alex's Mobs Continued 2.1.13; `alexsmobs:pupfish_locator`, registro distinto em AMItemRegistry.<clinit> @2304–2315; bootstrap 214 aponta para `lambda$static$119()Lnet/minecraft/world/item/Item;`. Corpo da factory ainda não projetado, portanto o vínculo entre item e tipo PUPFISH não é certificado.
- Publisher SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Modlist registra 2.1.13; divergência física histórica 2.3.0 permanece separada.

## Contrato binário observado

`ItemEcholocator` class SHA-256 `e7f3b13564d9f2301847d4f2aa6e3225d71b06b51f481fe05978c21ded9fd8ad`. `getNearbyPortals` Code `5ac643bb8f1c96e1a2509a39995a386841f11912f6ff72975231f77c46d212df` @94–177: para EchoType.PUPFISH, obtém AMWorldData; se dado/chunk ausente retorna lista vazia. Se presente, envia MessageSetPupfishChunkOnClient(x,z) via sendMSGToAll @123–146; se jogador já estiver no chunk retorna lista vazia, senão retorna posição central do chunk com Y da posição inicial. A chamada não demonstra busca limitada ao argumento 128: esse ramo usa chunk persistido.

`use` Code `50678c167684bb12c86a16e7a042cb18561c54496e53d871cac88f9de72ff517`: construtor EntityCachalotEcho recebe booleano PUPFISH @69–84. Busca servidor @89–122; ramo PUPFISH @201–272 escolhe posição candidata de menor distância quadrada. Ramo comum de destino @454–596: vetor para centro, shoot com velocidade 0.4 e imprecisão 0.3, solicitação de spawn e desgaste 1; cooldown 5 ticks @599–605 inclusive sem destino. [Echolocator](echolocator.md) documenta o consumidor comum. Não presumir durabilidade máxima, existência normal do chunk, geração, aquisição, efeitos do cliente ou custo adicional.

## Evidência e fechamento

CI 47713944491, artifact 16015359633, residual.json SHA-256 `d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd` (registro); CI 47728885449, artifact 16021416851, interoperability.json SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b` (comportamento); hashes conferidos. Próximo: factory $119, AMWorldData, consumidor da mensagem e receita/drop, construtor e ciclo do sonar. Não criar certificado antes de fechar identidade, comportamento, parâmetros, targeting, custo e boundary. NO_MUTATION, hook NOT_VERIFIED, QA físico NOT_TESTED. Universo aberto.
