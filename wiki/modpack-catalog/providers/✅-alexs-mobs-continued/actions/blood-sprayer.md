# Blood Sprayer

**✅ Contrato técnico estático certificado — publisher primário 2.1.13 (evidência 2.3.0 preservada) — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Arma de disparo durante uso continuado; o item produz o projétil EntityMosquitoSpit. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemBloodSprayer`, SHA-256 `dc65efcdc2be60b48bf7d1150171477457118c98de5fe81831570da94c9180c5`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/blood_sprayer.json`, SHA-256 `621402388071bc4e5071bcc12db2adcc25745d01971bf105cdd79c15ab638790`, igual entre JARs. Registry ID confirmado: `alexsmobs:blood_sprayer`; aquisição/receita comprovada nos lotes abaixo.

## Histórico de evidências por lote (lacunas intermediárias superadas pelo fechamento)

> As observações de pendência abaixo documentam o estado de cada coleta. O status vigente e a disposição final são definidos na última seção; não interpretar uma lacuna anterior como pendência atual.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9; findAmmo @22; isCreative @28; shrink @44; setDamageValue @58. onUseTick(Level,LivingEntity,ItemStack,int): construtor EntityMosquitoSpit(Level,LivingEntity,boolean) @76, shoot(DDDFF)V @150, gate Level.isClientSide @154, addFreshEntity @163, hurtAndBreak @174. Ramo de munição @192–247 chama findAmmo, isCreative, shrink, addCooldown e stopUsingItem.

getUseDuration(ItemStack) contém 2147483647 @7; não é duração de um projétil. onUseTick contém 10.0f @148 antes de shoot; cooldown literal 20 ticks @236, chamado @238 no ramo de munição. Velocidade efetiva, intervalo entre disparos e fórmula da munição não comprovados.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

LivingEntity é passado ao construtor; não prova owner final de dano. Dano, fonte, hitbox, filtros, alcance, efeitos e persistência do EntityMosquitoSpit pendentes.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. A coleta inicial isolada não constituía certificação nível 2.

Fechar isUsable/findAmmo, cadência e ramo de recarga, dados de munição, registro do item e contrato de EntityMosquitoSpit até hit/settlement.

`static_technical_contract=COMPLETE`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

Registro AMItemRegistry.<clinit> @904–915; lambda$static$19 @11–16 declara durabilidade 100. Receita: 2 blood_sac, 3 nether_brick, 1 mosquito_proboscis → 1. findAmmo(Player) percorre inventário, lambda$static$0 compara BLOOD_SAC; criativo retorna EMPTY. isUsable exige damageValue < maxDamage−1. use inicia uso; se indisponível, munição não vazia é reduzida em 1 e recarga bem-sucedida ou criativo zera desgaste. onUseTick @1–11 exige usable e remainingUseTicks % 2 == 0; cria 1 EntityMosquitoSpit, shoot(view,1.0f,10.0f) @147–150, tenta spawn no servidor (retorno descartado), solicita hurtAndBreak(1) @168–174 sem guard de lado separado nesse trecho. Quando indisponível e usuário Player, tenta recarga de 1 sac, cooldown 20 ticks e reset de dano se criativo/munição, stopUsingItem independentemente do resultado.
EntityMosquitoSpit SHA-256 103a06073f0aff7d2db2802dbac951467f1728adf8a463ce666cafc614107cb5. onEntityHit(EntityHitResult)V, Code SHA-256 10c65b1c5a777b23096243c4aac0001f114b9d0060f928ef7de895098ca2a6fa @1–35: owner LivingEntity solicita **4.0** de dano via DamageSources.mobProjectile(this,owner), resultado descartado. @36–71: se alvo EntityCrimsonMosquito e servidor, incrementa blood level em 1 independentemente de hurt aceito. Sem AOE nessa entrada. tick @143–172 aplica drag 0.9900000095367432 e ΔY−0.05999999865889549 se gravidade habilitada; descarta em água/bolhas, colisão via ProjectileUtil. Alcance derivado da trajetória. Pendências materiais: factory/hitbox do projétil, predicado de colisão e clamp/consumidor de setBloodLevel.

Esta seção registra uma etapa histórica da investigação; o fechamento vigente está no final da ficha. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Autoria e lançamento — evidência reutilizada

EntityMosquitoSpit.shoot(DDDFF)V, Code SHA-256 2345046679ee42cbe0fcac767d7f11e85f24504bbfe2ce33b00859b3f163024a: @11 normaliza direção, @18–64 soma três gaussianas independentes vezes 0.007499999832361937 × dispersão e @71 multiplica por velocidade. canHitEntity(Entity)Z, Code SHA-256 261bbfb0eed7ddb7e93aa0ab6fdbe15af0ad08a183e8973b82c3cd75325fe5be, rejeita spectator, !alive, !pickable; antes de leftOwner rejeita passageiro do mesmo veículo do owner. setShooter @6–17 grava UUID e ID de rede; save/load NBT Owner e LeftOwner. onImpact(HitResult)V separa ENTITY @17 e BLOCK @35. AMCompat.hurtAndBreak converte mão para EquipmentSlot.MAINHAND/OFFHAND e delega a ItemStack.hurtAndBreak; nenhuma cobrança adicional nativa no helper. Pendência: dimensões registradas, clamp do sangue do mosquito e vínculo do predicado em tick.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$12, Code SHA-256 584596c63d0a08831a1a848206c01890d9f2ac64878e2e791721e88749c63ab6, bootstrap #182 liga construtor EntityMosquitoSpit; mosquito_spit MISC, sized(0.5f,0.5f), fireImmune. EntityCrimsonMosquito.defineSynchedData @42–49 inicializa BLOOD_LEVEL=0; setBloodLevel(I)V Code SHA-256 7043e7bae2717f1b95a8a7ff77b484fe08da55a253b4b1528474d920ea99d23a escreve inteiro diretamente @11, sem clamp nesse setter. Incremento no impacto independe de hurt aceito; não inferir limite global da fisiologia do mob. Pendência: handles dos predicados do tick (colisão e noneMatch de bloco).

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Fechamento estático nível 2 — 02/12/2026

