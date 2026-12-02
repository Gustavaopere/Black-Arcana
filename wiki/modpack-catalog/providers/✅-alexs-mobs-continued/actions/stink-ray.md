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
