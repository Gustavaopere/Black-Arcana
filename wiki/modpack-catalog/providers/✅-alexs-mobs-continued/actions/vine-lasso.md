# Vine Lasso

**✅ Contrato técnico estático certificado — publisher primário 2.1.13 (evidência 2.3.0 preservada) — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Ação de lançamento de laço para captura/restrição, com consumidor de entidade ainda em análise. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemVineLasso`, SHA-256 `6990ae77f89e61c69525092dfae38d178b5fd26abe356f3ed1133c435ec76332`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/vine_lasso.json`, SHA-256 `446d58ca5098992f3c47c792e21c1df993ddd48a9c01fd83884de8d34dbecf66`, igual entre JARs. Registry ID confirmado: `alexsmobs:vine_lasso`; aquisição/receita comprovada nos lotes abaixo.

## Histórico de evidências por lote (lacunas intermediárias superadas pelo fechamento)

> As observações de pendência abaixo documentam o estado de cada coleta. O status vigente e a disposição final são definidos na última seção; não interpretar uma lacuna anterior como pendência atual.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9. releaseUsing delega @6. releaseUsingImpl verifica isClientSide @1–4, constrói EntityVineLasso(Level,LivingEntity) @69, getViewVector @76, getPowerForTime(I)F @100, shoot(DDDFF)V @104, addFreshEntity @117 e shrink @123.

Duração declarada 72000 ticks. onUseTick contém literal 7 @2 e som @52, sem prova de cadência completa. Potência depende de getPowerForTime(I)F; quantidade de consumo não retida na projeção.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

LivingEntity passado ao construtor; captura, filtros de entidade, persistência, alcance, duração do controle, soltura e recuperação do laço são desconhecidos.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. A coleta inicial isolada não constituía certificação nível 2.

Fechar EntityVineLasso, getPowerForTime, comportamento de inventoryTick, persistência/recuperação, targeting, custo/registro.

`static_technical_contract=COMPLETE`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @2122–2133; lambda$static$106 @11–15 stacksTo(1). Receita: 4 vine, 2 shed_snake_skin, 1 lead → 1. releaseUsingImpl servidor, f=(duração−remaining)/20.0f, p=min(1,(f²+2f)/3), shoot(view,p,1) @100–104, tenta spawn e shrink(1) @122–123 sem gate criativo observado. Sem cooldown/mana próprios.
EntityVineLasso SHA-256 551d37712a7a1a41e23be316e73f63a345210b3d8cd0f532db40c9625a7d42f6. onEntityHit(EntityHitResult)V Code SHA-256 16b9a529adc1d648f84a62fa3d6b3cfc1cc537e9f7336098916e19a768b9af21: owner LivingEntity e target LivingEntity distinto, sem hasLassoData → remove(DISCARDED) e VineLassoUtil.lassoTo(owner,target) @1–64; sem hurt. onHitBlock servidor removeAndAddToInventory, tick também recupera; NBT Owner/LeftOwner.
VineLassoUtil SHA-256 c05a5451b46f9b5560a34ad348dd709b10a34cee823c3bbf88ad2b3fcee2faa9; lassoTo usa Citadel tag LassoOwnerAlexsMobs, LassoOwnerIDAlexsMobs, LassoRemovedAlexsMobs, LassoSentPacketAlexsMobs; grava e envia PropertiesMessage servidor. tickLasso Code SHA-256 08aa6eb2588b9e1f55c7505aeac43d8986bdc57ba53ea03818f86a3f710986a7: vínculo resolvido, Mob com distância>3 moveTo(owner,1.0), senão stop; distância>10 adiciona tração ao LivingEntity laçado, diferenças de posição/copySign/coeficiente 0.4, eixo Y tratamento específico para Player. Não é teleporte/paralisia. Pendências: fórmula integral de puxão, removeAndAddToInventory, soltura, ligação/side em onLivingUpdate e geometria registrada.

Esta seção registra uma etapa histórica da investigação; o fechamento vigente está no final da ficha. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Tração, autoria e devolução — evidência reutilizada

