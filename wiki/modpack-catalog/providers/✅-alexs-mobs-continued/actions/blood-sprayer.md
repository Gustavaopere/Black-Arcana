# Blood Sprayer

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Arma de disparo durante uso continuado; o item produz o projétil EntityMosquitoSpit. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemBloodSprayer`, SHA-256 `dc65efcdc2be60b48bf7d1150171477457118c98de5fe81831570da94c9180c5`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/blood_sprayer.json`, SHA-256 `621402388071bc4e5071bcc12db2adcc25745d01971bf105cdd79c15ab638790`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9; findAmmo @22; isCreative @28; shrink @44; setDamageValue @58. onUseTick(Level,LivingEntity,ItemStack,int): construtor EntityMosquitoSpit(Level,LivingEntity,boolean) @76, shoot(DDDFF)V @150, gate Level.isClientSide @154, addFreshEntity @163, hurtAndBreak @174. Ramo de munição @192–247 chama findAmmo, isCreative, shrink, addCooldown e stopUsingItem.

getUseDuration(ItemStack) contém 2147483647 @7; não é duração de um projétil. onUseTick contém 10.0f @148 antes de shoot; cooldown literal 20 ticks @236, chamado @238 no ramo de munição. Velocidade efetiva, intervalo entre disparos e fórmula da munição não comprovados.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

LivingEntity é passado ao construtor; não prova owner final de dano. Dano, fonte, hitbox, filtros, alcance, efeitos e persistência do EntityMosquitoSpit pendentes.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Fechar isUsable/findAmmo, cadência e ramo de recarga, dados de munição, registro do item e contrato de EntityMosquitoSpit até hit/settlement.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.