Os MethodHandles do tick foram resolvidos no artefato final: #0 REF_invokeVirtual canHitEntity(Entity)Z; #1 REF_invokeVirtual BlockBehaviour$BlockStateBase.isAir()Z; #2 REF_invokeStatic lambda$checkLeftOwner$0(Entity)Z (não spectator e pickable). Antes de leftOwner, checkLeftOwner consulta AABB expandTowards(deltaMovement).inflate(1), retorna false se entidade elegível tem mesmo root vehicle que o owner; sem owner ou sem correspondência retorna true. Tick atualiza leftOwner quando falso. O predicado de colisão exclui spectator, morto, não pickable e, até leftOwner, passageiro do mesmo veículo. noneMatch(isAir) significa **nenhum estado de ar** na AABB, não "colisão com qualquer bloco". Em EntityMosquitoSpit.tick @26–31 liga #0, @101–106 liga #1; @111–138 descarta se noneMatch ou água/bolhas; onHitBlock @16–26 descarta servidor. onEntityHit @32 pede dano 4 e @68 soma sangue sem clamp no setter; não descarta neste método de impacto de entidade. O booleano do construtor (LivingEntity,boolean) é true exceto quando getUsedItemHand=OFF_HAND e mainArm=RIGHT ou MAIN_HAND e mainArm=LEFT. Origem: θ=yHeadRot±60° (true soma 60), raio=getBbWidth/2, x=ownerX−raio×sinθ, z=ownerZ+raio×cosθ, y=eyeY−0.20000000298023224. O vetor de lançamento usa getViewVector(1), normalizado e somado a três gaussianas independentes ×0.007499999832361937×dispersão; escala final pela velocidade solicitada. Cadência de 2 ticks de uso elegível (10 tentativas/s a 20 TPS, não hits/s), velocidade solicitada 1.0 e dispersão 10.0. Sem duração/alcance máximo próprio fixado nessa cadeia; host, trajetória e colisão determinam término. Dano após mitigação, aceitação do spawn e desgaste efetivo são QA física, não novos parâmetros do provider.

Sete campos comprovados no escopo causal da ação: identidade, comportamento, parâmetros, targeting, custos, integração observável e validação. Mana/escola/nível de spell e escalonamento próprio não aplicáveis à ação nativa de item; não presumir modificadores externos. Config implantada, aceitação física de efeitos, mutadores e implementação de perks continuam fora desta certificação. Evidências: [dossiê e artefato SHA-exato](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md), [ledger](../../../meta/PERK-READY-CERTIFICATIONS.json). `STATIC_TECHNICAL_CATALOG_ONLY`; `SHA_EXACT_BINARY_BEHAVIOR`; `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED` (runtime), `provider_universe_closed=false`.

## ✅ Reancoragem primária 2.1.13 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. A evidência 2.3.0 permanece separada; versão física atual não inferida.

Classfile SHA-256: ItemBloodSprayer dc65efcdc2be60b48bf7d1150171477457118c98de5fe81831570da94c9180c5; EntityMosquitoSpit 103a06073f0aff7d2db2802dbac951467f1728adf8a463ce666cafc614107cb5; EntityCrimsonMosquito d88f2fb4652969695bfd573e4e2e05e31daa60ca2d513af33860298fb1aceb9c.

Item registry @904–915, bootstrap114 → factory $19; entity registry @219–230 bootstrap206 → factory $12, nested #181 → EntityMosquitoSpit.<init>(EntityType,Level), sized 0.5×0.5, fireImmune. Corpos do item, projétil e consumidor blood level iguais, incluindo predicados/handles. 4 de dano solicitado, recarga/munição, desgaste e cadência preservados.

CI 47685366215 / job 146195559160 SUCCESS / artifact 16003330039; ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, last-gaps.json SHA-256 f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Recalculados nesta sessão; confronto consumers.json 2.3.0 artifact 15666579488 e closure.json artifact 15675140022. Comparação local das instruções usando opcode e operandos/símbolos resolvidos; invokedynamic resolvido para MethodHandle/descritor, não apenas índice CP. As 43 entradas de recursos retidas são iguais (conteúdo e hashes). Todos os métodos de registry selecionados têm projeção resolvida igual; não afirmar igualdade do registry inteiro. 25 métodos comuns AMCompat iguais por projeção simbólica. 7 classes Item principais byte-idênticas; Stink Ray delta explícito. Não inferir igualdade de outros métodos ou runtime.

Ação já certificada em 2.3.0; o certificado vigente passa a 2.1.13 pela prova independente de suas cadeias materiais, não mera troca de metadados. Preservam-se parâmetros/custos e limites do fechamento anterior, com deltas explicitados acima. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