VineLassoUtil.tickLasso(LivingEntity)V, Code SHA-256 08aa6eb2588b9e1f55c7505aeac43d8986bdc57ba53ea03818f86a3f710986a7 @129–232: para distância d>10, q_i=(pos_owner_i−pos_laçado_i)/d, Δv_i=copySign(0.4×q_i²,q_i); eixo Y=0 se laçado Player. Soma ao movimento existente. Não equivale a vetor linear normalizado ×0.4. getLassoedTo (a341fbc272187fd07b6aa98086871ebca8eea585ccead3e9271e66bbe0b81ded) retorna null se LassoRemovedAlexsMobs; cliente tenta ID e fallback player UUID; ServerLevel resolve UUID e atualiza ID. ServerEvents.onLivingUpdate(LivingEntity)V @992 testa hasLassoData, @999 chama tickLasso. Não há gate de lado local nesse par; não inferir autoridade global pela classe.

EntityVineLasso.removeAndAddToInventory()V (f154197cfb5a9eb62be7923da62fb553fdbb763d96bb946adb41861d3837758b) cria stack do registro VINE_LASSO; se projétil não removido, tenta Player.addItem; se owner não Player ou addItem false chama AMCompat.spawnAtLocation @51; depois remove(DISCARDED) @59 inclusive se já removido. Não repetir devolução em adapter. Pendência: consumidores que removem o vínculo, helper spawnAtLocation e dimensão registrada.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$79, Code SHA-256 373454a5bde16b396f3d9c2d21c4273e0251cfa64d613e22ef4c73b8741079d0, bootstrap #115 liga EntityVineLasso, alexsmobs:vine_lasso MISC sized(0.85f,0.2f), fireImmune. tick Code SHA-256 0484e2e4ab9588f34cf7324050aa2b4963a0e5301e53d63001ffa8aa5a6e3c9f @58–80 owner resolvido e distanceTo>15.0 solicita removeAndAddToInventory; limiar discreto de recuperação, não alcance máximo geométrico garantido. @83–122 noneMatch da AABB, !isInWater e !isInLava também recuperam. @162–191 drag 0.9900000095367432 e ΔY−0.019999999552965164 se gravidade habilitada. AMCompat.spawnAtLocation(Entity,ItemStack)ItemEntity Code SHA-256 00e30c59ccc5cf3936f3a5e627a5c7e8974551ea2b07c8a49991bf989244ad3d delega Entity.spawnAtLocation(stack) @2. Pendência: handles e consumidor de soltura do vínculo.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Fechamento estático nível 2 — 02/12/2026

Os MethodHandles do tick foram resolvidos no artefato final: #0 REF_invokeVirtual canHitEntity(Entity)Z; #1 REF_invokeVirtual BlockBehaviour$BlockStateBase.isAir()Z; #2 REF_invokeStatic lambda$checkLeftOwner$0(Entity)Z (não spectator e pickable). Antes de leftOwner, checkLeftOwner consulta AABB expandTowards(deltaMovement).inflate(1), retorna false se entidade elegível tem mesmo root vehicle que o owner; sem owner ou sem correspondência retorna true. Tick atualiza leftOwner quando falso. O predicado de colisão exclui spectator, morto, não pickable e, até leftOwner, passageiro do mesmo veículo. noneMatch(isAir) significa **nenhum estado de ar** na AABB, não "colisão com qualquer bloco". EntityVineLasso.tick @26–31 liga #0 e @94–99 liga #1; @104–122 recupera se noneMatch e !water && !lava. Construtor (Level,LivingEntity)V @18 grava shooter e @38 posiciona em ownerX,eyeY+0.15000000596046448,ownerZ; flag de mão calculada na releaseUsingImpl não é passada a esse construtor. shoot(DDDFF)V normaliza direção, soma gaussianas ×0.007499999832361937×dispersão e escala por velocidade; p e recuperação >15 já documentados. inventoryTickImpl Code SHA-256 400dc6f8cdd28f02b0c519827c190c1f4de9d5dc3722a9afd4acba73c8cb4428 atualiza tag Swinging conforme identidade do stack em uso e isUsingItem; não cria outro cast ou custo.
VineLassoUtil.lassoTo(owner,target) @5–32, owner null grava UUID aleatório, ID=-1, Removed=true; owner presente @35–78 só escreve vínculo se ID ausente ou -1. @81–117 grava SentPacket=true, Citadel tag e mensagem servidor. ServerEvents.interactWithEntity(Player,ItemStack,Level,Entity,Runnable)V @0–77: alvo LivingEntity, jogador NÃO agachado e hasLassoData; servidor solicita drop de um Vine Lasso no alvo @60, lassoTo(null,target) @67 e Runnable.run @72, sem checar igualdade de owner nesse ramo. onEntityDrops(LivingDropsEvent)V @4–80: hasLassoData, limpa via lassoTo(null,target) e adiciona ItemEntity de um laço à coleção de drops. Não há timer próprio de soltura comprovado: estado condicionado ao vínculo, interações e lifecycle do host, não duração fixa. Não duplicar devolução ou tração em perks. Relações efetivas de autorização, entrega de drops e QA física permanecem separadas.

