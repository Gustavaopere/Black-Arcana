# Cave Centipede Leggings

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:centipede_leggings`.
- Registro binário: AMItemRegistry.<clinit> @1086–1097; factory $32.
- Classes/declaracões relevantes: Registro de item confirmado; classe da factory e consumidor ainda não projetados..

## Comportamento e escopo

Dossiê §6.4: escalada de paredes. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver verificação de equipamento, movimento, colisão, estados e lado. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.


## Complemento SHA-exato — consumidor de equipamento

Reutilização de old-consumers.json (artifact 16003330039, CI 47685366215/job 146195559160 SUCCESS, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, JSON SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, recalculados), publisher 2.1.13. ServerEvents class SHA-256 4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634, onLivingUpdate(Lnet/minecraft/world/entity/LivingEntity;)V, 446/446 instruções retidas, instruction_sha256 5a182fbd1dbc07d760785969e0a7aede7b8777cb475bc62429e8f009c2ab63fd (digest da projeção de instruções, não Code cru). Reproduzir --old-consumer-output.

onLivingUpdate @505–621, portador LivingEntity com item exato CENTIPEDE_LEGGINGS no slot LEGS, horizontalCollision=true, !isInWater(). Zera fallDistance; lê v atual; vy=0.1d salvo shift ou (bloco de apoio NÃO scaffolding E isSuppressingSlidingDownLadder()), quando vy=0. Escreve vx=clamp(vx,−0.15000000596046448,0.15000000596046448), vz idem e vy calculado. Sem leitura de nível de encantamento, sem alteração de alvo externo, sem dano ou débito próprio nessa janela; frequência depende do despacho de onLivingUpdate. Não há guarda de lado nessa janela; não presumir chamada exclusiva de servidor. Registry bootstrap127 liga lambda$static$32()Item; receita data/alexsmobs/recipe/centipede_leggings.json SHA-256 85b627bffb19162df7e34db56d351ecc51111c662b3789ee616a84dd00804dec (conteúdo ainda não obtido). Pendências: factory e comportamento de armadura material/atributos e despacho efetivo do callback. Escalada special já comprovada; manter PARTIAL até delimitar restantes relevantes.

Sem novo certificado neste complemento. NO_MUTATION.

### Vínculo da factory

AMItemRegistry `$32` Code `8953050e66cc95315842c71cc96f41c1f66781fbf5da8f46e9171cafcab8327a` instancia ItemModArmor com material CENTIPEDE e tipo LEGGINGS. Vincula o equipamento do consumidor de escalada já registrado ao material nativo. Restam material/atributos e dispatch host; não presumir dano ou velocidade a partir de nome.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.
