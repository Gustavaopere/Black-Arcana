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
