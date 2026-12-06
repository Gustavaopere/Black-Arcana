# Momentum — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

## Identidade e proveniência

- ID `apokinetics:momentum`; membro `MachineGem.MOMENTUM`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Processamento por esteira rápida e RPM de geradores. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/momentum.json`, SHA-256 `eaf897725f2756505289a8b417a5113fd554f437c759b2ae0cc618232960f080`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 1 / 2 / 3 / 4 / 5 / 6. DefaultStrength de código: 1 (níveis de receita). Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

Para receitas, `recipeLevelValue`, `maxRecipeLevel` e `wholeRecipeLevel` calculam maior nível elegível após Rotation/config, com floor(x+0,0001). Para geradores, `combinedMomentumGeneratorLevel` (`@0–49`) soma contribuições com saturação e clamp, diferentemente do máximo de receita. `uncappedMomentumGeneratorBonus(D)D` multiplica nível por MOMENTUM_GENERATOR_BONUS_PER_LEVEL com `safeMultiply`; `capMomentumGeneratorBonus(D)D` retorna 0 se ≤0, senão min(config maximum,valor). `adjustGeneratedSpeed(KineticBlockEntity,float)` preserva zero e escala por 1+cachedGeneratorBonus. Não equivale a velocidade de movimento pessoal.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

MomentumProcessing e mixins de esteira/gerador: conferir receita, RPM capturado, duração, raio de busca, deduplicação e cache. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Ejeção, janela e execução de receitas — segunda passagem

[Job 145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709), blocos CLASS/BINDING do bytecode SHA-exato. `content.momentum.MomentumProcessing.requiredRpm(AKProcessingRecipe)D` @0–19 = max(MOMENTUM_MIN_SPEED,recipe.requiredRpm()), default config 32 RPM; canRunRecipe(D,I,recipe)Z @0–22 exige RPM≥limiar e nível≥requiredGemLevel. BeltInventoryMixin.apokinetics$processMomentumAtBeltExit(TransportedItemStack,CallbackInfo)V @0–24 chama shouldHandleEjectedItem; somente quando aceita chama ejectForMomentumProcessing e cancela callback original. ItemEntityMixin.apokinetics$keepMomentumStacksSeparate(CallbackInfoReturnable)V retorna false para entidade marcada; binding e segunda rota de merge precisam de verificação antes de afirmar conservação integral.

spawnMomentumEntity cria ItemEntity, define deltaMovement e pickup delay, persiste ApokineticsMomentum, ApokineticsMomentumExpires (gameTime + configuração de processamento), ApokineticsMomentumSpeed e ApokineticsMomentumLevel. Config default 80 ticks. É janela de elegibilidade, não atraso obrigatório: tickMomentumItem(ItemEntity)V @0–34 exige servidor, item não vazio e marca; @35–78 limpa marca se Momentum, sockets ou gema desabilitados; @79–102 limpa quando expires<gameTime (igual ainda válido). @103–157 lê RPM capturado e nível; somente retorna por movimento baixo quando lengthSqr<0,0064 E RPM capturado abaixo do mínimo; não confundir velocidade física da entidade com RPM. @158–227 tenta receita simples primeiro; se presente aplica por item e substitui entidade, retorna; senão tenta multi-input e substitui se retorno não nulo. replaceEntityWithOutputs lê posição, movimento e level, descarta original @17, depois spawna outputs. spawnOutputs copia stacks, movimento e pickup delay e chama addFreshEntity; sucesso físico não comprovado. Sem owner de jogador inerente a esta marca.

Multi-input coleta item primário e itens próximos em AABB inflada por config (1,65 bloco); cap 64 crafts/tick. O match e consumo de ingredientes, condições de ejeção, ausência de dupla liquidação e cálculo de bônus/caches de todos geradores ainda exigem interpretação final. A documentação da janela e consumidor resolve parte material da lacuna anterior, sem promoção de certificado.
