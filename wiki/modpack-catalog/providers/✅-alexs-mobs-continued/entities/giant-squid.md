# Giant Squid

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:giant_squid`, AMEntityRegistry.<clinit> @1562–1573 #285, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityGiantSquid SHA-256 98b98ba8494ed4142ee7ec7038276391e0338870161139bbf662110719fd7fa4. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`tick` 5f83f39581cfd7c7cfe26196f8281e3bad91b1e104450b7d3e4380d72b897ed1 @288–331 holdTime%20==0 e >30 pede mobAttack3+nextInt5. getGrabbedEntity 34c3c85660fda6f93274e7d54549809fb6abb4fa84383411278c0cc600312b32; spawnInk 63aaa6b73d8663f75d0992b049b809d28368f37302424a4e810fa37dd384914c só evento/som e 30 partículas no servidor, não prova status/dano.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Produtor/saídas, tickCaptured, targeting; não contar tinta visual separadamente. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Complemento causal — reação a dano e fuga da baleia

`hurt(DamageSource,F)Z` Code `e10ff903633d14cb8a9d12e7dc26fffcf1d5a328d648db6f38e7fdfea3d04ccf` @0–42: executa WaterAnimal.hurt antes dos demais gates; retorna true exclusivamente no ramo com super true, lastHurtByMob não nulo, !isCaptured e nextBoolean true, que chama spawnInk. Nos demais ramos retorna false, inclusive se o dano do host já foi aceito. Não usar o retorno dessa override como equivalência à ausência de dano.

`tickCaptured(EntityCachalotWhale)Z` Code `101786914f4a9cd74c87db63c7868dc31a58f210bc9aed78f58a16426d86c60a` @0–116: define resetCapturedStateIn=25. Se nextInt(13)==0, chama spawnInk, pede dano mobAttack de 4+nextInt(4) (4–7) à baleia com autoria da lula; ignora o retorno de hurt. Se, nesse ramo, nextFloat<=0.3f, limpa captured, e com outro nextFloat<0.2f solicita spawnAtLocation(LOST_TENTACLE); retorna true. Demais ramos setCaptured(true), setSquidPitch(0) e false. São probabilidades por chamada elegível, não por segundo. Frequência/autoridade do caller baleia e liberação da outra mecânica de agarrar ainda não demonstradas. Tinta não é status comprovado.

Fonte do complemento: mesmo artifact 16188131615, grupos `additional_gameplay_candidates` ou `open_contract_boundaries`, ZIP e JSON SHA-256 conferidos novamente nesta sessão; nenhum novo certificado, nenhuma mutação runtime.

### Agarramento nativo — posição, dano e saída temporal — 09/12/2026

`tick()V` Code `5f83f39581cfd7c7cfe26196f8281e3bad91b1e104450b7d3e4380d72b897ed1` @245–332 se isGrabbing, resolve getGrabbedEntity; no servidor e entidade não nula, escreve GRAB_ENTITY com ID e, holdTime%20==0 && holdTime>30, solicita mobAttack(self) 3+nextInt(5) (3–7), ignora retorno. @332–462 se entidade não nula e viva, seta pitch próprio0, calcula vetor local (0,0,2+7*(1−.2f*grabProgress)), aplica xRot(−pitch*0.017453292f) e yRot(−bodyYaw*0.017453292f), atribui ao alvo delta=(posição própria+offset)−posição alvo. O corpo não restringe explicitamente essa atribuição ao servidor no trecho. @462–500 incrementa holdTime no ramo grabbing mesmo se alvo nulo/morto, quando novo valor>1000 zera e setGrabbing(false); fora de grabbing zera holdTime. @1202–1237 no servidor: resetCapturedStateIn>0 decrementa, caso contrário setCaptured(false); o clearing ocorre no tick que começa com contador não positivo, não necessariamente no tick que o reduz a zero. A captura pela baleia e agarramento ofensivo são estados distintos; falta identificar produtor de grabbing, autoridade/frequência do caller da baleia, e roteamento/persistência das partes.

**Evidência:** [CI 48170481198](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48170481198) SUCCESS no HEAD `374bb6e5f8e7f3c36fa1f9b3e6e578665862600c`; artifact 16221264919 ZIP SHA-256 `80a52ad813c975a6d0fd875614af2071e56869c60ecbb5acfb6be167d0da093b`, interoperability-followup.json `8d3a07ed5d394974100d85cc3dcce8f7aae1d38f92a6faa79ac7ce008a187692`, hashes recalculados e digest Actions conferido. Grupo additional_gameplay_candidates e resources, reprodução docs/qa/alexsmobs_230_differential.py no HEAD citado. PARTIAL, NO_MUTATION / hook NOT_VERIFIED / QA NOT_TESTED.
