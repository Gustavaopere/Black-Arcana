# Shield Of The Deep

**✅ Contrato técnico estático certificado — publisher primário 2.1.13 (evidência 2.3.0 preservada) — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Item defensivo de guarda mantida. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemShieldOfTheDeep`, SHA-256 `20cafb069b339e5cc3c912f7f1352f8e615319322c0ea2d990c6b3879f5c6c78`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/shield_of_the_deep.json`, SHA-256 `77fc308316915b5563be3c0dc4cca4f6c0902d842b0171f721abdbc31823f7da`, igual entre JARs. Registry ID confirmado: `alexsmobs:shield_of_the_deep`; aquisição e receita demonstradas nos lotes abaixo.

## Histórico de evidências por lote

> As pendências intermediárias abaixo refletem o estado de cada coleta. O fechamento vigente está na última seção.

## Ativação, efeitos, parâmetros e custos

use(Level,Player,InteractionHand): startUsingItem @9, AMCompat.consume @14. getUseDuration(ItemStack) retorna literal 72000 (2 instruções; ldc @0). Overload com LivingEntity delega @2.

72000 ticks corresponde à duração declarada de uso, não duração garantida de proteção. Nenhum dano, mitigação numérica ou cooldown confirmado nestes métodos de entrada.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

Consumo de durabilidade, lógica de bloqueio, callbacks de dano, efeitos de ataque, direção/ângulo, eventual knockback e integração com combate não verificados. Não inferir proteção além do host.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. A coleta inicial isolada não constituía certificação nível 2.

Localizar consumers de shield/guard e atributos, propriedades de registro e tag de reparo; verificar reação a ataques e custo efetivo.

`static_technical_contract=COMPLETE`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @1968–1979; lambda$static$95 @11–29 durabilidade **400**, UNCOMMON e repairableWith("shield_of_the_deep"). Receita: 3 serrated_shark_tooth, 3 prismarine_bricks, 1 heart_of_the_sea, 2 shark_tooth → 1. ItemShieldOfTheDeep estende Item, não ShieldItem; construtor delega AMCompat.shieldProperties(Properties). canPerformAction(ItemStack,ItemAbility)Z Code SHA-256 7dbd3f0ce4394da0b6a2ab52a2312b7fcf4ac814fddd479b73b337382aa5e7ba retorna DEFAULT_SHIELD_ACTIONS.contains(ability). getUseAnimation=BLOCK, duração 72000 ticks; use inicia uso e retorna consume. isValidRepairItem aceita SERRATED_SHARK_TOOTH ou super.isValidRepairItem. Sem custo de mana/cooldown próprio nessa entrada. Pendência material: shieldProperties e consumidor efetivo de bloqueio host, mitigação/ângulo/desgaste/efeito reativo não inferidos da animação.

Esta seção registra uma etapa histórica da investigação; o fechamento vigente está no final da ficha. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

AMCompat.shieldProperties(Item.Properties)Item.Properties, Code SHA-256 f99858239d4e38fd12a7d76d1d7ffce3bd311a43bc78a96befa18329790f7b28, retorna o argumento (aload_0/areturn). Nenhuma propriedade defensiva adicional criada nesse método. Uso BLOCK e DEFAULT_SHIELD_ACTIONS são comprovados; não inferir mitigação/ângulo/espinhos. Pendência: consumidores que referenciam SHIELD_OF_THE_DEEP e fronteira defensiva do host.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

### Efeito defensivo próprio localizado

ServerEvents.onLivingAttack(LivingIncomingDamageEvent)V @0–70 exige useItem não vazio, source não nulo com getEntity não nulo, item exato SHIELD_OF_THE_DEEP e source.getEntity instanceof LivingEntity. Não exige bloqueio aceito/ângulo nesta entrada. @73–139: atacante a distância<=4 e sem efeito EXSANGUINATION recebe pedido de MobEffectInstance(AMEffectRegistry.EXSANGUINATION,60 ticks,amplifier 2); descarta resultado e marca flag. @140–179: se defensor isInWaterOrBubble, setAirSupply(min(maxAirSupply,airSupply+150)) e marca flag; @180–203, se qualquer ramo marcou flag, solicita 1 desgaste ao escudo na mão de uso, uma vez por evento. Não cancela ou reduz explicitamente dano no método. Ambas as condições coexistem sem desgaste duplo. Não presumir que EXSANGUINATION seja um valor de dano sem inspecionar consumidor do efeito. Mantida parcial até fechar efeito EXSANGUINATION e fronteira defensiva material do host, não QA de integração.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Fechamento estático nível 2 — reação defensiva própria do provider

