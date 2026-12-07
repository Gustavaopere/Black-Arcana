# Guster

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro entity: `alexsmobs:guster`.
- Registro binário: AMEntityRegistry.<clinit> @712–723.
- Classes/declaracões relevantes: EntityGuster 35ec958f86900ca2ea064850089e042654cc60260348421c7cb19387d2723b22; aiStep, spit, setLiftedEntity, getLiftedEntity, hurt, save/load.

## Comportamento e escopo

Dossiê §3: mecânica de tornado/levantamento. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver seleção, posição, duração, dano/lançamento, AI e persistência; separar projétil caso autônomo. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Controle de alvo e tiro observados

`EntityGuster.aiStep` Code `9c330e62348d20931af18f7adfa3e929534d8955e2532d736b13b081c2c2b941`: se ausência de liftedEntity, servidor e tickCount==15, consulta ItemEntity em AABB inflada 0.800000011920929, seleciona entre itens no solo pela distância; define ID e maxLiftTime=30+nextInt(30). Para alvo não nulo, se liftingTime>=0 incrementa t; fator k=clamp(1-KNOCKBACK_RESISTANCE,0,1) para LivingEntity, senão 1. Raio r=1+0.05*t (ItemEntity:0.2+0.025*t), ângulo a=-0.25*t. Escreve vx=k*(gusterX+r*sin(π+a)-targetX), vy=0.1*k, vz=k*(gusterZ+r*cos(a)-targetZ), hasImpulse=true. Quando t>maxLiftTime libera ID=0, t=-20 e sorteia 30–59. Sem alvo levantado e t<0 incrementa; senão pode capturar target se distância < bbWidth+1 e não Guster. Servidor shootingTicks>=0: quando zero dispara se alvo existe, Guster vivo e target diferente de liftedEntity (ou sem levantado), reinicia 40+nextInt(40); senão decrementa. Fora do chão, vy negativo do Guster é multiplicado por 0.6.

`spit` Code `192dae9f942c2eeddd22b9427107ad2eb14942041221cbefd32d77d55c3c2f5a`: cria EntitySandShot com referência Guster, vetor para targetY(1/3) acrescido de 0.35*horizontalDistance, shoot(speed=1, inaccuracy=10), variante herdada; spawn solicitado. `hurt` Code `ed6d46adb3669df8645fe451d576416ab916bbc4c3acd0ffeb7dc10401b95780`: invulnerable→false, dano com tag IS_PROJECTILE é transformado em (damage+1)/3 antes de Monster.hurt. Não equivale a redução constante de 66.7%. Falta consumidor SandShot, seleção de AI, atributos e persistência.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. PARTIAL / NO_MUTATION.

## Consumidor SandShot, owner e estado de levantamento (07/12/2026)

Reutiliza-se o SandShot SHA-256 `9bf13306f598dec90a048e94da41f2672671202c642f92d5809d4537d04e1245` já auditado para [Pocket Sand](../actions/pocket-sand.md), sem contar outra ficha de projétil nem transferir o efeito exclusivo do Player. Construtor `(Level,EntityGuster)V` Code `384176591613199ca2ce825d2cd0c9521ebbf43579352d1355f65cea64aa6165`: seta shooter @18, posiciona origem em (gx−r·sinθ, eyeY+0.20000000298023224, gz+r·cosθ), r=(bbWidth+1)×0.35 e θ=yBodyRot×0.017453292f. `setShooter` Code `d1f174d3ad7e08226eefa65b666122e644f53d02816ffb16c8a37709fbc39309` guarda UUID e networkId; `getSandShooter` Code `d16addda3a0e014b8c8b442a7f44f47f055aa162be065b9c313abf6fd44bda69` consulta UUID no ServerLevel, senão ID não zero em Level, ou null. `onEntityHit` Code `e0e7988a84e8c7dc356f791c5b70838bbbefcf12cea0f65f7664d02b161723e5`: se shooter LivingEntity, solicita 2.5 `mobProjectile(projectile,shooter)` de dano; só shooter Player e target LivingEntity recebem solicitação adicional de Blindness 100t amp0. Guster **não** passa o teste Player; não importar cegueira do Pocket Sand. `onHitBlock` Code `53c0a4ae824b5d0dd0e6f9027e7101dfa2595845f1e947b60a4edba5876b3393` descarta no servidor. NBT Owner/LeftOwner (save `273c4944653d39af7f4d6d211966203464c2069cc2ee5292fa5b07c7e3700faf`, load `7aab8b95456a39b1b6cb36e6f8678fd934321da5d9c8b053919965d97b29f5bb`); não afirmar persistência do networkId ou variante. Artifact 16003330039, CI [47685366215](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685366215) job 146195559160 SUCCESS, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa; old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6; ambos recalculados.

No Guster, `setLiftedEntity(I)V` Code `6873193dfa71d9cde1a8f61b9e256e277a24456156f9461c3f8922c7abee4401` grava Integer no SynchedEntityData LIFT_ENTITY; `getLiftedEntity()` Code `be5396f2b25631756f6ebd2dff013187f6806acb9d4cffb679f48cdad317b32e` só consulta Level.getEntity(ID) se hasLiftedEntity true, senão null. Fórmula anterior confirmada; k=clamp(1−attribute,0,1) convertido para float @369–387, raio/ângulo calculados em float. A seleção inicial de item do chão @59–119 substitui candidato quando distância nova é menor (sem assumir ordem de enumeração ou desempate). Permanecem gates de hasLiftedEntity, persistência do mob, doPush, registro de objetivos e atributos para o escopo amplo.

Evidência exata reutilizada: CI [47728885449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47728885449), job 146333409508 SUCCESS, artifact 16021416851, ZIP SHA-256 c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0, interoperability.json SHA-256 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b. Ambos recalculados nesta sessão. Publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Contrato parcial; NO_MUTATION.
