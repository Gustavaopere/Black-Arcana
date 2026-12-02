# Pocket Sand

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Ação de disparo de areia com munição. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemPocketSand`, SHA-256 `c5111257dbe0bcaeb8f116b1cc4881fc591c714d7ea37e547e80999570bdfa5b`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/pocket_sand.json`, SHA-256 `ef1580ed1a564112edb3f2dba76cec7fd7c7a8e222a82191cd8bb1988c01a8a7`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): findAmmo @9; teste isCreative @15 e construção de ItemStack(Items.SAND) @28 no ramo criativo. Gate não-cliente @34–37 e munição não vazia @42–45. Constrói EntitySandShot(Level,LivingEntity,boolean) @163; getViewVector @170, shoot(DDDFF)V @196, tentativa addFreshEntity @209. Depois solicita addCooldown @219, shrink @225 e hurtAndBreak @236.

shoot recebe os dois floats literais 1.2f @192 e 11.0f @194 após componentes do vetor de visão. São argumentos de lançamento, não prova de velocidade final, dano ou raio. Valor do cooldown e quantidades dos custos não retidos na projeção.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

Projétil recebe o jogador no construtor; resolve hit e consequências fora deste método. Dano, status, duração, alcance e atribuição final não demonstrados.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Inspecionar EntitySandShot e findAmmo, limites da munição, parâmetros exatos de cooldown/durabilidade e registry.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @1408–1419; lambda$static$55 @11–17 durabilidade 220. Receita: 3 itens minecraft:sand, 5 leather, 1 guster_eye → 1. findAmmo percorre inventário, lambda$static$0 usa ItemTags.SAND. Criativo retorna EMPTY e use cria stack temporário Items.SAND. use @33–45 exige servidor e munição não vazia; shoot(view,1.2f,11.0f) @192–196, 1 tentativa de spawn @209 (resultado descartado), cooldown **2 ticks** @218–219, shrink(1) @224–225 e desgaste 1 @230–236. ITEM_USED @239–247 também ocorre fora do ramo de disparo.
EntitySandShot SHA-256 9bf13306f598dec90a048e94da41f2672671202c642f92d5809d4537d04e1245. onEntityHit(EntityHitResult)V Code SHA-256 e0e7988a84e8c7dc356f791c5b70838bbbefcf12cea0f65f7664d02b161723e5: owner LivingEntity → solicita **2.5** de dano mobProjectile @28–31; owner Player e alvo LivingEntity → BLINDNESS **100 ticks**, amplifier 0, ambient=true, visible=false @63–74, independente de hurt aceito. Sem AOE nessa entrada. canHitEntity exclui spectator, morto, não pickable e antes de leftOwner passageiro do mesmo veículo; owner UUID/ID, NBT Owner/LeftOwner. tick @214–239 ProjectileUtil/onImpact; @247–291 descarte em ramo de bloco ou água/bolhas; @332–377 drag 0.9900000095367432 e ΔY−0.029999999329447746 incondicional, seguido de mesma contribuição adicional se !isNoGravity. Não reduzir a uma única gravidade −0.03. Pendências: factory/hitbox, bootstrap do predicado e lançamento por mão.

Esta seção complementa as lacunas anteriores; preserva o estado parcial da 2.3.0. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$42, Code SHA-256 96c0b4d904f1a0588e6eeb51036934796d1ada7174b65744439a781e2b6b65f0, bootstrap #152 liga EntitySandShot; alexsmobs:sand_shot MISC sized(0.95f,0.65f), fireImmune. defineSynchedData Code SHA-256 b170ad569b923e434f2d53447bb5fd3c5f9ff0d4c8485fffa9919efd737d0cf7 inicializa VARIANT=0 @1–8. Dimensão registrada não é raio de cegueira. Pendência: handles dos predicados e seleção mão/variante.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).
