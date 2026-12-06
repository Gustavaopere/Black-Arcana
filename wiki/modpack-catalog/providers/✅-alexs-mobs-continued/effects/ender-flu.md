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
