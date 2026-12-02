# Vine Lasso

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Ação de lançamento de laço para captura/restrição, com consumidor de entidade ainda em análise. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemVineLasso`, SHA-256 `6990ae77f89e61c69525092dfae38d178b5fd26abe356f3ed1133c435ec76332`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/vine_lasso.json`, SHA-256 `446d58ca5098992f3c47c792e21c1df993ddd48a9c01fd83884de8d34dbecf66`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9. releaseUsing delega @6. releaseUsingImpl verifica isClientSide @1–4, constrói EntityVineLasso(Level,LivingEntity) @69, getViewVector @76, getPowerForTime(I)F @100, shoot(DDDFF)V @104, addFreshEntity @117 e shrink @123.

Duração declarada 72000 ticks. onUseTick contém literal 7 @2 e som @52, sem prova de cadência completa. Potência depende de getPowerForTime(I)F; quantidade de consumo não retida na projeção.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

LivingEntity passado ao construtor; captura, filtros de entidade, persistência, alcance, duração do controle, soltura e recuperação do laço são desconhecidos.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Fechar EntityVineLasso, getPowerForTime, comportamento de inventoryTick, persistência/recuperação, targeting, custo/registro.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @2122–2133; lambda$static$106 @11–15 stacksTo(1). Receita: 4 vine, 2 shed_snake_skin, 1 lead → 1. releaseUsingImpl servidor, f=(duração−remaining)/20.0f, p=min(1,(f²+2f)/3), shoot(view,p,1) @100–104, tenta spawn e shrink(1) @122–123 sem gate criativo observado. Sem cooldown/mana próprios.
EntityVineLasso SHA-256 551d37712a7a1a41e23be316e73f63a345210b3d8cd0f532db40c9625a7d42f6. onEntityHit(EntityHitResult)V Code SHA-256 16b9a529adc1d648f84a62fa3d6b3cfc1cc537e9f7336098916e19a768b9af21: owner LivingEntity e target LivingEntity distinto, sem hasLassoData → remove(DISCARDED) e VineLassoUtil.lassoTo(owner,target) @1–64; sem hurt. onHitBlock servidor removeAndAddToInventory, tick também recupera; NBT Owner/LeftOwner.
VineLassoUtil SHA-256 c05a5451b46f9b5560a34ad348dd709b10a34cee823c3bbf88ad2b3fcee2faa9; lassoTo usa Citadel tag LassoOwnerAlexsMobs, LassoOwnerIDAlexsMobs, LassoRemovedAlexsMobs, LassoSentPacketAlexsMobs; grava e envia PropertiesMessage servidor. tickLasso Code SHA-256 08aa6eb2588b9e1f55c7505aeac43d8986bdc57ba53ea03818f86a3f710986a7: vínculo resolvido, Mob com distância>3 moveTo(owner,1.0), senão stop; distância>10 adiciona tração ao LivingEntity laçado, diferenças de posição/copySign/coeficiente 0.4, eixo Y tratamento específico para Player. Não é teleporte/paralisia. Pendências: fórmula integral de puxão, removeAndAddToInventory, soltura, ligação/side em onLivingUpdate e geometria registrada.

Esta seção complementa as lacunas anteriores; preserva o estado parcial da 2.3.0. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Tração, autoria e devolução — evidência reutilizada

VineLassoUtil.tickLasso(LivingEntity)V, Code SHA-256 08aa6eb2588b9e1f55c7505aeac43d8986bdc57ba53ea03818f86a3f710986a7 @129–232: para distância d>10, q_i=(pos_owner_i−pos_laçado_i)/d, Δv_i=copySign(0.4×q_i²,q_i); eixo Y=0 se laçado Player. Soma ao movimento existente. Não equivale a vetor linear normalizado ×0.4. getLassoedTo (a341fbc272187fd07b6aa98086871ebca8eea585ccead3e9271e66bbe0b81ded) retorna null se LassoRemovedAlexsMobs; cliente tenta ID e fallback player UUID; ServerLevel resolve UUID e atualiza ID. ServerEvents.onLivingUpdate(LivingEntity)V @992 testa hasLassoData, @999 chama tickLasso. Não há gate de lado local nesse par; não inferir autoridade global pela classe.

EntityVineLasso.removeAndAddToInventory()V (f154197cfb5a9eb62be7923da62fb553fdbb763d96bb946adb41861d3837758b) cria stack do registro VINE_LASSO; se projétil não removido, tenta Player.addItem; se owner não Player ou addItem false chama AMCompat.spawnAtLocation @51; depois remove(DISCARDED) @59 inclusive se já removido. Não repetir devolução em adapter. Pendência: consumidores que removem o vínculo, helper spawnAtLocation e dimensão registrada.
