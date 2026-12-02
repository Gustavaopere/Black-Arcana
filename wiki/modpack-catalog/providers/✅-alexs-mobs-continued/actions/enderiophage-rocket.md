# Enderiophage Rocket

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Ação de foguete acionada pelo uso do item ou por interação com bloco. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemEnderiophageRocket`, SHA-256 `4fc479c804130e833ea3d75239895c558096e4ef39755559bdcabd643b27ef3e`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/enderiophage_rocket.json`, SHA-256 `0d3e5814e0d979a58badf8074b6e345d82cfb4ad75d846747ea2bee0e0097aff`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): gate isClientSide @15, construtor EntityEnderiophageRocket(Level,ItemStack,LivingEntity) @30, addFreshEntity @33, Abilities.instabuild @41, shrink @50. useOn(UseOnContext): isClientSide @6, construtor alternativo (Level,Entity,double,double,double,ItemStack) @87, addFreshEntity @95, isCreative @103, shrink @111.

useOn tem três operandos 0.15d @49,65,81 na preparação das coordenadas; não são alcance, dano ou velocidade. A criação e consumo são pedidos ao host, não prova de aceitação.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

Caster/entidade e stack são argumentos dos construtores. Efeito, alvo, tempo de voo, propulsão, dano, owner persistente e eventual explosão dependem da classe EntityEnderiophageRocket.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Fechar os dois construtores, targeting, tick/impacto e possíveis efeitos de movimento; demonstrar custo, registry e aquisição.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.
