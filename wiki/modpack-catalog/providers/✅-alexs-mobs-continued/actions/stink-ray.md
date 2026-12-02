# Stink Ray

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Arma de disparo com preparação e recarga, produz EntityFart. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemStinkRay`, SHA-256 `9745ea5697e4b34eb2bd7735345e35f40a7908f91c3787350cb9907a52ab9255`. Classfile 2.1.13 tinha SHA-256 `500d7143e223a9b90dfd0e85de11596fb58489ba7a4f506d869f3ab1812a4572`; diferença comprovada. Recurso de receita `data/alexsmobs/recipe/stink_ray.json`, SHA-256 `376846af7d68d3c19848ae82295100fc8fa6252f208dae5fb7c3f528a0e4e313`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9, findAmmo @22, isCreative @28, shrink @44, addItem @62; no ramo de falha de addItem (@65), AMCompat.drop @72 (na 2.1.13 era Player.drop direto). releaseUsing delega @6. releaseUsingImpl: isUsable @14–17, teste de preparo literal 10 @32–34, construtor EntityFart @99, shoot(DDDFF)V @191, isClientSide @195, addFreshEntity @204, hurtAndBreak @215.

getUseDuration contém 72000 @7. Limiar de preparação usa 10 e desvia se menor; duração efetiva e fórmula completa precisam confirmação. Constantes 0.2f @178, 0.4f @185 e 10.0f @189 na preparação de shoot; não converter em dano, velocidade final ou área sem fluxo completo.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

LivingEntity passado ao construtor. Efeito e targeting da nuvem/projétil, tipo de dano, tempo de vida, owner final e persistência pendentes. Mudança material de chamada da recarga deve ser verificada no helper.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Fechar AMCompat.drop, isUsable/findAmmo, EntityFart (tick/impacto/efeitos), custo/registro e durabilidade; não transportar sem revalidação.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @2668–2679; lambda$static$145 @11–15 durabilidade **5**. Receita: 2 stink_bottle, 3 itens c:ingots/iron, 1 hopper → 1. isUsable exige damageValue<maxDamage−1; findAmmo criativo cria stack STINK_BOTTLE, demais percorrem inventário. use inicia uso, se indisponível consome 1 frasco, tenta devolver GLASS_BOTTLE, se addItem falha AMCompat.drop @72, zera dano. Helper drop Code SHA-256 b7c07afb62c85eb617137c990c69a1c99ff9c7e28eddb14f611958483917a5ad apenas delega Player.drop(stack,boolean), confirma equivalência da chamada alterada. releaseUsingImpl exige Player, usable, t≥10 ticks; f=t/20.0f, p=min(1,(f²+2f)/3); shoot(view,0.2+0.4p,10.0f) @178–191, spawn servidor e desgaste 1. Sem cooldown próprio.
EntityFart SHA-256 fff72706d654d535dd80cc1adbf4836e32fc99018a9a0389bcbaa598595379f2. onEntityHit(EntityHitResult)V Code SHA-256 10295a719d13f257c6ce1b3ae560a5449e8c231e7ca5466067a25d976201b15c: alvo LivingEntity recebe CONFUSION **300 ticks**, amplifier 0 @17–35; sem hurt direto. @97–218 consulta Mob em AABB do alvo inflada 15 blocos, não esfera; exclui mesma entidade/ID/UUID, alianças em ambos sentidos; alvo IHurtableMultipart pula mobs. Elegíveis recebem setLastHurtByMob(alvo) e setTarget(alvo); não é CONFUSION em toda AOE nem garantia de ataque. tick @16–36 impactos, drag 0.949999988079071d, descarte tickCount>30 e colisão em bloco; sem gravidade aplicada nesse tick. Pendências: dimensão registrada, bootstrap do predicado, lado/owner/leftOwner no efeito.

Esta seção complementa as lacunas anteriores; preserva o estado parcial da 2.3.0. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$111, Code SHA-256 4d0f11ccc691dcde828dc7008eb3757a578fb4945edfe177f9908583783bf98f, bootstrap #83 liga EntityFart, alexsmobs:fart MISC sized(0.7f,0.3f), fireImmune. setShooter @6–17 grava UUID/ID; getShooter resolve UUID em ServerLevel, senão ID não zero ou null; NBT Owner/LeftOwner. canHitEntity rejeita spectator, !alive, !pickable, e antes de leftOwner passageiro do mesmo veículo do owner. tick não chama checkLeftOwner nem altera leftOwner; onEntityHit não exige owner ou gate de lado local. Não transportar atualização de outros projéteis. Pendência: associação do handle #0 e default/caminhos de leftOwner.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).
