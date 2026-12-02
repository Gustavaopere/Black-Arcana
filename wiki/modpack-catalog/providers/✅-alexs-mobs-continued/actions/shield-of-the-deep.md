# Shield Of The Deep

**⚠️ Contrato técnico estático parcial — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Item defensivo de guarda mantida. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemShieldOfTheDeep`, SHA-256 `20cafb069b339e5cc3c912f7f1352f8e615319322c0ea2d990c6b3879f5c6c78`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/shield_of_the_deep.json`, SHA-256 `77fc308316915b5563be3c0dc4cca4f6c0902d842b0171f721abdbc31823f7da`, igual entre JARs. Identidade do registry ID de item e ingredientes: NÃO VERIFICADOS pelo recorte atual; caminho de receita não é prova do registro.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9, AMCompat.consume @14. getUseDuration(ItemStack) retorna literal 72000 (2 instruções; ldc @0). Overload com LivingEntity delega @2.

72000 ticks corresponde à duração declarada de uso, não duração garantida de proteção. Nenhum dano, mitigação numérica ou cooldown confirmado nestes métodos de entrada.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

Consumo de durabilidade, lógica de bloqueio, callbacks de dano, efeitos de ataque, direção/ângulo, eventual knockback e integração com combate não verificados. Não inferir proteção além do host.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. Não constitui certificação nível 2.

Localizar consumers de shield/guard e atributos, propriedades de registro e tag de reparo; verificar reação a ataques e custo efetivo.

`static_technical_contract=PARTIAL`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @1968–1979; lambda$static$95 @11–29 durabilidade **400**, UNCOMMON e repairableWith("shield_of_the_deep"). Receita: 3 serrated_shark_tooth, 3 prismarine_bricks, 1 heart_of_the_sea, 2 shark_tooth → 1. ItemShieldOfTheDeep estende Item, não ShieldItem; construtor delega AMCompat.shieldProperties(Properties). canPerformAction(ItemStack,ItemAbility)Z Code SHA-256 7dbd3f0ce4394da0b6a2ab52a2312b7fcf4ac814fddd479b73b337382aa5e7ba retorna DEFAULT_SHIELD_ACTIONS.contains(ability). getUseAnimation=BLOCK, duração 72000 ticks; use inicia uso e retorna consume. isValidRepairItem aceita SERRATED_SHARK_TOOTH ou super.isValidRepairItem. Sem custo de mana/cooldown próprio nessa entrada. Pendência material: shieldProperties e consumidor efetivo de bloqueio host, mitigação/ângulo/desgaste/efeito reativo não inferidos da animação.

Esta seção complementa as lacunas anteriores; preserva o estado parcial da 2.3.0. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

AMCompat.shieldProperties(Item.Properties)Item.Properties, Code SHA-256 f99858239d4e38fd12a7d76d1d7ffce3bd311a43bc78a96befa18329790f7b28, retorna o argumento (aload_0/areturn). Nenhuma propriedade defensiva adicional criada nesse método. Uso BLOCK e DEFAULT_SHIELD_ACTIONS são comprovados; não inferir mitigação/ângulo/espinhos. Pendência: consumidores que referenciam SHIELD_OF_THE_DEEP e fronteira defensiva do host.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

### Efeito defensivo próprio localizado

ServerEvents.onLivingAttack(LivingIncomingDamageEvent)V @0–70 exige useItem não vazio, source não nulo com getEntity não nulo, item exato SHIELD_OF_THE_DEEP e source.getEntity instanceof LivingEntity. Não exige bloqueio aceito/ângulo nesta entrada. @73–139: atacante a distância<=4 e sem efeito EXSANGUINATION recebe pedido de MobEffectInstance(AMEffectRegistry.EXSANGUINATION,60 ticks,amplifier 2); descarta resultado e marca flag. @140–179: se defensor isInWaterOrBubble, setAirSupply(min(maxAirSupply,airSupply+150)) e marca flag; @180–203, se qualquer ramo marcou flag, solicita 1 desgaste ao escudo na mão de uso, uma vez por evento. Não cancela ou reduz explicitamente dano no método. Ambas as condições coexistem sem desgaste duplo. Não presumir que EXSANGUINATION seja um valor de dano sem inspecionar consumidor do efeito. Mantida parcial até fechar efeito EXSANGUINATION e fronteira defensiva material do host, não QA de integração.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).
