# Ender Flu

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:ender_flu`; AMEffectRegistry.<clinit> @194–205; factory $10; `com.github.alexthe666.alexsmobs.effect.EffectEnderFlu`, classfile SHA-256 `7e90f5b313db2cd524c47afdb74c403ba54464250ad7dea9cdefbf75191da570`.

## Comportamento, parâmetros, targeting e produtores

HARMFUL; callback terminal lastDuration==1, n=amplifier+1; solicita 10n magic e n criações Enderiophage, copyPosition/onSpawnFromEffect/setSkinForDimension; servidor setStandardFleeTime e spawn. rideTick @426–606: nextInt(3)==0 e !isMissingEye; ausente aplica 12000 ticks amp0; presente preserva duração, remove/reaplica min(amp+1,4). AMItemRegistry factory $102: nutrition6 saturation0.3, chance0.15, duração12000. ServerEvents.onItemUseLast chorus fruit chance1/3 remove; Endergrade.mobInteract com ENDERGRADE_BREEDABLES consome1 salvo creative, cura8 e remove.

## Lacuna material

Fechar gates externos de rideTick, registro do alimento e tags, ServerEvents.interactWithEntity e helpers de spawn; não garantir spawn aceito, atribuição de dano ou ausência de outras rotas. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Complemento primário 2.1.13 — gates e inicialização do spawn

Publisher primário 2.1.13: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Minecraft 1.21.1, NeoForge. Modlist documentada; não afirmar fingerprint físico atual. Preservar prova 2.3.0 como histórica.

EntityEnderiophage SHA-256 2eda36e5d547a3a71c45327a71273f0c0d3e9900fc992fcb3e342d87d36c1533; rideTick Code a4f5372896e341e66bdad00675a67c54acdb28a0178a751ff1543c3439885ae3 @0–63 encerra se veículo morto (stopRiding), senão tick e exige passageiro/veículo LivingEntity; @222–243 removeVehicle se Player creative; não há retorno imediato nesse ramo. @248–325 server-side, attachTime>15; damage=6 se health>0.2f*maxHealth, senão 1; se health>=1.5 exige AMCompat.hurt aceito, abaixo disso salta pedido de dano. @426–606 nextInt(3)==0 e !isMissingEye no ramo de infecção, cria ou reescreve Ender Flu; @606–637 heal5, gameEvent, som e setMissingEye(true). isMissingEye Code 833e29b9bb08012b6e377971c118846bbdc7eb264211406c7cb866f8caeaf3e9 lê SynchedEntityData. onSpawnFromEffect Code f48ff058f140fd59a3322df4d474dbd03637d9082bc96dd9211db4952c05e0b8 seta prevEnderiophageScale e phageScale=0.2f; setSkinForDimension Code f5927d0bec905e4c40a3a35fa16d9e46221da8465543f5f871518575d0e64d10 Nether→2, Overworld→1, demais→0; setStandardFleeTime Code aac09dd701ea62a9585083cdff8d3bf848df700f9d97cf2e216ca212d72a6cb7 escreve fleeAfterStealTime=20. Não garantir spawn/efeito aceito. Restam ID do alimento, tag/rotas de remoção e discriminação completa dos ramos; PARTIAL.

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.
