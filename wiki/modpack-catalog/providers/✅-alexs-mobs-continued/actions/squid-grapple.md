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
