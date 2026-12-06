# Hemolymph Blaster

**✅ Contrato técnico estático certificado — publisher primário 2.1.13 (evidência 2.3.0 preservada) — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Arma de disparo continuado que cria EntityHemolymph, distinta de Blood Sprayer. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemHemolymphBlaster`, SHA-256 `72a560d5df7ebae66311c1a194283ee22822a10de7049a69b9d1f3fe667ffb96`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/hemolymph_blaster.json`, SHA-256 `8489158ff969d9fb91123319edad6eb3d7f6ca883894b2f6cc1edbf3df9e256b`, igual entre JARs. Registry ID confirmado: `alexsmobs:hemolymph_blaster`; aquisição/receita comprovada nos lotes abaixo.

## Histórico de evidências por lote (lacunas intermediárias superadas pelo fechamento)

> As observações de pendência abaixo documentam o estado de cada coleta. O status vigente e a disposição final são definidos na última seção; não interpretar uma lacuna anterior como pendência atual.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9, findAmmo @22, isCreative @28, shrink @44, setDamageValue @58. onUseTick(Level,LivingEntity,ItemStack,int): construtor EntityHemolymph(Level,LivingEntity,boolean) @76; shoot(DDDFF)V @150; isClientSide @154, addFreshEntity @163, hurtAndBreak @174. Ramo de munição: findAmmo @192, isCreative @201, shrink @217, addCooldown @238, stopUsingItem @247.

getUseDuration(ItemStack) contém 2147483647 @7. onUseTick contém 3.0f @148 antes de shoot; cooldown literal 20 ticks @236–238. Não equiparar parâmetros de disparo aos de Blood Sprayer.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

LivingEntity passado ao construtor; dano, fonte, alcance, filtro, efeitos e owner final dependem do projétil EntityHemolymph.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. A coleta inicial isolada não constituía certificação nível 2.

Fechar findAmmo/isUsable e cadência, parâmetros de shoot e impacto, registro/aquisição, condições de consumo e persistência.

`static_technical_contract=COMPLETE`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @1450–1461; lambda$static$58 @11–17 durabilidade 150. Receita: 3 hemolymph_sac, 1 mimicream, 1 blood_sprayer, 1 mosquito_proboscis, 1 warped_muscle → 1. findAmmo percorre inventário e compara HEMOLYMPH_SAC; criativo retorna EMPTY. isUsable exige damageValue < maxDamage−1; use inicia uso, se indisponível recarga de 1 sac e reset de desgaste (criativo também pode zerar). onUseTick @1–11 exige usable e remainingUseTicks % 2 == 0, cria 1 EntityHemolymph @76, shoot(view,1.0f,3.0f) @147–150; servidor tenta spawn @154–166 e descarta retorno; solicita desgaste 1 @168–174 sem guard de lado separado nesse trecho. Indisponível e Player: tenta recarga de 1 sac, cooldown 20 ticks e reset se criativo/munição, stopUsingItem em qualquer resultado.
EntityHemolymph SHA-256 dd0db40a0f0e9e3d379205f7ff520b5c727b4ec9f21498091d8ad0f7d8d3c662. onEntityHit(EntityHitResult)V Code SHA-256 83f0a57362b25b6962a716ba5d5dd7401ff26191e1d137c7ae1bc74aac9c7a88 @1–34: owner LivingEntity → solicita **7.0** de dano mobProjectile(this,owner), resultado descartado. Sem efeito secundário/AOE próprio nesse método. canHitEntity rejeita spectator, morto, não pickable, e antes de leftOwner passageiro do mesmo veículo do owner; setShooter grava UUID e entity ID, NBT Owner/LeftOwner. shoot(DDDFF)V normaliza direção, soma gaussianas independentes × 0.007499999832361937 × dispersão, multiplica por velocidade. tick @255–284 drag 0.9900000095367432, ΔY−0.019999999552965164 se gravidade habilitada. Impacto bloco remove no servidor; descarta em água/bolhas e ramo de bloco. Sem duração fixa provada. Pendências: tamanho/hitbox registrado e predicado de colisão de bloco.

Esta seção registra uma etapa histórica da investigação; o fechamento vigente está no final da ficha. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$45, Code SHA-256 d9d7f877a1f9e818c62aa99af06c7fb0ee4e52913822eb6019b9a0ecbb1d700e, bootstrap #149 liga EntityHemolymph; alexsmobs:hemolymph MISC sized(0.5f,0.5f), fireImmune. tick @138–143 passa Predicate #0 ao ProjectileUtil; @213–218 usa Predicate #1 em Stream.noneMatch de estados da AABB. Se noneMatch verdadeiro, remove @230; também remove em água/bolhas. Pendência: resolver handles dos predicados.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Fechamento estático nível 2 — 02/12/2026