EffectExsanguination SHA-256 8943a9af7d445578bda267a45a6cca48ad0fbb1f4cfbeea03f12e64ca79184f4 (byte-idêntico 2.1.13/2.3.0). AMEffectRegistry.<clinit> @262–273 registra alexsmobs:exsanguination; bootstrap #14 liga lambda$static$14()MobEffect, Code SHA-256 e27aefb5034de868cb3a201c3a2c229a494f8a78890b8fafa74738e4fe4ea778, instancia EffectExsanguination. Categoria HARMFUL, cor 15552849, lastDuration inicial -1. shouldApplyEffectTickThisTick(II)Z Code SHA-256 4bb75b2ba2d5de3269b77f988b5c8cc66696f0c1b39e03dc268263a919f427ca @2 escreve duration em lastDuration, retorna duration>0 && duration%20==0; não usa amplifier na cadência. applyEffectTick(LivingEntity,I)Z Code SHA-256 5790bc4f7b2f07997d39f258a0956635b00bfc03286c353c3029fcffb2ffaae1 @1–26 solicita dano DamageSources.magic() de float(min(amplifier+1,round(lastDuration/20.0f))), descarta booleano; @30–70 emite três partículas DAMAGE_INDICATOR e retorna true. Não atribui owner do escudo ao DamageSource. Para duração 60 e amplifier 2, se o host invocar a sequência 60/40/20 com o campo lastDuration correspondente, solicita 3+2+1=6 pontos antes de mitigação; não é garantia de três hits nem total físico. lastDuration é campo de instância do MobEffect, não estado por alvo; não presumir segurança de interleaving, ordem ou concorrência além da projeção. Sem AOE própria. O efeito também é solicitado por EntityFrilledShark.tick @224–255 após hurt aceito; documentado como consumidor compartilhado, não novo cast do escudo. A identidade independente do status merece disposição em inventário de efeitos futuro; não somar automaticamente ao recorte de ações.

ServerEvents.onLivingAttack Code SHA-256 0d1f8d92b4b1b4ba0edbd355a679cbfce276233f95385d11ce7572403a304126: os gates/alcance/duração/ar/desgaste da seção anterior confirmados; não requer bloqueio aceito no callback, nem cancela/modifica valor de dano recebido explicitamente. Typed census detecta também ClientProxy/renderer (apresentação), AMItemRegistry (registro), AMEffectRegistry (registro), EffectExsanguination e FrilledShark (efeito compartilhado), sem outra reação própria de escudo demonstrada no recorte. Bloqueio genérico, ângulo, mitigação e aceitação do dano pertencem à autoridade padrão do host NeoForge/Minecraft; esta ficha certifica propriedades e **efeito especial nativo do provider**, não uma reprodução do algoritmo genérico de shield ou garantia de bloqueio. Sem coeficiente adicional próprio comprovado. Mana/escola/nível não aplicáveis; durabilidade e custo adicional explicitados. Nível 2 concluído para a ação do provider; mutação e QA física separados. STATIC_TECHNICAL_CATALOG_ONLY / SHA_EXACT_BINARY_BEHAVIOR / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Reancoragem primária 2.1.13 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. A evidência 2.3.0 permanece separada; versão física atual não inferida.

Classfile SHA-256: ItemShieldOfTheDeep 20cafb069b339e5cc3c912f7f1352f8e615319322c0ea2d990c6b3879f5c6c78; EffectExsanguination 8943a9af7d445578bda267a45a6cca48ad0fbb1f4cfbeea03f12e64ca79184f4.

Item registry @1968–1979 bootstrap190 → factory $95. ServerEvents.onLivingAttack 90 instruções, Code SHA-256 0d1f8d92b4b1b4ba0edbd355a679cbfce276233f95385d11ce7572403a304126; projeção resolvida igual em closure.json dos dois publishers. 60 ticks amp2 Exsanguination, raio/condição do atacante, ar+150 clamp maxAirSupply e desgaste 1 permanecem; efeito reativo e host shield separados. AMCompat.shieldProperties, consume e hurtAndBreak resolvidos também no publisher antigo.

CI 47685366215 / job 146195559160 SUCCESS / artifact 16003330039; ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, last-gaps.json SHA-256 f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Recalculados nesta sessão; confronto consumers.json 2.3.0 artifact 15666579488 e closure.json artifact 15675140022. Comparação local das instruções usando opcode e operandos/símbolos resolvidos; invokedynamic resolvido para MethodHandle/descritor, não apenas índice CP. As 43 entradas de recursos retidas são iguais (conteúdo e hashes). Todos os métodos de registry selecionados têm projeção resolvida igual; não afirmar igualdade do registry inteiro. 25 métodos comuns AMCompat iguais por projeção simbólica. 7 classes Item principais byte-idênticas; Stink Ray delta explícito. Não inferir igualdade de outros métodos ou runtime.

Ação já certificada em 2.3.0; o certificado vigente passa a 2.1.13 pela prova independente de suas cadeias materiais, não mera troca de metadados. Preservam-se parâmetros/custos e limites do fechamento anterior, com deltas explicitados acima. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
