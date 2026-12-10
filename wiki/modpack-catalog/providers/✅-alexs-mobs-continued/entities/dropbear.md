# Dropbear

**Estado:** ⚠️ PARTIAL — raiz independente de mobilidade/combate, N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge, Java 21. Modlist #021 seleciona `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes; SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. A versão física histórica 2.3.0 é distinta; nenhuma equivalência pressuposta. Registry `alexsmobs:dropbear`, AMEntityRegistry.<clinit> @899–910, bootstrap #246, Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`; EntityDropBear SHA-256 `725670c1367601e2ce3db1c141d9eac76a7565bd52e41390fd2bb2dcb15ffba1`. Aderência ao teto e emboscada nativa; independente da aplicação de [Clinging](../effects/clinging.md).

## Ativação e parâmetros

EntityDropBear.tick()V Code `045fd9909845e6f4eafc47f87ec882fce9cbaf2b497dd5bf70d5bbffc7d0df3d`, 410/410 instruções: atualiza animações após Monster.tick e progresso de inversão até 5 ou decréscimo até 0. Servidor @74–863: lê estado acima e abaixo, testa faces firmes DOWN e UP, consulta MOTION_BLOCKING. @444–524: se alvo nulo ou morto, nextInt(300)==0, onGround, não invertido, self.y+2<altura e NO_ANIMATION, solicita ANIMATION_JUMPUP. @525–614: jumpingUp é limpo se self.y>altura; quando onGround, JUMPUP e animationTick>10, ou jumpingUp e NO_ANIMATION, soma 2 ao deltaY e grava jumpingUp=true.

@614–829 invertido: limpa jumpingUp, noGravity=!onGround, multiplica delta X/Z por .9100000262260437. Sem colisão vertical, onGround OU face abaixo firme OU upwardsFallingTicks>5 limpa inversão e contador; caso contrário, face acima não firme incrementa contador e soma .20000000298023224 ao deltaY. Colisão vertical zera contador; colisão horizontal também zera e soma -.30000001192092896 ao deltaY. Se isInWall e bloco abaixo vazio, solicita setPos(y-1). Fora do ramo invertido limpa noGravity e, se face acima firme, seta inversão. @829–863 seleciona navegação normal/invertida conforme estado, sem presumir corpo de switchNavigator.

EntityDropBear$AIDropMelee.tick()V Code `d7f7905392ee3f522e2d480ca47a6b99b079b75e2b81ba8d9e88918294d95e82`, class SHA-256 `fa2bfefcdddc1d1d833eced10696a7623da087117467ca2cdaea402d617d18e6`: target não nulo; quando invertido computa distância horizontal quadrática, BlockPos com coordenadas X/Z do alvo truncadas e Y=int(self.y−3−nextInt(3)), consulta getLowestPos e MoveControl para centro X/Z da posição retornada, Y da posição original, speed1.1; dist² horizontal<2.5 limpa inversão. Não é teleporte nem dano de queda comprovado. Se não invertido e onGround navega ao alvo speed1.2. Distância 3D<3 pede AMCompat.doHurtTarget, ignora boolean.

## Efeitos, targeting e fronteiras

tick @157–442: alvo não nulo, distância < (largura alvo+largura própria+1), LOS, animação/tick específicos. Tick de animação 6 ou 9 conforme ramo; solicita knockback .5, direção por yaw (normal, +90 ou −90 graus) e dano mobAttack(self) pelo ATTACK_DAMAGE **base**, não atributo efetivo; descarta retorno de hurt. Custos de mana/XP não aparecem nestes corpos; sem afirmar ausência global. Identidade de dano da queda, gates de seleção do goal, início da animação por doHurtTarget, getLowestPos, persistência da inversão, atributos e consumidor de colisão/queda precisam de corpo material. A criatura nativa, não o jogador, é autoridade da ação. Não criar segunda queda, teleporte ou ataque. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED; nenhuma nova magia estrita.

## Evidência e limites

[CI 47598868027](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598868027), artifact 15967068079: ZIP SHA-256 `e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532`; remaining.json SHA-256 `72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee`, grupo old (2.1.13). Identidade de registry: [CI 48415686014](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48415686014), artifact 16339699860, ZIP SHA-256 `a9b031469220e713f2dd68487f6f33bbf5db171f9021d0d56aa9f6e0943f5a5d`, JSON SHA-256 `431a5448e09d7b8636b4c47fc75b3252e728ac84d7f07da88931e5d9aa22eaa8`, registry_census. Hashes de ambos ZIPs e JSONs recalculados nesta sessão; reprodução no auditor `docs/qa/alexsmobs_230_differential.py` pelos modos históricos `--remaining-output` e `--interoperability-followup-output` nos HEADs das execuções citadas. Não atribuir aprovação a novo HEAD.
