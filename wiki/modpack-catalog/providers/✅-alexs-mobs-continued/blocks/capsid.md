# Capsid

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro block: `alexsmobs:capsid`.
- Registro binário: AMBlockRegistry.<clinit> @152–163.
- Classes/declaracões relevantes: BlockCapsid d18ecc2ea0c9ee116656ee499b84259dca549ee65c8cdeca02c19e369d07c9ff; useItemOn, amUse; TileEntityCapsid 5eaec9113e3169232696fb3a6c2774a0af65925d844c46246494d7ca7c8d9f59; tick, commonTick, setItem, saveAdditional, loadAdditional.

## Comportamento e escopo

Processamento autônomo de receitas; README histórico identifica quatro transformações, sem quatro casts independentes. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver serializer, matching, duração, consumo/resultado, transporte e persistência; não reassentar receitas nem duplicar Mysterious Worm. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato de transformação observado

`TileEntityCapsid.tick()` Code `48ce7e9dd85ef66ef175baa92d12a493643d02cc60a075aa76729c7286f9b53f`: caso especial @267–471, slot0 ENDER_EYE + END_ROD abaixo com eixo Y; vibratingThisTick=true e transformTime>20 dispara limpeza integral do slot, destroyBlock(false) do Capsid e End Rod, criação de Enderiophage variante 0 em (x+0.5,y+1,z+0.5), spawn solicitado somente no servidor. Não é receita JSON nem transação comprovada como atômica. Caso normal @475–759: slot não vazio, bloco acima diferente do próprio bloco, lastRecipe != null e matches(stack); floatUpProgress=0, vibrating=true. Em transformTime==1, April Fools ou new Random().nextInt(100)==0 ativa fnaf e som; limiar estrito transformTime > (fnaf ? max(160,recipe.time) : recipe.time). Copia input, shrink(1), despacha eventual sobra em ItemEntity no centro do bloco no servidor, troca slot por cópia do resultado e limpa fnaf. Final do tick @759–784: se não vibrando, transformTime=0, senão incrementa. Tempos nominais dos quatro JSON efetivamente presentes: cod → cosmic_cod 120, tag minecraft:music_discs → music_disc_daze 120, mosquito_larva → mysterious_worm 120, dimensional_carver → shattered_dimensional_carver 200; cada resultado count 1. Não confundir limiar estrito com tempo efetivo de relógio.

`setItem` Code `a04de0b65f4913cbbd4c4fb7575b5ca386a7300d0d128ab2c45e8c507bff3891`: substitui stack, limita getMaxStackSize, atualiza lastRecipe via CapsidRecipeManager.getRecipeFor, chama saveAdditional se level presente; envia MessageUpdateCapsid por broadcast a partir do servidor lógico quando !isClientSide. Restam matching e loader do manager, entrada/saída e transporte por Capsids adjacentes, persistência e validação de lado. Enderiophage é entidade resultante da mecânica do Capsid, não contar spawn como cast separado.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeção binária sem execução de jogo; estado PARTIAL, NO_MUTATION.
