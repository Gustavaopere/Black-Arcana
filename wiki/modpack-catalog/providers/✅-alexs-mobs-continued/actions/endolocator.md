# Endolocator

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:endolocator`.
- Registro binário: AMItemRegistry.<clinit> @1716–1727; factory $77.
- Classes/declaracões relevantes: ItemEcholocator é candidato a classe compartilhada, vínculo da factory ainda não projetado..

## Comportamento e escopo

Variante de ferramenta de localização, identidade de registro independente. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver factory e modalidade efetiva, regras de detecção, custo e distinção de Echolocator. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato observado no binário — sonar de portal

Factory `$77` Code `7b2c8ff8832897df042175a7cdb97f4b441dc03fe323328c0ce68eeaeea1b836`: `EchoType.ENDER`, durabilidade declarada 25. `getNearbyPortals` Code `5ac643bb8f1c96e1a2509a39995a386841f11912f6ff72975231f77c46d212df`: consulta POI com argumento raio 128 e ocupação ANY, predicado `END_PORTAL_FRAME_KEY`; na ausência de candidatos, `findNearestMapStructure(StructureTags.EYE_OF_ENDER_LOCATED, origin, 100, false)` @61–90. Não converter o argumento 100 da busca de estrutura em distância em blocos. Ramo ENDER seleciona candidato pelo menor distSqr @127–275; não usa cache de cavernas. Restam definição do POI e fronteira de busca do host.

`ItemEcholocator.use(Level,Player,InteractionHand)` Code SHA-256 `50678c167684bb12c86a16e7a042cb18561c54496e53d871cac88f9de72ff517`: ramo de busca no servidor @89–449, construção de `EntityCachalotEcho` ligada ao jogador; centro do bloco convertido em vetor @454–508, `tickCount=15`, `shoot(DDDFF)` com velocidade 0.4 e imprecisão 0.3 @511–532. Solicita spawn, som/evento e `hurtAndBreak(1)` @596 quando há destino; cooldown de 5 ticks @599–605 inclusive sem destino. `EntityCachalotEcho.tick` Code `0412400e8e9c7b05d85d6e5329f85309d1e043101b94634ddafede59e26814a4`: remoção quando tickCount > 100, movimento pelo delta capturado, fator de amortecimento 0.9900000095367432, sem gravidade; variante lançada pelo jogador usa noPhysics. Não aplicar automaticamente o descarte por água/bloco da variante de baleia ao jogador. Restam construtor do projétil, consumidor de colisão/owner e cadeia de aquisição.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeções binárias, sem executar jogo. Estado permanece PARTIAL; `NO_MUTATION`.

## Fechamento N2 — consumidor e aquisição SHA-exatos

Estados PARTIAL anteriores são históricos neste escopo.

- **identity:** alexsmobs:endolocator; Factory $77 Code 7b2c8ff8832897df042175a7cdb97f4b441dc03fe323328c0ce68eeaeea1b836, EchoType.ENDER.
- **behavior:** getNearbyPortals Code 5ac643bb8f1c96e1a2509a39995a386841f11912f6ff72975231f77c46d212df: POI radius128, ANY, END_PORTAL_FRAME_KEY; fallback findNearestMapStructure(StructureTags.EYE_OF_ENDER_LOCATED, origin,100,false). AMPointOfInterestRegistry class 5175fa2aece776523dea89488d1511babbc3ab370853123f053a20d3cc4bccb9 factory $0 Code 44ad17a267039e4df1a590e64f16eff9db6bcb4e21b8f3c5ede66178792ea9da instancia PoiType com estados de Blocks.END_PORTAL_FRAME, 32 e 6. Escolha menor distSqr entre candidatos, sem cache de cavernas.
- **parameters:** Durabilidade 25. Argumento 100 do host não é distância comprovada em blocos. ItemEcholocator.use(Level,Player,InteractionHand) Code 50678c167684bb12c86a16e7a042cb18561c54496e53d871cac88f9de72ff517; destino → vetor ao centro, tickCount=15, shoot velocidade 0.4, imprecisão 0.3, solicitação de spawn/som/evento/desgaste 1. Cooldown 5 ticks inclusive sem destino, sem mana ou dano nativo.
- **targeting:** Jogador/owner e POI/estrutura retornada pelo host; não garante portal completo ou acesso. Sem targeting de entidade pelo eco.
- **costs:** Receita 4 ender_pearl + echolocator, 1 resultado SHA c96ccc85658915d221d6ff718b2b2cc031e4cf7ad23c0a7f4b7638789cdec391. Desgaste 1 solicitado com destino; cooldown 5 inclusive sem destino.
- **integration:** Observar seleção do destino, parâmetros de shoot, owner, custo e cooldown nativos; não spawnar segundo eco ou alterar cache/mensagem fora da autoridade do provider. EntityCachalotEcho class d4d22d144f93664e1c3ac3c587466bf886a276889e84ddad22fdc8c19b4a165e; ctor (Level,LivingEntity,ZZ)V Code ee52435800599034d7de752b27e86e89ba1ff13a62564e433a506ae658e0bf69 sets shooter, offsets horizontal from head yaw ±90°, half width, Y+1, playerLaunched=true, green conforme argumento, faster animation. shoot(DDDFF)V Code 150926ff8e87262ae8e8eb01f66e28cf9d21cc3c52cde1648b58417c5c7e5f00: normaliza vetor, soma gaussianas independentes ×0.0075×imprecisão em X/Y/Z, escala pela velocidade. tick Code 0412400e8e9c7b05d85d6e5329f85309d1e043101b94634ddafede59e26814a4: posição += delta capturado, delta ×0.9900000095367432, sem gravidade, noPhysics para playerLaunched, descarte tickCount>100. canHitEntity Code 4c62500d32a52d8e11d85fa337ac4c8cf97be346ed0fd0220faec713b8b65485 retorna false imediatamente se playerLaunched; onHitBlock Code 16d32bfe0d9a3a8f2513374f14f38f805a7b76e2b21fc6e5a356bb9ab7b5a521 remove apenas não-player no servidor. onEntityHit Code d5067139e94f5fff6b15d7e4cc11d8ac4db3f9373e6e1c2c5813af47a07890f9 não aplica dano; clones/retorno de baleia não são ação do jogador. setShooter Code e5a0668f1d7377700add3bfd4beed0398fcffe2780cbfd59c15e5c3068a0893f registra UUID e ID; getOwner Code bab381558f457758f6b1e01d8824284bf92ff68c42ea498953e5c067c7ebc50d resolve UUID no ServerLevel, ID como alternativa fora desse ramo. save/load Code f49bc8c95d972a59056a7eed70dace24829b7b8febb4199165eefa5a10708e65 / 5529d1192cec80e426f0eb8cfa28aeba00dd47585735885b42e06f4b6c37e30f persistem Owner, LeftOwner, Green; playerLaunched não é salvo por esses métodos, não prometer reload equivalente. NO_MUTATION, hook e dispatch NOT_VERIFIED, QA NOT_TESTED.
- **validation:** CI 47890804971 jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451 ZIP SHA 3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26, interoperability-followup.json SHA dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7. Reutiliza artifact 16021416851, interoperability.json SHA 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b. Hashes conferidos. Workflow alexsmobs-230-differential e coletor --interoperability-followup-output.

Não presumir valores de configuração implantados, aceitação de spawn/desgaste, funcionamento multiplayer ou hook seguro. Autoridade do host para busca, colisão e ciclo físico preservada.
