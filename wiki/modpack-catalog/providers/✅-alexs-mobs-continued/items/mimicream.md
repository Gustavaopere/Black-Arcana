# Mimicream

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:mimicream`.
- Registro binário: AMItemRegistry.<clinit> @1170–1181; factory $38.
- Classes/declaracões relevantes: Registro de item confirmado; receita e serializer ainda não projetados..

## Comportamento e escopo

Dossiê §3/config: uso especial de duplicação de item. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver recipe, matching, blacklist, quantidade, componentes copiados, custo/estado de dano e autoridade. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato observado no binário — receita especial

Recurso `data/alexsmobs/recipe/mimicream_repair_recipe.json`, type `alexsmobs:mimicream_repair`, SHA-256 `5d51fa10069cac4f44653ca99fead59fce34a1d82a5ade461a727200b7660137`. Classe RecipeMimicreamRepair SHA-256 `6715a26f6a2c568e59c9535ea2622dd6180a96c47596cd92fdd2113efed5c3aa`. `matches` Code `f33bbe7a30c623cd931e2357c37e44e460bfb52c35bce2d49014d856fdf89b30`: gate AMConfig.mimicreamRepair, varre slots, mantém último item danificável não blacklistado e conta slots de Mimicream (não total de unidades); aceita candidato não vazio e >=8 slots. Não há rejeição explícita dos demais itens nesse corpo. `assemble` Code `0c7d390e5b32549e45c792ad32d70b05b1954d0fd5db18cedf301ac2fe9e8ad2`: repete seleção, copia candidato, resolve MENDING e chama EnchantmentHelper.updateEnchantments com lambda; remove `Items` da tag da Ghostly Pickaxe se presente e define dano do resultado igual a maxDamage. Não descrever como reparo completo. Ainda faltam corpo de blacklist, lambda de encantamentos, getRemainingItems, serializer e consumo real pelo host. Não afirmar preservação do original ou duplicação efetiva antes dessas provas.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeções binárias, sem executar jogo. Estado permanece PARTIAL; `NO_MUTATION`.
