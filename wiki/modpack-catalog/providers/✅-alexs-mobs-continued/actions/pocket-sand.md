# Pocket Sand

**✅ Contrato técnico estático certificado — publisher primário 2.1.13 (evidência 2.3.0 preservada) — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Ação de disparo de areia com munição. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemPocketSand`, SHA-256 `c5111257dbe0bcaeb8f116b1cc4881fc591c714d7ea37e547e80999570bdfa5b`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/pocket_sand.json`, SHA-256 `ef1580ed1a564112edb3f2dba76cec7fd7c7a8e222a82191cd8bb1988c01a8a7`, igual entre JARs. Registry ID confirmado: `alexsmobs:pocket_sand`; aquisição/receita comprovada nos lotes abaixo.

## Histórico de evidências por lote (lacunas intermediárias superadas pelo fechamento)

> As observações de pendência abaixo documentam o estado de cada coleta. O status vigente e a disposição final são definidos na última seção; não interpretar uma lacuna anterior como pendência atual.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): findAmmo @9; teste isCreative @15 e construção de ItemStack(Items.SAND) @28 no ramo criativo. Gate não-cliente @34–37 e munição não vazia @42–45. Constrói EntitySandShot(Level,LivingEntity,boolean) @163; getViewVector @170, shoot(DDDFF)V @196, tentativa addFreshEntity @209. Depois solicita addCooldown @219, shrink @225 e hurtAndBreak @236.

shoot recebe os dois floats literais 1.2f @192 e 11.0f @194 após componentes do vetor de visão. São argumentos de lançamento, não prova de velocidade final, dano ou raio. Valor do cooldown e quantidades dos custos não retidos na projeção.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

Projétil recebe o jogador no construtor; resolve hit e consequências fora deste método. Dano, status, duração, alcance e atribuição final não demonstrados.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. A coleta inicial isolada não constituía certificação nível 2.

Inspecionar EntitySandShot e findAmmo, limites da munição, parâmetros exatos de cooldown/durabilidade e registry.

`static_technical_contract=COMPLETE`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @1408–1419; lambda$static$55 @11–17 durabilidade 220. Receita: 3 itens minecraft:sand, 5 leather, 1 guster_eye → 1. findAmmo percorre inventário, lambda$static$0 usa ItemTags.SAND. Criativo retorna EMPTY e use cria stack temporário Items.SAND. use @33–45 exige servidor e munição não vazia; shoot(view,1.2f,11.0f) @192–196, 1 tentativa de spawn @209 (resultado descartado), cooldown **2 ticks** @218–219, shrink(1) @224–225 e desgaste 1 @230–236. ITEM_USED @239–247 também ocorre fora do ramo de disparo.
EntitySandShot SHA-256 9bf13306f598dec90a048e94da41f2672671202c642f92d5809d4537d04e1245. onEntityHit(EntityHitResult)V Code SHA-256 e0e7988a84e8c7dc356f791c5b70838bbbefcf12cea0f65f7664d02b161723e5: owner LivingEntity → solicita **2.5** de dano mobProjectile @28–31; owner Player e alvo LivingEntity → BLINDNESS **100 ticks**, amplifier 0, ambient=true, visible=false @63–74, independente de hurt aceito. Sem AOE nessa entrada. canHitEntity exclui spectator, morto, não pickable e antes de leftOwner passageiro do mesmo veículo; owner UUID/ID, NBT Owner/LeftOwner. tick @214–239 ProjectileUtil/onImpact; @247–291 descarte em ramo de bloco ou água/bolhas; @332–377 drag 0.9900000095367432 e ΔY−0.029999999329447746 incondicional, seguido de mesma contribuição adicional se !isNoGravity. Não reduzir a uma única gravidade −0.03. Pendências: factory/hitbox, bootstrap do predicado e lançamento por mão.

Esta seção registra uma etapa histórica da investigação; o fechamento vigente está no final da ficha. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$42, Code SHA-256 96c0b4d904f1a0588e6eeb51036934796d1ada7174b65744439a781e2b6b65f0, bootstrap #152 liga EntitySandShot; alexsmobs:sand_shot MISC sized(0.95f,0.65f), fireImmune. defineSynchedData Code SHA-256 b170ad569b923e434f2d53447bb5fd3c5f9ff0d4c8485fffa9919efd737d0cf7 inicializa VARIANT=0 @1–8. Dimensão registrada não é raio de cegueira. Pendência: handles dos predicados e seleção mão/variante.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Fechamento estático nível 2 — 02/12/2026

