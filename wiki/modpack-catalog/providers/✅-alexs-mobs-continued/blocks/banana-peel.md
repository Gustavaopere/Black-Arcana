# Banana Peel

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro block: `alexsmobs:banana_peel`.
- Registro binário: AMBlockRegistry.<clinit> @35–45.
- Classes/declaracões relevantes: BlockBananaPeel 25e3446634451d56653b713283bdaf791d197e0662834cccf7af36660be68d59; entityInside(BlockState,Level,BlockPos,Entity)V.

## Comportamento e escopo

Armadilha ambiental descrita na disposição e no dossiê §7. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver entidade elegível, dano, impulso, consumo do bloco, lado e configuração. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contraprova de comportamento na versão 2.1.13

`BlockBananaPeel.entityInside(BlockState,Level,BlockPos,Entity)V` Code `149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d` contém apenas `return` @0. Portanto esse callback não aplica dano, impulso ou consumo diretamente; a descrição de armadilha do dossiê não comprova efeito nessa versão. Ainda é necessário verificar propriedades do bloco, outros métodos e eventos consumidores antes de excluir a mecânica ou certificar comportamento nulo. Não transportar comportamento de versões anteriores.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeções binárias, sem executar jogo. Estado permanece PARTIAL; `NO_MUTATION`.

### Propriedades e formas efetivas declaradas
Construtor Code `29554e89912a01972cd29ba46bb1cf6bcb48407dd2765bf45b490d76b2194171`: BushBlock, dynamicShape, WET_GRASS, noCollission, requiresCorrectToolForDrops, strength 0.2, friction 1. <clinit> Code `e33d53488ec3e4ee4d28fb319601c743e06c639a1d7c5d1987daa370d55e9edb`: SHAPE_COLLISON = box(0,0,0,16,9,16), SHAPE = box(2,0,2,14,4,14), em unidades de 1/16 bloco. getCollisionShape/getBlockSupportShape Code `0151ba884a38cf4796de33c8d723eb2166fedee9861e0901a317f97ee38e2639`; getShape/getVisualShape Code `507a68279f20243f902cd3520e9d0df0e1513ed2e8aa2db76ab4d31f99714dee`; offset XZ Code `86fdc7078cb24cd86e3bccbc67ea8644ccf0267cc4391469b87cefcab9e4ffb4`; mayPlaceOn chama canSupportRigidBlock (Code `dcb9adf3de10a1e1d99f3ff61de13295544f3ad76369750859e45a8a87df0858`). Loot do bloco declara 1 próprio bloco, recurso SHA `7c3a9026d50b6eb9ba71bbf93831e7f19072c334ca58e015f56271cde165ae19`. O callback vazio não comprova ausência de comportamento externo: verificar consumidores de BANANA_PEEL e aplicação das propriedades pelo host. Permanece PARTIAL.

**Evidência complementar SHA-exata:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`; ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Ambos conferidos novamente. Publisher 2.1.13; host NeoForge 21.1.250; análise estática, NO_MUTATION.
