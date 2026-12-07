# Rocky Roller

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro entity: `alexsmobs:rocky_roller`.
- Registro binário: AMEntityRegistry.<clinit> @1392–1403.
- Classes/declaracões relevantes: EntityRockyRoller 37a85e81c1856978dda0f673f981c68b2c8d85baaad3655b81ac0de84e6dde84; handleRoll()V, launch(Entity,Z)V, tick()V.

## Comportamento e escopo

Dossiê §3: rolamento ofensivo, distinto do efeito Earthquake (câmera). A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver isTarget/isMoving, AI de ativação, limites e custos. Prova parcial já retida: tick do servidor testa alvo vivo e distância² <400; AABB.inflate(0.3000000119), dano mobAttack (isTarget?5:2)+nextFloat()*2, launch independente do retorno de hurt. handleRoll incrementa contador, impulso inicial horizontal .2 filhote/.35 adulto, vertical .27; cooldown de fim 10+nextInt(10). Evidência remaining.json do lote anterior. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Estado de rolagem observado

`rollFor(I)V` Code `c7e27205be790c700edaf7802fd0f8ed2bf8c4680528200a3fe5192833db56df`: somente rollCooldown==0, maxRollTime=argumento, earthquakeCooldown=0, setRolling(true). `isMoving` Code `16b9b63b9cafb041d3bca7aa4e5150f1c34907ed086c9914857645520ddc12f1`: deltaMovement.lengthSqr()>0.02. `isTarget` Code `59192601afe3200d9acc4a5f3b5d2062bfe9ae9b50b79d808e8df6f15043d6f`: target não nulo e identidade igual à entidade. Não transferir a duração e dano do Rock Shell Chestplate ao mob. Restam análise do consumidor handleRoll/tick/earthquake e launch, gates de colisão, imunidades, AI e lifecycle; foram selecionados para coleta focal, sem inventar números de dano.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. PARTIAL / NO_MUTATION.
