# Skelewag Sword

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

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

## Fechamento N2 — guarda nativa e fronteira host SHA-exata

Os estados PARTIAL anteriores são históricos para este escopo; não promovem hook, QA ou universo integral.

- **identity:** alexsmobs:skelewag_sword; AMItemRegistry.<clinit> @2472–2483, factory $131 Code 7c13ca6c00a82ff417a8617aa001ee6a93e545c54a5720e6cbae265ab7f6738e, stack 1, durabilidade declarada 430; ItemSkelewagSword class c78f1013d394b9fd17ea6983622cdcbc9ffbd67392f630c068cef4d76bded56d.
- **behavior:** use Code 1a4ef66b2c589188e6f892d67beaa5a1df251816c49a36bcd8b4e5340fd329d2 inicia uso da mão; AMCompat.consume Code 73261c0a55f17488b13b7204ba8408891601c27aff99c6f60d83cbf1a32e2db6 retorna InteractionResultHolder.consume(stack), sem shrink. canPerformAction Code ead7782ef1323d972a31e28f7095e03861bed3f50d0523a207fa87082e53820e consulta DEFAULT_SHIELD_ACTIONS; ItemAbilities.<clinit> Code c5bbbeb23e883a2dc65195417b9f266a02b429697354d7b62f0eb98399dc6b9d @361–374 cria conjunto com SHIELD_BLOCK. Host LivingEntity.isBlocking Code 4d35d520b157e6f6acf2b903d2629e426823a5f36ecae253ddf82f6c23d69c5f exige usingItem, stack não vazio, SHIELD_BLOCK e tempo de uso >=5.
- **parameters:** Construtor Code b70d080865bdd5e6ca56133bdeea1ade1e91bda23ec76c9a8b0402c57f600a20: Tiers.IRON, MAINHAND ATTACK_DAMAGE +3.5 ADD_VALUE, ATTACK_SPEED +0; getDamage Code 9588e36d7ea4b20cba56a8bca8162a91810a2ef4a178328a43819a81b1c6d00f retorna 3.5. Duração 72000t Code dae94b846b60630e45c30a67c97370c77d75128370d3a2c31be77b69987fcba9; overload host delega ao anterior (2b13510f22415c2e78658bbc647e5589c8e36464b3b9a5f61e18f696b4901a8d). Sem afirmar dano/taxa final ou dano bloqueado constante.
- **targeting:** Host LivingEntity.isDamageSourceBlocked Code 1836af66f93e7b5ce6bf14dcfeb360fca503fc2810d6670bf28d651bf67d6271: recusa BYPASSES_SHIELD, flecha direta com pierce>0, isBlocking false ou source position nula. Normaliza vetor horizontal da origem até defensor; aceita dot com vetor de visão horizontal <0, isto é, frente do defensor, sem aceitar a lateral exata. É predicado de bloqueio do host; aplicação final do dano depende do pipeline e de eventos. Sem caster remoto/AOE ou alvo próprio.
- **costs:** Player.hurtCurrentlyUsedShield Code 524e6f64b803317dea5c55ce9b2fb5b4e9413ca123460e0bc3a2da2639e42ed2: SHIELD_BLOCK, estatística servidor, se valor recebido >=3 solicita 1+floor(valor) de desgaste em ServerLevel se !hasInfiniteMaterials. Stack vazio leva a slot vazio e som de quebra. LivingEntity.hurtCurrentlyUsedShield é no-op (149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d); distinguir Player. Reparo Items.BONE Code 216426b1c97be78be8b78144c2b700403577e34f37ae272aafff4c6b25fa9c2d, tag SHA e9f24888ef7904032f868e9f3d86dfb09cdeb37b09b7473291fbb9411c3182c8. Sem mana, cooldown ou consumo próprio no uso. Loot stock existe como recurso publisher SHA 0242b4c67f5a5b4be2886c359c1f8298a0de604b45e007587ebc3dc9126633c9; source posterior blob 400ea6634217c2ccd9d40324ae6b148852f88f51 diverge (SHA ee9e9abf0518c8b8b74b54f0d2f528b582a935bebe22bf6a14aeae9a65a98aad), não transferir probabilidades. Aquisição quantitativa não é parte da ação de guarda.
- **integration:** Contrato N2 delimitado à ação de guarda e parâmetros nativos. Estado useItem/useItemRemaining e mão pertencem ao host; não é buff persistente. Pontos observáveis: canPerformAction, duração, predicado geométrico, custo solicitado e modificadores. Não duplicar bloqueio, desgaste ou ataque; aceitação efetiva, alterações de datapack/eventos e testes físicos separados. NO_MUTATION, hook/dispatch NOT_VERIFIED, QA NOT_TESTED.
- **validation:** CI 47728885449 job 146333409508 SUCCESS artifact 16021416851 interoperability.json SHA 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b ZIP c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0; CI 47890804971 jobs 146880210628/146880211227 SUCCESS artifact 16091644451 JSON dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7 ZIP 3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26; host artifact 16090294334 JSON 5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0 ZIP b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745. Hashes recalculados; host 21.1.250. Reproduzir workflow alexsmobs-230-differential com --interoperability-followup-output e --host-followup-output. Artefato publisher 2.1.13; não afirmar identidade física atual.
