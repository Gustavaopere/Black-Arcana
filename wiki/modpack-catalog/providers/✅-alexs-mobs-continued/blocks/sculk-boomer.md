# Sculk Boomer

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro block: `alexsmobs:sculk_boomer`.
- Registro binário: AMBlockRegistry.<clinit> @339–350.
- Classes/declaracões relevantes: BlockSculkBoomer b69fd94c2937fecd5e1820680be113ea3c84045a8a2571253b678c9dd684a785; neighborChanged, getListener; TileEntitySculkBoomer 6b03e9532e8072f90d1553f62637bf2997955c7e6a27a13d95d0742df619ba1a; handleGameEvent, getListenerRadius, isOccluded, commonTick.

## Comportamento e escopo

Dossiê §7: armadilha de vibração com dano. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver eventos, raio, oclusão, cooldown, dano, filtro e persistência. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato observado — evento e onda de dano

TileEntitySculkBoomer construtor inicializa screamTime=0 e BlockPositionSource próprio (Code `e8631112bbea22a5f2a6b26ef07341637de353a07e22940c71e11f157b6b19ce`). BlockSculkBoomer.getListener retorna tile da classe esperada ou null; getTicker Code `cc500ffb0fab01b21d0d2643f6b89fa2ab6b0840af271056573ff03dcb0319a0`, bootstrap #0 vincula commonTick via createTickerHelper com AMTileEntityRegistry.SCULK_BOOMER. Não assume que tick() vazio é o consumidor: o callback real é estático commonTick. `getListenerRadius` retorna 8. `handleGameEvent` Code `fd59db1e797811392897e69bcb62779c6e8d586886ffdf21b5505cc1dd177a21`: exige SCULK_SENSOR_TENDRILS_CLICKING e caminho não ocluído; envia partícula com floor(distância), se screamTime==0 define -20; retorna false inclusive quando aceita e altera estado. `updateState` Code `80f5b50e14c55e3b20523366021a198a048bccfc57983bddc85bed5571d833fc` copia hasNeighborSignal para POWERED e notifica vizinho abaixo.

`commonTick` Code `6941e4070e2d7ea741b5609f6b71579e1530ab282a0e8f6641067758574b6244`: block esperado, tile !removed, screamTime<0 e !POWERED. Abre OPEN, incrementa contador; quando >=0, redefine 100 e fecha. Define p=1-screamTime/(-20.0f) após incremento/reset. AABB (x-4,y-0.25,z-4) a (x+4,y+0.25,z+4); consulta LivingEntity. Distância d=0.5+horizontalDistance(entity.position - centro AABB); aceita estritamente 3.5*p < d < 4*p, sem oclusão. Para cada candidato solicita hurt(magic,6+target.random.nextInt(3)) (6–8), descarta retorno e solicita AMCompat.knockback(target,0.4000000059604645,centerX-targetX,centerZ-targetZ) independentemente do retorno hurt. Não há atribuição explícita de caster/owner nem deduplicação por UUID no corpo. No fim reduz screamTime positivo por 1 (inclusive tick em que resetou 100). Se POWERED e contador negativo, não avança pela onda; não confundir redstone com gatilho. Não afirmar autoridade exclusiva de dano no servidor: commonTick não mostra guarda de lado própria.

`isOccluded` Code `0da3960115b615470259c3d0c04e61a6abb767efffe97252c5b513d22fc0e114`: arredonda ambos endpoints ao centro de bloco, testa 6 offsets direcionais ~1e-5 da origem via ClipBlockStateContext; true somente se todos retornarem BLOCK. Predicado lambda Code `f504c65d7b74becfaa0581881a2ef8e4ed6b48f35ff600ab1aa17a335be33ccf` testa tag OCCLUDES_VIBRATION_SIGNALS. NBT ScreamCooldown persiste inteiro screamTime (save Code `c1166edaddc096a8a1cf294e5d8b005b7cc935e96d32232abcbd0b86728d1350`; load `2ea65dca51a27283413918cb654eab9f6781c1c8082dba74d600b17cf4b9a94a`). Restam factory de bloco/tile, AMCompat.knockback e fronteira host de execução por lado/registro de listener e dano.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeção binária sem execução de jogo; estado PARTIAL, NO_MUTATION.

### Construção da block entity, impulso e custo de aquisição
BlockSculkBoomer.newBlockEntity Code `8ce3fcb5d142e7cd0ec5fed28fc6916d3e6e3c487b7cc67f1081de73e14d89bf` instancia TileEntitySculkBoomer(BlockPos,BlockState) diretamente. AMCompat.knockback(LivingEntity,DDD)V Code `7b8dd6676afa9a727331adcd560e768b2fb3ec27f61ea4a417653a3e7cb594c4` delega os três doubles sem transformar para LivingEntity.knockback. Logo magnitude solicitada 0.4 e vetores relativos são comprovados, mas deslocamento efetivo depende do host. Receita stock 3 sculk, 3 skreecher soul, 3 bone blocks, SHA `23e9bd1ee0015227ce145de4cb0aa7f326d215c3f0f01e6ae35e8fee38ad8285`. Não há custo de item por evento no corpo commonTick. Restam registro do listener/ticker, lado efetivo e limites do host. PARTIAL.

**Evidência complementar SHA-exata:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`; ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Ambos conferidos novamente. Publisher 2.1.13; host NeoForge 21.1.250; análise estática, NO_MUTATION.
