# Skelewag Sword

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:skelewag_sword`.
- Registro binário: AMItemRegistry.<clinit> @2472–2483; factory $131.
- Classes/declaracões relevantes: ItemSkelewagSword c78f1013d394b9fd17ea6983622cdcbc9ffbd67392f630c068cef4d76bded56d; canPerformAction, getUseAnimation, getUseDuration, use, getDamage.

## Comportamento e escopo

Comportamento especial de guarda/arma, registrado na disposição de interações. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver ação de guarda efetiva, valores de dano, duração, desgaste e callbacks host. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato observado no binário — guarda

Factory `$131` Code `7c13ca6c00a82ff417a8617aa001ee6a93e545c54a5720e6cbae265ab7f6738e`: stack 1, durabilidade declarada 430. Construtor Code `b70d080865bdd5e6ca56133bdeea1ade1e91bda23ec76c9a8b0402c57f600a20`: SwordItem/Tiers.IRON; modificadores MAINHAND ATTACK_DAMAGE +3.5 ADD_VALUE e ATTACK_SPEED +0, IDs base de AMCompat. Não são dano final de golpe nem taxa de ataque final. `use` Code `1a4ef66b2c589188e6f892d67beaa5a1df251816c49a36bcd8b4e5340fd329d2`: Player.startUsingItem(hand), AMCompat.consume(stack) como retorno de interação, sem remoção direta do item nesse método. `UseAnim.BLOCK`; duração 72000 ticks (Code `dae94b846b60630e45c30a67c97370c77d75128370d3a2c31be77b69987fcba9`); `canPerformAction` verifica DEFAULT_SHIELD_ACTIONS. Reparo: Items.BONE (Code `216426b1c97be78be8b78144c2b700403577e34f37ae272aafff4c6b25fa9c2d`). Restam consumidor da guarda/ângulo/dano, desgaste e condições efetivas do host.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeções binárias, sem executar jogo. Estado permanece PARTIAL; `NO_MUTATION`.