Os MethodHandles do tick foram resolvidos no artefato final: #0 REF_invokeVirtual canHitEntity(Entity)Z; #1 REF_invokeVirtual BlockBehaviour$BlockStateBase.isAir()Z; #2 REF_invokeStatic lambda$checkLeftOwner$0(Entity)Z (não spectator e pickable). Antes de leftOwner, checkLeftOwner consulta AABB expandTowards(deltaMovement).inflate(1), retorna false se entidade elegível tem mesmo root vehicle que o owner; sem owner ou sem correspondência retorna true. Tick atualiza leftOwner quando falso. O predicado de colisão exclui spectator, morto, não pickable e, até leftOwner, passageiro do mesmo veículo. noneMatch(isAir) significa **nenhum estado de ar** na AABB, não "colisão com qualquer bloco". EntityHemolymph.tick @138–143 liga #0 e @213–218 liga #1; @223–247 descarta se noneMatch ou água/bolhas; onHitBlock descarta servidor. O booleano do construtor (LivingEntity,boolean) é true exceto quando getUsedItemHand=OFF_HAND e mainArm=RIGHT ou MAIN_HAND e mainArm=LEFT. Origem: θ=yHeadRot±60° (true soma 60), raio=getBbWidth/2, x=ownerX−raio×sinθ, z=ownerZ+raio×cosθ, y=eyeY−0.20000000298023224. O vetor de lançamento usa getViewVector(1), normalizado e somado a três gaussianas independentes ×0.007499999832361937×dispersão; escala final pela velocidade solicitada. Velocidade solicitada 1.0, dispersão 3.0. Dano 7.0 via mobProjectile quando owner LivingEntity; retorno descartado, sem AOE ou efeito secundário nessa entrada. Impacto em entidade não implica descarte imediato; sem cap próprio fixo de alcance/vida na cadeia, trajetória/colisão regem término.

Sete campos comprovados no escopo causal da ação: identidade, comportamento, parâmetros, targeting, custos, integração observável e validação. Mana/escola/nível de spell e escalonamento próprio não aplicáveis à ação nativa de item; não presumir modificadores externos. Config implantada, aceitação física de efeitos, mutadores e implementação de perks continuam fora desta certificação. Evidências: [dossiê e artefato SHA-exato](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md), [ledger](../../../meta/PERK-READY-CERTIFICATIONS.json). `STATIC_TECHNICAL_CATALOG_ONLY`; `SHA_EXACT_BINARY_BEHAVIOR`; `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED` (runtime), `provider_universe_closed=false`.

## ✅ Reancoragem primária 2.1.13 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. A evidência 2.3.0 permanece separada; versão física atual não inferida.

Classfile SHA-256: ItemHemolymphBlaster 72a560d5df7ebae66311c1a194283ee22822a10de7049a69b9d1f3fe667ffb96; EntityHemolymph dd0db40a0f0e9e3d379205f7ff520b5c727b4ec9f21498091d8ad0f7d8d3c662.

Item registry @1450–1461 bootstrap153 → factory $58; entity registry @780–791 bootstrap239 → factory $45, nested #148 → EntityHemolymph.<init>(EntityType,Level), 0.5×0.5 fireImmune. Corpos e handles de lançamento, colisão, dano 7, munição e desgaste iguais.

CI 47685366215 / job 146195559160 SUCCESS / artifact 16003330039; ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, last-gaps.json SHA-256 f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Recalculados nesta sessão; confronto consumers.json 2.3.0 artifact 15666579488 e closure.json artifact 15675140022. Comparação local das instruções usando opcode e operandos/símbolos resolvidos; invokedynamic resolvido para MethodHandle/descritor, não apenas índice CP. As 43 entradas de recursos retidas são iguais (conteúdo e hashes). Todos os métodos de registry selecionados têm projeção resolvida igual; não afirmar igualdade do registry inteiro. 25 métodos comuns AMCompat iguais por projeção simbólica. 7 classes Item principais byte-idênticas; Stink Ray delta explícito. Não inferir igualdade de outros métodos ou runtime.

Ação já certificada em 2.3.0; o certificado vigente passa a 2.1.13 pela prova independente de suas cadeias materiais, não mera troca de metadados. Preservam-se parâmetros/custos e limites do fechamento anterior, com deltas explicitados acima. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
