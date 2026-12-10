# Cachalot Whale

**Estado:** ⚠️ PARTIAL — raiz independente de ecolocalização/carga, N2 não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13; Minecraft 1.21.1 NeoForge, Java 21. Modlist #021: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Registry `alexsmobs:cachalot_whale`, AMEntityRegistry.<clinit> @950–961 bootstrap #249 Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. EntityCachalotWhale class SHA-256 `49647d40cc9b3de353b38561997f1a3b3573522c3ac4d16500bcbeec68c12354`. Não confundir com o uso do [Echolocator](../actions/echolocator.md), nem contar o projétil ou a captura de [Giant Squid](giant-squid.md) como magia adicional. A prova se ancora no publisher 2.1.13, não na divergência física histórica 2.3.0.

## Ativação, parâmetros e targeting

EntityCachalotWhale.aiStep()V Code `24388cd07de0343fc544fc5e113191237cad07592bfeda29b03f2d33c8d763a3`, 1774 instruções retidas. @1668–3389 ramo servidor: alvo nulo ou morto limpa grabbing/charging, caughtSquidId=-1 e whaleSpeedMod=0 se dormindo, senão1. Alvo vivo, !beached, !sleeping, rewardPlayer==null permite processamento. Ramo de captura já ativa é distinto do de aproximação.

@2176–2561: waitForEchoFlag = lastHurtByMob nulo ou não é o alvo; limpa flag se alvo Player ou não em água/bubble. Se espera eco e !receivedEcho, desativa charging, whaleSpeedMod=.25f. echoTimer%10==0 instancia EntityCachalotEcho(Level,self), a cada 40 no mesmo ramo som CACHALOT_WHALE_CLICK e evento ENTITY_ACTION. Origem relativa à headPart: w=.5*headPart.width, a=bodyYaw*.017453292f, offsets X=w*(1+.13*r1)*sin(π+a)+(r2-.5)+2*selfDelta.x, Z=w*(1+.13*r3)*cos(a)+(r4-.5)+2*selfDelta.z, sorteios independentes, Y=headPart.y+.5*headPart.height. Pede shoot(target.x-origin.x,target.getY(.1)-origin.y,target.z-origin.z,1,0), addFreshEntity bool ignorado. Incrementa echoTimer no ramo de espera. Nenhum dano/efeito de retorno comprovado apenas pelo produtor; o consumidor do eco e recepção ainda exigem prova.

@2575–2954: se não espera ou recebeu eco, calcula orientação ao alvo, pitch muda por clamp da diferença ±2°, yaw idem somente se dist² horizontal>=4. ChargeCooldown<=0 e diferença absoluta dos dois ângulos separadamente wrapDegrees <4° inicia charging e whaleSpeedMod1.2f. Dist² horizontal<4 restaura yaw anterior e delta X/Z*.8. Senão ambos na água, vetor ao alvo com |V|²>1e-7 → normaliza, escala .5*.8, soma ao delta; pede MoveControl ao alvo speed1.

## Efeitos, custos e autoria

@2955–3161: charging, distância 3D<largura própria e chargeProgress>4 → se alvo GiantSquid e baleia adulta, setGrabbing(true), lado aleatório; senão solicita mobAttack(self) pelo ATTACK_DAMAGE efetivo (retorno descartado). Desativa charging. Se alvo sobre Boat, solicita 3 drops de planks do tipo do barco e 2 sticks, removeVehicle no alvo, pede Boat.hurt(mobAttack(self),1000f), descarta retorno e solicita remove(DISCARDED), independentemente da aceitação de dano. Define chargeCooldown=30 para Player ou 100 caso contrário; @3245–3262 decrementa positivo no mesmo ramo servidor. Não inferir dano efetivo, quantidade final de drops, autorização externa para quebrar veículo, ou transação atômica. Sem mana/XP/item de ativação lidos nos corpos descritos. A captura da lula tem settlement documentado parcialmente em sua ficha; não reproduzir os efeitos nativos por hook externo.

## Interoperabilidade e limites

Pontos observáveis: seleção de target, waitForEchoFlag, receivedEcho, echoTimer, cooldown, chargeProgress, vetor de aproximação, dano de contato e saída de veículo. Pendências: produtores/consumidores de eco (EntityCachalotEcho.tick/onEntityHit/recieveEcho), reset dos estados, targeting efetivo, NBT, atributos, captura/lançamento e autorização nativa do dano multipart. NÃO VERIFICADO onde faltam corpos; sem promover N2. Provider/host permanecem autoridade; NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

## Evidência

[CI 48409106349](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48409106349) SUCCESS no HEAD `4ad7e08a1b6bf29350e4fea4a692f8f356f10c93`; artifact 16338027106 ZIP SHA-256 `b5c975ee664f38e74a645743f47f765a2fa726d2af889455d889c930acb311c7`, interoperability-followup.json SHA-256 `672a456968c7d598582989a8673ab328abe46b9c52dfacc8e3f1588688e6e226`, grupo entity_contract_producers. Registry: artifact 16339699860, ZIP `a9b031469220e713f2dd68487f6f33bbf5db171f9021d0d56aa9f6e0943f5a5d`, JSON `431a5448e09d7b8636b4c47fc75b3252e728ac84d7f07da88931e5d9aa22eaa8`, CI [48415686014](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48415686014), registry_census. Ambos ZIPs/JSONs rehash conferidos; reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD das runs citadas.
