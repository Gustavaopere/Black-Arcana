# Froststalker Helmet

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:froststalker_helmet`.
- Registro binário: AMItemRegistry.<clinit> @2010–2021; factory $98.
- Classes/declaracões relevantes: Registro de item confirmado; consumidores de pacificação ainda não isolados..

## Comportamento e escopo

Dossiê §6.4: pacificação relacionada a Froststalker. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver predicado de alvo, exceções e entidade elegível. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Predicados de liderança e targeting

Factory `$98` Code `c015fc5ac3569d5ce10194d9f0231bf574405077566f6cc9477b263183179b73` vincula o equipamento ao tipo HELMET. `EntityFroststalker.isValidLeader(LivingEntity)Z` Code `57182c3f66dd7f9a703dd174c4f2e4022b39869d7e0de4ddd9c4c39d7dfbd44b`: Player é recusado se lastHurtByMob não nulo e igual ao candidato; caso contrário testa item FROSTSTALKER_HELMET no HEAD. Não Player aceita apenas EntityFroststalker viva. `lambda$registerGoals$1` Code `c5b1269d806962759b073d0ecdf34c97676348e9c988e78b0ad351e7e1ece104` retorna !helmet no HEAD; `lambda$static$0(Player)` Code `02255b618ba07a5ee4e0e9eb070a9637b15b47ebcffbc30dce844a7680a0f7ef` retorna helmet. Não afirmar imunidade universal a ataque: faltam consumidores efetivos de ambos predicados/AI de liderança, material e condições de despachar targeting.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.
