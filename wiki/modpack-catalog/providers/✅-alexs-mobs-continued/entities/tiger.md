# Tiger

**Estado:** ⚠️ PARTIAL — raiz de combate independente (salto/agarramento), N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge, Java 21. Modlist #021 seleciona `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes; SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. A versão física histórica 2.3.0 é distinta; nenhuma equivalência pressuposta. Registry `alexsmobs:tiger`, AMEntityRegistry.<clinit> @1052–1063, bootstrap #255, Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`; EntityTiger SHA-256 `e4faf98897bf13f94b18e670354a03c275e2b9a303fb11920ed2d2c03ae4aa34`. Esta ficha cobre o ataque e a retenção do alvo, não uma duplicação de [Fear](../effects/fear.md) ou [Tiger's Blessing](../effects/tigers-blessing.md).

## Gatilhos, movimento e dano

EntityTiger$AIMelee.tick()V Code `efa88c4e9e54c2f2776adf8027996c581eece364eed1ef7d8f4968bd82de3a39`, class SHA-256 `9b2706fb7ed5333720db6392e00d989101dda72a7c2c2e49bdd91d199a251474`, 354/354 instruções. Decrementa jumpAttemptCooldown positivo; alvo não nulo e vivo. Distância>20 (se não ramo de retaliação próximo) desativa running e ativa stealth; distância<=20 ativa running e limpa stealth, Fear 100t amp0 por ID conforme ficha de efeito. @213–277 distância<12, NO_ANIMATION, onGround, cooldown==0 e !holding → ANIMATION_LEAP, cooldown70. @277–361 (cooldown>0 ou água/bubble), !holding, NO_ANIMATION e distância<4+largura do alvo → escolhe PAW_L/R com nextBoolean. @361–448 se distância<4+largura, PAW_L/R e animationTick==8, solicita mobAttack(self) 7+nextInt(5) (7–11), ignora retorno.

@448–746 LEAP: para navegação, orienta yaw por -degrees(atan2(dx,dz)), copia body yaw. animationTick de 5 a 10 inclusive e onGround: vetor horizontal V=(target.x-self.x,0,target.z-self.z); se |V|²>1e-7, normaliza e escala min(distância,15)*.20000000298023224; solicita delta (V.x,V.y+.30000001192092896+.10000000149011612*clamp(target.eyeY-self.y,0,2),V.z). Se distância<target.width+3 e animationTick>=15, solicita mobAttack(self) 2f, ignora resultado, limpa running/stealth, ativa holding. Não afirmar que hurt aceito seja requisito nem que haja dano único por salto. Fora do LEAP navega ao alvo speed .75 se stealth, senão 1.

## Retenção, autoria e lifecycle

EntityTiger.tick()V Code `1b84c3b46a3c8c1c1553574ce69a5426f78ac43d55c70b3cde64d500aceb4cac` @649–914: holding desativa sprint/running; servidor e alvo vivo/não nulo, pitch próprio0; r=1+.5*target.width, a=bodyYaw*.017453292f; solicita delta do alvo = (self.x+r*sin(π+a),self.y−.5,self.z+r*cos(a))−target.position e hasImpulse=true. holdTime%20==0 solicita mobAttack(self) 5+nextInt(2) (5–6), inclusive contador zero, ignora hurt. Distância>8 limpa holding e põe contador150. Ainda no ramo holding incrementa holdTime; novo valor>100 zera e limpa holding. Fora do ramo zera contador. @1093–1134 limpa target/lastHurtByMob se alvo tem efeito TigersBlessing. Não equiparar duração de animação a duração de retenção efetiva. AIMelee.stop limpa holding/stealth/running (evidência também em Fear). Dano final, velocidade efetiva e resistência de terceiros pertencem ao host.

## Interoperabilidade

Pontos observáveis: cooldown, gates de distância/animação, vetor e seleção de alvo, dano no tick da pata e da retenção, setter de holding. Faltam corpo de getVisibilityPercent (se stealth for retido como efeito), inicialização e NBT dos estados, limites exatos de animação e seleção de alvo da criatura. Sem consumo explícito de mana/XP nos corpos observados. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED; não repetir o Fear ou a retenção com um settlement externo. Não é nova magia estrita.

## Evidência e limites

[CI 47598868027](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598868027), artifact 15967068079: ZIP SHA-256 `e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532`; remaining.json SHA-256 `72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee`, grupo old (2.1.13). Identidade de registry: [CI 48415686014](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48415686014), artifact 16339699860, ZIP SHA-256 `a9b031469220e713f2dd68487f6f33bbf5db171f9021d0d56aa9f6e0943f5a5d`, JSON SHA-256 `431a5448e09d7b8636b4c47fc75b3252e728ac84d7f07da88931e5d9aa22eaa8`, registry_census. Hashes de ambos ZIPs e JSONs recalculados nesta sessão; reprodução no auditor `docs/qa/alexsmobs_230_differential.py` pelos modos históricos `--remaining-output` e `--interoperability-followup-output` nos HEADs das execuções citadas. Não atribuir aprovação a novo HEAD.
