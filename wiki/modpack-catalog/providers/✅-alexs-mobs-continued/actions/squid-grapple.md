# Squid Grapple

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Ação de mobilidade por lançamento de gancho. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemSquidGrapple`, SHA-256 `c9dc65836377f49c7c78bd064dcf34f46eaec9dc675194255912b26620aa6ec5`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/squid_grapple.json`, SHA-256 `239aac549de5a0661e0d3aef4161fe92358537ddaadc786214ee45fb798ae05e`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9. onUseTick tem uma instrução. releaseUsing delega a releaseUsingImpl @6. O impl consulta isFallFlying @1, gate lado @56–59, constrói EntitySquidGrapple @134; vetor de visão @141; getPowerForTime(I)F @165, shoot(DDDFF)V @172; setXRot/YRot @181/190; addFreshEntity @203; hurtAndBreak @214; SquidGrappleUtil.onFireHook(LivingEntity,UUID)I @223.

Duração declarada 72000 ticks. O lançamento usa getPowerForTime(I)F e literal 3.0f @168; a fórmula de power e limite real de alcance ainda não demonstrados. Durabilidade é solicitada, custo numérico não retido.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

A associação de UUID do gancho e LivingEntity em onFireHook é um ponto causal real; não prova ownership/persistência final. Acoplamento, tração, cancelamento, descarte e filtros dependem dos consumidores.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Fechar getPowerForTime, EntitySquidGrapple, SquidGrappleUtil e estados de ligação/tração/custo.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @2276–2287; lambda$static$117 @11–23 durabilidade 450. Receita: 3 lost_tentacle, 3 copper_ingot, 1 crossbow → 1. releaseUsingImpl retorna se isFallFlying; servidor cria gancho, t=duração−remaining, shoot(view,3p,1) @165–172, desgaste 1 e onFireHook(owner,UUID) @203–223. getPowerForTime(I)F Code SHA-256 7f270963a28cea2629fe89328356104abf60345659a8f918c76b91c2e8422466: f=t/20.0f; p=min(1,(f²+3f)/4), sem clamp inferior próprio.
EntitySquidGrapple SHA-256 16410f6c6fec39e93ddd6ae8931a41fd45d94a46f6e84856c9b9c5941354db41. onImpact @6–55 ancora bloco somente servidor se sem stuck position, zera velocidade, grava posição/facing. tick Code SHA-256 cb2651ec2bbe76fd5a92fde5fe2d5f46f83ac2bc08fdca00b4ba3fd00228a6ba: dono ausente/morto → descarte servidor; agachar marca retirada; retirada limpa âncora, aproxima do olho−0.2Y se distância>1.2000000476837158 e ticksWithdrawing<200, velocidade 1.2 e drag 0.99, senão descarta. Voo drag 0.99 e gravidade −0.10000000149011612 se habilitada; âncora centro+0.55×normal. Tração @788–956 com owner e distância>2: c=1 para não-LivingEntity, senão 1−min(1,0.3330000042915344×sqrt(xxa²+yya²+zza²)); Δv_owner=0.2c×normalize(hookPos−(ownerX,ownerY+eyeHeight/2,ownerZ)); zera fallDistance se !onGround. Bloco air marca retirada. Sem dano/teleporte nessa cadeia.
SquidGrappleUtil SHA-256 18cf9c16b1478552aa785fd011f59674c5a1dbb6e1ee27efd4c043aa02b0ff99 usa quatro chaves SquidGrappleHook1..4AlexsMobs em Citadel; onFireHook seleciona índice, gancho anterior vivo marca withdrawing, grava novo UUID. NBT OwnerUUID. Pendências: política exata de slot cheio, defaults dos campos synced e dimensão registrada.

Esta seção complementa as lacunas anteriores; preserva o estado parcial da 2.3.0. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Política de quatro slots — evidência reutilizada

SquidGrappleUtil.getAnyNullHooks(LivingEntity)I (Code SHA-256 03037077f4cab918d428bc638ebb92cc388a05564a7c924fedfd546784a5bdc5) testa slots 0..3 em ordem, retorna o primeiro sem chave ou cujo UUID não resolve, caso contrário -1. getFirstAvailableHookIndex(LivingEntity)I (7f760769a0bf81afd4e01cf1b5487c0077d489c14853f673deca3357796b23fe) retorna esse índice; sem vazio, retorna getHookCount se <4; caso contrário lê LastSquidGrappleHookAlexsMobs, grava (índice+1)%4 e retorna índice anterior. onFireHook @42–56 marca gancho anterior resolvido/não removido como withdrawing, depois @63–68 grava novo UUID. Não é limite rígido de quatro entidades existentes simultaneamente: substituído pode permanecer em retirada. EntitySquidGrapple.<init>(EntityType,Level) inicializa ticksWithdrawing=0; save/load próprio guarda OwnerUUID, não a posição de âncora ou contador de retirada nesses métodos. Pendências: dimensão registrada e defaults synced; reentrada/recarga em jogo pertence a QA.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$92, bootstrap #102 liga EntitySquidGrapple, alexsmobs:squid_grapple MISC sized(0.5f,0.5f), fireImmune. defineSynchedData Code SHA-256 b2bb111976f1ae1f5740cdaa8982b70112751ce8f8f560837b0de9a9018fbc4a: OWNER_UUID vazio, ATTACHED_FACE=DOWN, ATTACHED_POS vazio, WITHDRAWING=false. shoot(DDDFF)V Code SHA-256 47554e1f292d470a88c21d7a2401987ba04a19f8a08d70bb9aecdd43b866b469 normaliza direção e soma ruído gaussiano por eixo ×0.007499999832361937×dispersão antes de escalar pela velocidade. onImpact @5–58 exige servidor, hit BLOCK, âncora ausente; sem efeito em hit ENTITY. lambda$tick$0 retorna false. tick @470–500 noneMatch da AABB e !isInWater pode zerar movimento; chunk ausente no servidor descarta. Pendência restrita: ligação dos dois MethodHandles do tick, especialmente predicado de bloco.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).
