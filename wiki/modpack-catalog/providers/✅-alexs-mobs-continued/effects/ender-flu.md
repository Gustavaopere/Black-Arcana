# Ender Flu

**✅ Contrato técnico estático N2 certificado — publisher primário 2.1.13.** Prova 2.3.0 abaixo preservada como histórica. MobEffect independente, não novo cast.

## Identidade

`alexsmobs:ender_flu`; AMEffectRegistry.<clinit> @194–205; factory $10; `com.github.alexthe666.alexsmobs.effect.EffectEnderFlu`, classfile SHA-256 `7e90f5b313db2cd524c47afdb74c403ba54464250ad7dea9cdefbf75191da570`.

## Comportamento, parâmetros, targeting e produtores

HARMFUL; callback terminal lastDuration==1, n=amplifier+1; solicita 10n magic e n criações Enderiophage, copyPosition/onSpawnFromEffect/setSkinForDimension; servidor setStandardFleeTime e spawn. rideTick @426–606: nextInt(3)==0 e !isMissingEye; ausente aplica 12000 ticks amp0; presente preserva duração, remove/reaplica min(amp+1,4). AMItemRegistry factory $102: nutrition6 saturation0.3, chance0.15, duração12000. ServerEvents.onItemUseLast chorus fruit chance1/3 remove; Endergrade.mobInteract com ENDERGRADE_BREEDABLES consome1 salvo creative, cura8 e remove.

## Lacuna material histórica (superada pelo fechamento 2.1.13 abaixo)

Fechar gates externos de rideTick, registro do alimento e tags, ServerEvents.interactWithEntity e helpers de spawn; não garantir spawn aceito, atribuição de dano ou ausência de outras rotas. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE_PERK_READY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Complemento primário 2.1.13 — gates e inicialização do spawn

Publisher primário 2.1.13: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Minecraft 1.21.1, NeoForge. Modlist documentada; não afirmar fingerprint físico atual. Preservar prova 2.3.0 como histórica.

EntityEnderiophage SHA-256 2eda36e5d547a3a71c45327a71273f0c0d3e9900fc992fcb3e342d87d36c1533; rideTick Code a4f5372896e341e66bdad00675a67c54acdb28a0178a751ff1543c3439885ae3 @0–63 encerra se veículo morto (stopRiding), senão tick e exige passageiro/veículo LivingEntity; @222–243 removeVehicle se Player creative; não há retorno imediato nesse ramo. @248–325 server-side, attachTime>15; damage=6 se health>0.2f*maxHealth, senão 1; se health>=1.5 exige AMCompat.hurt aceito, abaixo disso salta pedido de dano. @426–606 nextInt(3)==0 e !isMissingEye no ramo de infecção, cria ou reescreve Ender Flu; @606–637 heal5, gameEvent, som e setMissingEye(true). isMissingEye Code 833e29b9bb08012b6e377971c118846bbdc7eb264211406c7cb866f8caeaf3e9 lê SynchedEntityData. onSpawnFromEffect Code f48ff058f140fd59a3322df4d474dbd03637d9082bc96dd9211db4952c05e0b8 seta prevEnderiophageScale e phageScale=0.2f; setSkinForDimension Code f5927d0bec905e4c40a3a35fa16d9e46221da8465543f5f871518575d0e64d10 Nether→2, Overworld→1, demais→0; setStandardFleeTime Code aac09dd701ea62a9585083cdff8d3bf848df700f9d97cf2e216ca212d72a6cb7 escreve fleeAfterStealTime=20. Não garantir spawn/efeito aceito. Restam ID do alimento, tag/rotas de remoção e discriminação completa dos ramos; PARTIAL.

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.

## Fechamento causal N2 — 06/12/2026

**identity:** alexsmobs:ender_flu; AMEffectRegistry.<clinit> @194–205 factory $10. EffectEnderFlu SHA-256 7e90f5b313db2cd524c47afdb74c403ba54464250ad7dea9cdefbf75191da570; HARMFUL, cor 6829738, lastDuration=-1; construtor Code af05b725cb722a207372a1cc10bd38c8c3ad26e3e0a6cebe0324c91e017ff688.