Sete campos comprovados no escopo causal da ação: identidade, comportamento, parâmetros, targeting, custos, integração observável e validação. Mana/escola/nível de spell e escalonamento próprio não aplicáveis à ação nativa de item; não presumir modificadores externos. Config implantada, aceitação física de efeitos, mutadores e implementação de perks continuam fora desta certificação. Evidências: [dossiê e artefato SHA-exato](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md), [ledger](../../../meta/PERK-READY-CERTIFICATIONS.json). `STATIC_TECHNICAL_CATALOG_ONLY`; `SHA_EXACT_BINARY_BEHAVIOR`; `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED` (runtime), `provider_universe_closed=false`.

## ✅ Reancoragem primária 2.1.13 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. A evidência 2.3.0 permanece separada; versão física atual não inferida.

Classfile SHA-256: ItemVineLasso 6990ae77f89e61c69525092dfae38d178b5fd26abe356f3ed1133c435ec76332; EntityVineLasso 551d37712a7a1a41e23be316e73f63a345210b3d8cd0f532db40c9625a7d42f6; VineLassoUtil c05a5451b46f9b5560a34ad348dd709b10a34cee823c3bbf88ad2b3fcee2faa9.

Item registry @2122–2133 bootstrap201 → factory $106; entity registry @1358–1369 bootstrap273 → factory $79, nested #114 → EntityVineLasso.<init>(EntityType,Level), 0.85×0.2 fireImmune. Classes byte-idênticas. ServerEvents.interactWithEntity 217 instruções: único delta simbólico é Player.drop direto vs wrapper (ramo esponja, não o retorno do laço). ServerEvents.onUseItem 122 instruções: dois Player.swing diretos vs wrapper; onUseItemAir 54: Player.swing e Player.drop diretos vs wrappers. Os wrappers 2.3.0 delegam sem alterar argumentos; onLevelTick/consumidores comuns mantidos. Não inferir aceitação de eventos/queda.

CI 47685366215 / job 146195559160 SUCCESS / artifact 16003330039; ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, last-gaps.json SHA-256 f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Recalculados nesta sessão; confronto consumers.json 2.3.0 artifact 15666579488 e closure.json artifact 15675140022. Comparação local das instruções usando opcode e operandos/símbolos resolvidos; invokedynamic resolvido para MethodHandle/descritor, não apenas índice CP. As 43 entradas de recursos retidas são iguais (conteúdo e hashes). Todos os métodos de registry selecionados têm projeção resolvida igual; não afirmar igualdade do registry inteiro. 25 métodos comuns AMCompat iguais por projeção simbólica. 7 classes Item principais byte-idênticas; Stink Ray delta explícito. Não inferir igualdade de outros métodos ou runtime.

Ação já certificada em 2.3.0; o certificado vigente passa a 2.1.13 pela prova independente de suas cadeias materiais, não mera troca de metadados. Preservam-se parâmetros/custos e limites do fechamento anterior, com deltas explicitados acima. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
