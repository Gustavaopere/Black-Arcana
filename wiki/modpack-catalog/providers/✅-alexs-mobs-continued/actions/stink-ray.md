# Stink Ray

**✅ Contrato técnico estático certificado — publisher primário 2.1.13 (evidência 2.3.0 preservada) — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Arma de disparo com preparação e recarga, produz EntityFart. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemStinkRay`, SHA-256 `9745ea5697e4b34eb2bd7735345e35f40a7908f91c3787350cb9907a52ab9255`. Classfile 2.1.13 tinha SHA-256 `500d7143e223a9b90dfd0e85de11596fb58489ba7a4f506d869f3ab1812a4572`; diferença comprovada. Recurso de receita `data/alexsmobs/recipe/stink_ray.json`, SHA-256 `376846af7d68d3c19848ae82295100fc8fa6252f208dae5fb7c3f528a0e4e313`, igual entre JARs. Registry ID confirmado: `alexsmobs:stink_ray`; aquisição/receita comprovada nos lotes abaixo.

## Histórico de evidências por lote (lacunas intermediárias superadas pelo fechamento)

> As observações de pendência abaixo documentam o estado de cada coleta. O status vigente e a disposição final são definidos na última seção; não interpretar uma lacuna anterior como pendência atual.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9, findAmmo @22, isCreative @28, shrink @44, addItem @62; no ramo de falha de addItem (@65), AMCompat.drop @72 (na 2.1.13 era Player.drop direto). releaseUsing delega @6. releaseUsingImpl: isUsable @14–17, teste de preparo literal 10 @32–34, construtor EntityFart @99, shoot(DDDFF)V @191, isClientSide @195, addFreshEntity @204, hurtAndBreak @215.

getUseDuration contém 72000 @7. Limiar de preparação usa 10 e desvia se menor; duração efetiva e fórmula completa precisam confirmação. Constantes 0.2f @178, 0.4f @185 e 10.0f @189 na preparação de shoot; não converter em dano, velocidade final ou área sem fluxo completo.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

LivingEntity passado ao construtor. Efeito e targeting da nuvem/projétil, tipo de dano, tempo de vida, owner final e persistência pendentes. Mudança material de chamada da recarga deve ser verificada no helper.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. A coleta inicial isolada não constituía certificação nível 2.

Fechar AMCompat.drop, isUsable/findAmmo, EntityFart (tick/impacto/efeitos), custo/registro e durabilidade; não transportar sem revalidação.

`static_technical_contract=COMPLETE`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @2668–2679; lambda$static$145 @11–15 durabilidade **5**. Receita: 2 stink_bottle, 3 itens c:ingots/iron, 1 hopper → 1. isUsable exige damageValue<maxDamage−1; findAmmo criativo cria stack STINK_BOTTLE, demais percorrem inventário. use inicia uso, se indisponível consome 1 frasco, tenta devolver GLASS_BOTTLE, se addItem falha AMCompat.drop @72, zera dano. Helper drop Code SHA-256 b7c07afb62c85eb617137c990c69a1c99ff9c7e28eddb14f611958483917a5ad apenas delega Player.drop(stack,boolean), confirma equivalência da chamada alterada. releaseUsingImpl exige Player, usable, t≥10 ticks; f=t/20.0f, p=min(1,(f²+2f)/3); shoot(view,0.2+0.4p,10.0f) @178–191, spawn servidor e desgaste 1. Sem cooldown próprio.
EntityFart SHA-256 fff72706d654d535dd80cc1adbf4836e32fc99018a9a0389bcbaa598595379f2. onEntityHit(EntityHitResult)V Code SHA-256 10295a719d13f257c6ce1b3ae560a5449e8c231e7ca5466067a25d976201b15c: alvo LivingEntity recebe CONFUSION **300 ticks**, amplifier 0 @17–35; sem hurt direto. @97–218 consulta Mob em AABB do alvo inflada 15 blocos, não esfera; exclui mesma entidade/ID/UUID, alianças em ambos sentidos; alvo IHurtableMultipart pula mobs. Elegíveis recebem setLastHurtByMob(alvo) e setTarget(alvo); não é CONFUSION em toda AOE nem garantia de ataque. tick @16–36 impactos, drag 0.949999988079071d, descarte tickCount>30 e colisão em bloco; sem gravidade aplicada nesse tick. Pendências: dimensão registrada, bootstrap do predicado, lado/owner/leftOwner no efeito.

Esta seção registra uma etapa histórica da investigação; o fechamento vigente está no final da ficha. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$111, Code SHA-256 4d0f11ccc691dcde828dc7008eb3757a578fb4945edfe177f9908583783bf98f, bootstrap #83 liga EntityFart, alexsmobs:fart MISC sized(0.7f,0.3f), fireImmune. setShooter @6–17 grava UUID/ID; getShooter resolve UUID em ServerLevel, senão ID não zero ou null; NBT Owner/LeftOwner. canHitEntity rejeita spectator, !alive, !pickable, e antes de leftOwner passageiro do mesmo veículo do owner. tick não chama checkLeftOwner nem altera leftOwner; onEntityHit não exige owner ou gate de lado local. Não transportar atualização de outros projéteis. Pendência: associação do handle #0 e default/caminhos de leftOwner.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Fechamento estático nível 2 — 02/12/2026

EntityFart.tick @11–16 liga bootstrap #0 REF_invokeVirtual canHitEntity(Entity)Z. #1 liga lambda$checkLeftOwner$0 (não spectator e pickable) dentro de checkLeftOwner; porém tick NÃO chama checkLeftOwner, construtores não escrevem leftOwner (default boolean false), readAdditionalSaveData @29 carrega LeftOwner e addAdditionalSaveData o grava. Assim não presumir que projétil passa automaticamente a atingir mesmo veículo. O booleano do construtor (LivingEntity,boolean) é true exceto quando getUsedItemHand=OFF_HAND e mainArm=RIGHT ou MAIN_HAND e mainArm=LEFT. Origem: θ=yHeadRot±60° (true soma 60), raio=getBbWidth/2, x=ownerX−raio×sinθ, z=ownerZ+raio×cosθ, y=eyeY−0.20000000298023224. O vetor de lançamento usa getViewVector(1), normalizado e somado a três gaussianas independentes ×0.007499999832361937×dispersão; escala final pela velocidade solicitada. Preparação mínima 10 ticks, p=min(1,(f²+2f)/3), f=t/20; shoot(view,0.2+0.4p,10), sem dano direto no impacto. O impacto de entidade não remove projétil, não exige owner nem guard de lado local; pode solicitar efeitos múltiplas vezes em ticks distintos, sem afirmar aceitação. onHitBlock remove @4, tick drag 0.949999988079071 e descarta quando tickCount>30, sem gravidade própria nesse tick. CONFUSION 300 ticks amplifier 0 no alvo vivo; AABB do alvo inflada 15 para redirecionar mobs não aliados, não para aplicar CONFUSION em área; exclusions acima. Efeitos reais/IA permanecem autoridade dos mobs/host.

Sete campos comprovados no escopo causal da ação: identidade, comportamento, parâmetros, targeting, custos, integração observável e validação. Mana/escola/nível de spell e escalonamento próprio não aplicáveis à ação nativa de item; não presumir modificadores externos. Config implantada, aceitação física de efeitos, mutadores e implementação de perks continuam fora desta certificação. Evidências: [dossiê e artefato SHA-exato](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md), [ledger](../../../meta/PERK-READY-CERTIFICATIONS.json). `STATIC_TECHNICAL_CATALOG_ONLY`; `SHA_EXACT_BINARY_BEHAVIOR`; `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED` (runtime), `provider_universe_closed=false`.

## ✅ Reancoragem primária 2.1.13 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. A evidência 2.3.0 permanece separada; versão física atual não inferida.

Classfile SHA-256: ItemStinkRay 2.1.13 500d7143e223a9b90dfd0e85de11596fb58489ba7a4f506d869f3ab1812a4572 (2.3.0 9745ea5697e4b34eb2bd7735345e35f40a7908f91c3787350cb9907a52ab9255); EntityFart fff72706d654d535dd80cc1adbf4836e32fc99018a9a0389bcbaa598595379f2.

Item registry @2668–2679 bootstrap240 → factory $145; entity registry @1902–1913 bootstrap305 → factory $111, nested #82 → EntityFart.<init>(EntityType,Level), 0.7×0.3 fireImmune. 12 métodos selecionados: 11 iguais; único delta use @72: 2.1.13 chama Player.drop(ItemStack,Z) diretamente; 2.3.0 chama AMCompat.drop, cuja implementação @0–6 carrega os mesmos três argumentos, invokevirtual Player.drop e areturn. Flag false, tentativa após addItem false, shrink e reset mantidos. Não inferir drop aceito. Entidade e demais parâmetros idênticos.

CI 47685366215 / job 146195559160 SUCCESS / artifact 16003330039; ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, last-gaps.json SHA-256 f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Recalculados nesta sessão; confronto consumers.json 2.3.0 artifact 15666579488 e closure.json artifact 15675140022. Comparação local das instruções usando opcode e operandos/símbolos resolvidos; invokedynamic resolvido para MethodHandle/descritor, não apenas índice CP. As 43 entradas de recursos retidas são iguais (conteúdo e hashes). Todos os métodos de registry selecionados têm projeção resolvida igual; não afirmar igualdade do registry inteiro. 25 métodos comuns AMCompat iguais por projeção simbólica. 7 classes Item principais byte-idênticas; Stink Ray delta explícito. Não inferir igualdade de outros métodos ou runtime.

Ação já certificada em 2.3.0; o certificado vigente passa a 2.1.13 pela prova independente de suas cadeias materiais, não mera troca de metadados. Preservam-se parâmetros/custos e limites do fechamento anterior, com deltas explicitados acima. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
