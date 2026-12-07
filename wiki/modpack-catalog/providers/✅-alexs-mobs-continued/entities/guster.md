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
