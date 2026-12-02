# Hemolymph Blaster

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Arma de disparo continuado que cria EntityHemolymph, distinta de Blood Sprayer. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemHemolymphBlaster`, SHA-256 `72a560d5df7ebae66311c1a194283ee22822a10de7049a69b9d1f3fe667ffb96`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/hemolymph_blaster.json`, SHA-256 `8489158ff969d9fb91123319edad6eb3d7f6ca883894b2f6cc1edbf3df9e256b`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9, findAmmo @22, isCreative @28, shrink @44, setDamageValue @58. onUseTick(Level,LivingEntity,ItemStack,int): construtor EntityHemolymph(Level,LivingEntity,boolean) @76; shoot(DDDFF)V @150; isClientSide @154, addFreshEntity @163, hurtAndBreak @174. Ramo de munição: findAmmo @192, isCreative @201, shrink @217, addCooldown @238, stopUsingItem @247.

getUseDuration(ItemStack) contém 2147483647 @7. onUseTick contém 3.0f @148 antes de shoot; cooldown literal 20 ticks @236–238. Não equiparar parâmetros de disparo aos de Blood Sprayer.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

LivingEntity passado ao construtor; dano, fonte, alcance, filtro, efeitos e owner final dependem do projétil EntityHemolymph.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Fechar findAmmo/isUsable e cadência, parâmetros de shoot e impacto, registro/aquisição, condições de consumo e persistência.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.