Os MethodHandles do tick foram resolvidos no artefato final: #0 REF_invokeVirtual canHitEntity(Entity)Z; #1 REF_invokeVirtual BlockBehaviour$BlockStateBase.isAir()Z; #2 REF_invokeStatic lambda$checkLeftOwner$0(Entity)Z (não spectator e pickable). Antes de leftOwner, checkLeftOwner consulta AABB expandTowards(deltaMovement).inflate(1), retorna false se entidade elegível tem mesmo root vehicle que o owner; sem owner ou sem correspondência retorna true. Tick atualiza leftOwner quando falso. O predicado de colisão exclui spectator, morto, não pickable e, até leftOwner, passageiro do mesmo veículo. noneMatch(isAir) significa **nenhum estado de ar** na AABB, não "colisão com qualquer bloco". EntitySandShot.tick @214–219 e @257–262: #0 e #1, @267–291 descarte por noneMatch ou água/bolhas. O booleano do construtor (LivingEntity,boolean) é true exceto quando getUsedItemHand=OFF_HAND e mainArm=RIGHT ou MAIN_HAND e mainArm=LEFT. Origem: θ=yHeadRot±60° (true soma 60), raio=getBbWidth/2, x=ownerX−raio×sinθ, z=ownerZ+raio×cosθ, y=eyeY−0.20000000298023224. O vetor de lançamento usa getViewVector(1), normalizado e somado a três gaussianas independentes ×0.007499999832361937×dispersão; escala final pela velocidade solicitada. ItemPocketSand.use @104–163 seleciona mão pelo getUsedItemHand (não confundir com argumento hand usado para obter stack em @2); a mesma mão efetiva é passada ao desgaste @233–236. Construtor LivingEntity/boolean não altera VARIANT, que permanece default 0 na criação deste item. Velocidade 1.2, dispersão 11.0. Dano 2.5 e BLINDNESS 100 ticks amplifier 0 (ambient=true, visible=false), owner Player e alvo LivingEntity para cegueira; independente de retorno hurt. Nenhuma duração ou raio fixo de AOE; trajetória com as duas contribuições de gravidade já descritas. NBT Owner/LeftOwner; variante default não implica persistência adicional. Estatística ITEM_USED fora do ramo de disparo não confirma acerto.

Sete campos comprovados no escopo causal da ação: identidade, comportamento, parâmetros, targeting, custos, integração observável e validação. Mana/escola/nível de spell e escalonamento próprio não aplicáveis à ação nativa de item; não presumir modificadores externos. Config implantada, aceitação física de efeitos, mutadores e implementação de perks continuam fora desta certificação. Evidências: [dossiê e artefato SHA-exato](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md), [ledger](../../../meta/PERK-READY-CERTIFICATIONS.json). `STATIC_TECHNICAL_CATALOG_ONLY`; `SHA_EXACT_BINARY_BEHAVIOR`; `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED` (runtime), `provider_universe_closed=false`.

## ✅ Reancoragem primária 2.1.13 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. A evidência 2.3.0 permanece separada; versão física atual não inferida.

Classfile SHA-256: ItemPocketSand c5111257dbe0bcaeb8f116b1cc4881fc591c714d7ea37e547e80999570bdfa5b; EntitySandShot 9bf13306f598dec90a048e94da41f2672671202c642f92d5809d4537d04e1245.

Item registry @1408–1419 bootstrap150 → factory $55; entity registry @729–740 bootstrap236 → factory $42, nested #151 → EntitySandShot.<init>(EntityType,Level), 0.95×0.65 fireImmune. Corpos, constantes, owner e impactos iguais; receita e helper de custo comprovados na versão antiga.

CI 47685366215 / job 146195559160 SUCCESS / artifact 16003330039; ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, last-gaps.json SHA-256 f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Recalculados nesta sessão; confronto consumers.json 2.3.0 artifact 15666579488 e closure.json artifact 15675140022. Comparação local das instruções usando opcode e operandos/símbolos resolvidos; invokedynamic resolvido para MethodHandle/descritor, não apenas índice CP. As 43 entradas de recursos retidas são iguais (conteúdo e hashes). Todos os métodos de registry selecionados têm projeção resolvida igual; não afirmar igualdade do registry inteiro. 25 métodos comuns AMCompat iguais por projeção simbólica. 7 classes Item principais byte-idênticas; Stink Ray delta explícito. Não inferir igualdade de outros métodos ou runtime.

Ação já certificada em 2.3.0; o certificado vigente passa a 2.1.13 pela prova independente de suas cadeias materiais, não mera troca de metadados. Preservam-se parâmetros/custos e limites do fechamento anterior, com deltas explicitados acima. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
