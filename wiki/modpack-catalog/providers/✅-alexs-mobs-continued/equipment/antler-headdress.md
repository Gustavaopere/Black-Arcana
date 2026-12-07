# Antler Headdress

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:moose_headgear`.
- Registro binário: AMItemRegistry.<clinit> @1128–1139; factory $35.
- Classes/declaracões relevantes: Registro de item confirmado; ItemModArmor candidato, consumidor ainda não isolado..

## Comportamento e escopo

Dossiê §6.4: knockback em ataque. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Localizar evento produtor e fórmula/condições, sem presumir bônus de atributo. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Consumidor de ataque no binário

Factory `$35` Code `5918dcbc230c6b5310a434d734552df6684554ec1386ffeeb762be76185c09b3`, ItemModArmor MOOSE no slot HEAD. `ServerEvents.onPlayerAttackEntityEvent(AttackEntityEvent)V` Code `d3b868fe9f3e5dfc8facd0da51c849382ec6ec0e8f69dac545851acc48a21dc0` @0–75 exige alvo LivingEntity, item exato MOOSE_HEADGEAR equipado em HEAD do Player atacante. Solicita AMCompat.knockback(alvo, 1.0, sin(yaw*0.017453292f), -cos(yaw*0.017453292f)). Nenhum custo ou cooldown próprio nessa janela, e não exige sucesso de dano por hurt nesse ramo; não confundir o evento de tentativa com ataque confirmado. Restam helper, dispatch host, material/atributos e aquisição.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.
