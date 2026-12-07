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

## Entrada, transferência e persistência observadas (07/12/2026)

`BlockCapsid.amUse` Code `a195dab9517d7867f380222a07da12ebe467ca166cf68c05aa7ad1e53dfa9332`: exige tile Capsid, jogador sem shift e item na mão diferente do item do próprio bloco. Cria cópia com count=1. Se slot 0 vazio, `setItem(0,copy)` e shrink(1) se !creative; retorna SUCCESS. Se não vazio e `isSameItem` e maxStackSize **estritamente maior** que count atual + count da cópia, grow(1), shrink(1) se !creative e SUCCESS. Não usa `isSameItemSameComponents` nesse teste nem permite atingir exatamente o max pelo ramo de empilhamento. Se falha, solicita popResource da cópia do conteúdo e limpa slot, SUCCESS. Se guardas iniciais falham, PASS. O ramo de slot vazio não verifica explicitamente stack de entrada não vazio. Não há guardas de lado próprias nessas janelas. `onRemove` Code `567498788021aceda8e05d61ca0cca6b3adde260fc27dd698c8ad2e40e5297be`: tile Capsid → Containers.dropContents e updateNeighbourForOutputSignal antes de super.onRemove; não há comparação de tipo anterior/novo no corpo, não inferir alcance do dispatch do host.

`TileEntityCapsid.tick` Code `48ce7e9dd85ef66ef175baa92d12a493643d02cc60a075aa76729c7286f9b53f` @31–266: com stack não vazio e BlockEntity acima implementando Container, `floatUpProgress>=1` consulta `AMItemHandlers.find(tileAcima,Direction.UP)` (não DOWN); simula `insertItem(handler,stack,true)` e só se sobra vazia tenta inserção real de cópia com simulate=false, ignora a sobra retornada e limpa slot. Não é transação atômica comprovada; não inferir perda/duplicação em jogo. Reseta yaw/float mesmo quando não transfere. Antes do limiar soma 0.05f por tick e, para Capsid acima, usa diferença de ângulo wrapDegrees com avanço de yawSwitchProgress 0.1f*yawTarget por tick conforme comparação; apresentação distinta do settlement. Sem Container acima, zera floatUpProgress. `getTicker` Code `2a2218f9ce82b89920e93f1a314d509983ae6ae3c40af297fa64e36a86d7f2f0` usa AMTileEntityRegistry.CAPSID e bootstrap #3; `commonTick` delega tick.

`loadAdditional` Code `e390801f7b89b2fb322b47cacfabad6ef49839fc7575d528135b2195170d6b60` recria stacks com tamanho getContainerSize, carrega AMCompat.loadAllItems; `saveAdditional` Code `063491988a114fc8490fb46f26a839811b26f32e83a39aad3af2448a2dd09b5e` chama super e saveAllItems. Não aparecem referências diretas a transformTime, lastRecipe, fnaf ou floatUpProgress nesses overrides; não afirmar restauração desses campos. Restam manager/serializer, atualização de receita e autoridade do transporte/item handler; sem antecipar integração segura.

Evidência exata reutilizada: CI [47728885449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47728885449), job 146333409508 SUCCESS, artifact 16021416851, ZIP SHA-256 c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0, interoperability.json SHA-256 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b. Ambos recalculados nesta sessão. Publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Contrato parcial; NO_MUTATION.
