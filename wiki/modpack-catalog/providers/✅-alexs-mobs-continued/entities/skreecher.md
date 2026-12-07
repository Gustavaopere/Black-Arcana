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

## Tag de bioma e configuração declarada (07/12/2026)

Recurso publisher `data/alexsmobs/tags/worldgen/biome/skreechers_can_spawn_wardens.json` SHA-256 `58228856a48bf86c9f2bb700d4baf794f02e77a8819f7bf2daa476af259bbcf3`; source `tags/worldgen/biome/skreechers_can_spawn_wardens.json`, blob `46a0429eead8827f3a1a188c8af05ed9c20ba84b`, 67 bytes, LF sem newline terminal. Conteúdo `replace=false`, membro único `minecraft:deep_dark`. Correspondência individual do recurso (não do código-fonte integral): origem oficial [Codx-org/AlexsMobsContinued@e0dda181](https://github.com/Codx-org/AlexsMobsContinued/tree/e0dda181b999b3df09c4a4f7fd41e55f1b621ed8/src/main/resources/data/alexsmobs), conteúdo UTF-8 recuperado pelo blob e SHA-256 recalculado igual ao `resource_hashes` do publisher 2.1.13 em residual.json (artifact 16015359633, CI 47713944491, ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61; JSON SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd). Caminhos legados source `tags/items` e `tags/entity_types` correspondem aos recursos publisher `tags/item` e `tags/entity_type` somente quando o conteúdo SHA-256 coincide. Config/datapack efetivo não inferido.

`CommonConfig.<init>(CodxSettings$Builder)V` Code `d755b2b14f83001d4d4dd78fb8f9a313898d8915daaa1e568a42e530846e4cf8` @1168–1179 chama buildBoolean com chave skreechersSummonWarden, grupo `all`, default true. Artifact 16003330039, CI [47685366215](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685366215) job 146195559160 SUCCESS, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa; old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6; ambos recalculados. Default não equivale à config implantada, e o tag pode ser modificado por datapack. A tentativa do Skreecher continua condicionada ao gate nativo, ausência de Warden na busca, chão e servidor, conforme ficha. Restam lifecycle/reset e consumidor host de anger; não declarar summon garantido.

Evidência exata reutilizada: CI [47728885449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47728885449), job 146333409508 SUCCESS, artifact 16021416851, ZIP SHA-256 c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0, interoperability.json SHA-256 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b. Ambos recalculados nesta sessão. Publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Contrato parcial; NO_MUTATION.
