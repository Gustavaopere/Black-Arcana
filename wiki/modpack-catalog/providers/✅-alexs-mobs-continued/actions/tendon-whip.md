# Tendon Whip

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Arma corpo a corpo com comportamento adicional ligado ao acerto. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemTendonWhip`, SHA-256 `7d0ce3e97d7470f064fa7d340f0105d0d0c7afb943ab2fdc5863c47670a5249c`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/tendon_whip.json`, SHA-256 `29e4a1682fecbc1c48b43dd13fe612bed97c8959178ff903737682629caaa2fb`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

hurtEnemy(ItemStack,LivingEntity,LivingEntity)Z possui 12 instruções, chama launchTendonsAt(ItemStack,LivingEntity,Entity)Z @4 e depois SwordItem.hurtEnemy(ItemStack,LivingEntity,LivingEntity)Z @12. O primeiro é um seam nativo concreto, não hook mutador homologado.

O método de entrada não fecha dano, multiplicador, número/alcance dos tendões, cooldown ou desgaste. Não presumir que cada tendão represente um cast ou hit aceito.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

Consumidor launchTendonsAt ainda não analisado; seleção de alvos, cadeia, owner, dano secundário, eventos e descarte precisam prova.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Inspecionar launchTendonsAt, suas entidades e handlers, regras de hit/escala/custos e atributos registrados; manter deduplicação de procs.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.
