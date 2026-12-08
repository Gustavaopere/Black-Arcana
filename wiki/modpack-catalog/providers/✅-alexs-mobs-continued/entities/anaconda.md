# Anaconda

**Estado:** ⚠️ PARTIAL — raiz independente observada; N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge; JAR alexsmobs-2.1.13-neoforge+1.21.1.jar, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. Registry `alexsmobs:anaconda`, AMEntityRegistry.<clinit> @1324–1335 #271, Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7; EntityAnaconda SHA-256 d939ec793d51e612071741b947430b43f415933c9c44605deb09faa7f74a46b3. Modlist seleciona 2.1.13; divergência física histórica 2.3.0 separada.

## Comportamento, parâmetros, targeting, estado e custos

`tick()V` Code c97e89c4d7c1c27a50efd4e8f39ad1dcb76697b4326bfcfa93d6e5c265d27bae @148–443: isStrangling, servidor e alvo vivo; deslocamento próprio rumo ao topo do alvo com largura/yaw; delta do alvo zero no chão ou (0,-.07999999821186066,0) no ar. strangleTimer>=40 e %20==0 pede mobAttack float(max(4,.25*clamp(target.maxHealth,4,50))), intervalo solicitado 4..12.5. No trecho alcançado sem alvo vivo reseta estado; noGravity, fallDistance0 e timer++ no ramo ativo. Setter Code 61fda58a3729a0773b00cf8eb50ea3d97e66a86f77877a8a053804a784086569.

Não inferir dano final, consumo adicional, mana/XP, garantia de sucesso ou configuração implantada a partir do pedido ao host.

## Interoperabilidade e validação

Pendências materiais: Produtor positivo da constrição, targeting, liberação e persistência. Pontos observados pertencem à autoridade do provider/host, não constituem hooks homologados. NO_MUTATION, fail-closed, hook NOT_VERIFIED, QA NOT_TESTED. Identidade e corpo causal sustentam inclusão no recorte amplo, não nova magia estrita.

Evidência: CI [48105125568](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48105125568) SUCCESS, HEAD 8c1c5466aa5eefd5486d04886e886d84cf6ab5fa; artifact 16188131615 ZIP SHA-256 `8331ea89d9a61e354d173d3e6b4f9d6caedadd16d1f4344291cea8d1f4220823`, interoperability-followup.json SHA-256 `cde7fad4309ac412204decac9e9527695b46f5793930dda36deed018db2f3079`. Hashes recalculados; reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output, grupos open_contract_boundaries/open_contract_consumers.

### Complemento causal — interação, passividade e segmentos

`canAttack(LivingEntity)Z` Code `1d4fe6ebf428b171b38c355cc91f3153a28dad8052c9ac268968f087f27f34ad` @0–51: preserva resultado de Animal.canAttack, mas, se este for verdadeiro, passiveFor>0 e o alvo for Player, bloqueia salvo se getLastHurtByMob não nulo tiver o mesmo UUID do alvo. `mobInteract(Player,InteractionHand)InteractionResult` Code `5a27ab0721a63c2b3cf954fbdb3b9c5115cfc05de732b5f11cbc34935e4370c7` @0–45: se isFood, limpa target e define passiveFor=3600+nextInt(3600), antes de delegar ao host; não exige sucesso do retorno do host e não prova consumo. tick @4–21 decrementa passiveFor positivo; @55–113 progress de constrição avança/recua 1 até 5/0, distinto do timer de dano. `feed()V` Code `3d4d4f705df70fa79b88c4954a4f1d01819ce781cb1a6af1a6e4089ba98c173c`: solicita cura 10, incrementa feedings; múltiplos de 3 a partir de 3 com shedCooldown<=0 definem sheddingTime=500+nextInt(500). Produtor de feed ainda não demonstrado. tick @517–775: servidor, child ausente, cria sete EntityAnacondaPart, vincula pais/filhos por UUID, índice e tipo e solicita addFreshEntity ignorando seu retorno; @775–890 tenta reconstruir array a partir da cadeia existente. Não contar segmentos como raízes independentes. A origem positiva da constrição, roteamento de dano das partes e persistência permanecem lacunas N2.

Fonte do complemento: mesmo artifact 16188131615, grupos `additional_gameplay_candidates` ou `open_contract_boundaries`, ZIP e JSON SHA-256 conferidos novamente nesta sessão; nenhum novo certificado, nenhuma mutação runtime.