**behavior:** shouldApplyEffectTickThisTick Code 76bf1e1ff37cf30fbc70f5ca57a8f69224558f0312aad34afc7eb99290519490 guarda duration e retorna >0. applyEffectTick Code 2176dcdaefbe62dd4713953ff0162a7a19200538ab61cefbf9fdd9f654ba330f: lastDuration==1, n=amplifier+1, pede dano magic 10*n e n criações Enderiophage (AMEntityRegistry.ENDERIOPHAGE, AMCompat.create Code 06c737309c5e9fdd811e368550d4ea82ea4a34fc8b13428724322a321290cc14 → EntityType.create), copyPosition, onSpawnFromEffect, setSkinForDimension, servidor seta flee e addFreshEntity. Retornos hurt/spawn ignorados. Nenhum caster/owner explicitamente atribuído. lastDuration é campo do efeito, não presumir isolamento por portador. Render: ClientEvents.onPreRenderEntity Code c5afe48a61dff8172c22a3d5d8e0f3d466ee3e2ee02874047629f241dcf6dcaa @466–583 pushPose, Y cos(tickCount*7)*PI*1.20000004768 graus, translate independentes (randFloat−0.5)*0.05; onPostRenderEntity Code c4ff9df76201899e0b540a5d2165e831047f8bbd48a425a4e71166ec768b1282 @0–50 portador elegível não RockyRolling, popPose; apresentação, não dano adicional.

**parameters:** rideTick Code a4f5372896e341e66bdad00675a67c54acdb28a0178a751ff1543c3439885ae3, servidor attachTime>15, damage6 se health>0.2*maxHealth senão1, health>=1.5 exige hurt aceito, abaixo salta pedido. @335 cooldown100; @341–423 EnderMan em ramo separado: missingEye removido, heal5, Blindness400, flee400, flying e angryEnderman; não pede Ender Flu nesse ramo. Outra LivingEntity: nextInt(3)==0 && !isMissingEye, ausente 12000t amp0, presente duração preservada e remove/reaplica min(amp+1,4), heal5/evento/som/setMissingEye(true). onSpawnFromEffect scale0.2, skin Nether2/Overworld1/outros0; fleeAfterStealTime20. Alimento COSMIC_COD factory $102 Code f3b9d5a17ef252c6311163c330274a53ba03c9fe409038d82eb0f9b69e3dc34f, nutrition6, saturation modifier0.3f, chance0.15f, 12000t amp0. AMItemRegistry.<clinit> @2066 cosmic_cod, bootstrap197 @2069 e putstatic @2077, class SHA 739e00a4421a01af6e85d44885c708c618ba5e7ce6ccafd55e749e5b3a293b40.

**targeting:** rideTick exige veículo LivingEntity e passageiro; termina se veículo morto, removeVehicle se Player creative sem retorno imediato nesse ramo. Efeito terminal opera no portador; spawn copia posição. Remoção própria por chorus fruit, ServerEvents.onItemUseLast Code e02752a084d571cbc55a2d9b1c3104a8c1818fc1fa0935ec6102241dd2b40365: finish CHORUS_FRUIT, RAND.nextInt(3)==0 e hasEffect. InteractWithEntity Code f48e52952e34d061f613398d9159ae7aa3f162a84cd0a7269a8ee7c172fa024a: LivingEntity não Player/não Endergrade, status presente, chorus fruit na mão; nextFloat<0.4f pede remove, depois finishUsingItem da cópia; runnable.run após tentativa elegível inclusive falha. Endergrade.mobInteract Code 5c751b15bbdab8d3a06de3346a1f1a70436dcd9657ddf910ba016935591434ff @48–120 tag ENDERGRADE_BREEDABLES e efeito, heal8/remove/SUCCESS. Tag replace=false, minecraft:chorus_fruit, SHA de4d1117a59ba6b9c099e54fff250dc45c043ae3644c2a41c843a601d953baeb.

**costs:** Interação genérica reduz stack em 1 salvo creative, EAT/som vol1 pitch0.5+nextFloat, não condiciona o consumo à cura; Endergrade idem antes de heal8/remove. Alimento e chorus fruit próprio seguem custo do host. Não há custo mana/cast próprio. Não duplicar consumo/efeito.

**integration:** Wrappers ServerEvents.onInteractWithEntity Code 685686b38c063850afb9f9b977e242938b5e495cf1f110794c6b413004601fad e onInteractWithEntitySpecific Code e0dc8f07cfdf605d55a13fb4df074235b34ffda69ce92205cc10565db20eff37; lambdas setCanceled(true) e SUCCESS. Não presumir exclusão de dispatch duplo ou guarda de lado que não aparece no método. Limites de host: aceitação, combinação de efeitos, consumo de alimento, spawn, dano efetivo e evento físico. NO_MUTATION.

**validation:** CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code. old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e9c; --old-consumer-output; prova primária retida.

Escopo: contrato estático individual; não certifica universo integral, runtime, mutação, hook ou QA física. `NO_MUTATION`.
