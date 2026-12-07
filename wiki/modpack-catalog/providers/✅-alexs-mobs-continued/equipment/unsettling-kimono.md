# Unsettling Kimono

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:unsettling_kimono`.
- Registro binário: AMItemRegistry.<clinit> @2584–2595; factory $139.
- Classes/declaracões relevantes: Registro de item confirmado; predicados e consumidores ainda não isolados..

## Comportamento e escopo

Dossiê §6.4: pacificação de mobs específicos. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver espécies, condições e exceções; não presumir imunidade universal. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Supressão seletiva de novo alvo

Factory `$139` Code `2c4dea68ccaf61fc5d296a3f6a30b4d23b10c86446b115408ffa334b1c55b713`, equipamento chest. `ServerEvents.onLivingSetTargetEvent(LivingChangeTargetEvent)V` Code `9e49088cfc6e1a03008161ebd2a5bde352774dc5d483093c4f7dcb5b05b6095c` @75–145: Mob para o qual AMCompat.isUndead=true, tipo NÃO na tag AMTagRegistry.IGNORES_KIMONO; candidato ao novo alvo usa item UNSETTLING_KIMONO em CHEST e não é getLastHurtByMob do mob. Cancela evento e retorna. Não remove alvo existente de modo geral nem concede invulnerabilidade. Não há custo ou cooldown próprio nesse ramo. Restam implementação isUndead, conteúdo exato da tag, dispatch do evento, material/atributos.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.
