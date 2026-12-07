# Mimic Octopus

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro entity: `alexsmobs:mimic_octopus`.
- Registro binário: AMEntityRegistry.<clinit> @1171–1182.
- Classes/declaracões relevantes: EntityMimicOctopus 78d5572450364a94c8bbc2b45ad5386b1ebe0b11881d7e94aa90463a60fc15df; mobInteract, tick, mimicEnvironment, isActiveCamo, setUpgraded, travel.

## Comportamento e escopo

Dossiê §3: camuflagem, imitação de formas/ataques. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver state machine, formas, ativação, cooldown e dano; subdividir apenas se raízes independentes forem comprovadas. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Camuflagem e interação observadas

`isActiveCamo` Code `28370f102142147b392add6c0df098437aebec7f9f87be94f6c50f34078661b0`: state OVERLAY e mimickedBlock não nulo. `mimicEnvironment` Code `d0e2f0c873908ca5333fb02a781bd77b082fdf31c3805fc34f650bd6051dba1c`: se !stopChange, obtém getPositionDown; se bloco não vazio, seta OVERLAY e BlockState observado; stopMimicCooldown=nextInt(2200), mesmo sem bloco. Não confundir camuflagem visual com invisibilidade ou invulnerabilidade.

`mobInteract` Code `b58b5db7ba101cfcac0cb54ae391867e43d7d04b73da2147e392689a4969a859`: ramos por getStateForItem e tags MIMIC_OCTOPUS_TOGGLES_MIMIC (toggle stopChange), MIMIC_OCTOPUS_TAMEABLES (inclui cura de 5 no ramo domesticado/ferido), MIMIC_OCTOPUS_MOISTURIZES (se moisturization<24000, valor 48000), MIMIC_OCTOPUS_ATTACK_FOODS (ramo domesticado ainda não upgraded: sucesso de upgrade depende do contador/alimentação e chance; seta MIMICUBE, upgraded=true, stopChange=false e limpa bloco). Ramo de comando exige domesticação e isOwnedBy; ciclo de três comandos 0–2 e sentar conforme comando 2. Não atribuir todos os ramos a isOwnedBy: testar os gates individualmente. Restam mapa de itens/formas, consumo e probabilidades por ramo, consumidores de AI/laser/explosão, visibilidade e persistência; não certificar mecânicas ofensivas apenas pelo nome do estado.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. PARTIAL / NO_MUTATION.
