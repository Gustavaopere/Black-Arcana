# Skreecher

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro entity: `alexsmobs:skreecher`.
- Registro binário: AMEntityRegistry.<clinit> @1800–1811.
- Classes/declaracões relevantes: EntitySkreecher bdad505f313db79ac91e8391de0fb49ca1624c3495970e1e65d8cf8661065a57; registerGoals, tick, hurt, angerAllNearbyWardens, getNearbyWardens, save/load.

## Comportamento e escopo

Dossiê §3: interação especial com Warden. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver gatilho, alcance, spawn versus alerta/anger, cooldown e persistência; não afirmar invocação automática. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Agressividade e invocação de Warden observadas

`getNearbyWardens` Code `7602c2ddd05fdd970903fb27f742347656d1b8385c916d7692f7947491a8d51b`: AABB de (x-35,y+(clinging?5:25),z-35) a (x+35,-64,z+35); consulta Warden. Não é raio esférico. `angerAllNearbyWardens` Code `1276c844695503e85534f68c0a45a30f83656372b7e4d2f04cbdad9b5c6d2c58`: para cada Warden com linha de visão para this, solicita increaseAngerAt(this,100,false); não afirmar que transfere aggro a jogador. `tick` Code `463dd70127ea64682d8cd24515b47ab03f64eaacf3e1b73f280fc0551dead354` @665–1159: clapping, alive, clingCooldown<=0, clapTick%8==0 emite som, ENTITY_ACTION e angerAllNearbyWardens; senão se %15==0 emite call. clapTick>=100, !hasAttemptedWardenSpawning e AMConfig.skreechersSummonWarden habilitado, marca tentativa antes dos demais gates, procura abaixo até face UP sturdy ou Y<=-64; servidor, Wardens próximos vazios e biome tag SKREECHERS_CAN_SPAWN_WARDENS, cria Warden em (x,groundY+1,z), finalizeSpawn(TRIGGERED), setAttackTarget(this), increaseAngerAt(this,79,false), addFreshEntity. Não garante spawn aceito e não repete indefinidamente a tentativa. `hurt` Code `51ef10c3315a6d52cab8110d56d77126909a8da1a659d2418201f07cb912462f`: antes de Monster.hurt desliga clinging/clapping, cooldown 200+nextInt(200). `FollowTargetGoal.tick` Code `198c2f7b3e96eb26853ddba994126326791f54466fe1509f2e35f65ca5f71523` @142–164 seta clapping quando distância<2.5 e clingCooldown==0. Restam config/tag exatas, consumidor de anger host, reset/estado e atributos/persistência.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. PARTIAL / NO_MUTATION.
