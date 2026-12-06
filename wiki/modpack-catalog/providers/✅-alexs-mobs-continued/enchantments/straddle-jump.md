# Straddle Jump

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; evidência 2.3.0 preservada.** Encantamento independente, não novo cast.

## Identidade e parâmetros declarativos

`alexsmobs:straddle_jump`; AMEnchantmentRegistry.<clinit> @0–5; key(String) no registry ENCHANTMENT; classfile SHA-256 `668a1ca58fafdfeb015d49ee21433d4c981efe22db5bfbc658fbe2bdced09bd4`. JSON data/alexsmobs/enchantment/straddle_jump.json SHA-256 `bd5fe9233f3d9bfbfaf75bd988bc370dc52f9fa29f0a54df0e605f7992f42c69`; max_level3, weight10, anvil_cost1, min_cost4+5/level, max_cost28+6/level; supported_items #alexsmobs:straddleboard_enchantable; slot mainhand; sem campo effects. Custos são declarativos do host (incremento por nível acima de 1), não XP de cast.

## Consumidor nativo

EntityStraddleboard.handleStartJump(int): hasImpulse=true, se canJump, jumpFor=5+trunc(input×(0.075f+0.05f×level)); trunc cast int Java. Não é fórmula de altura. Falta consumidor de jumpFor e canJump.

## Lacuna material histórica (tratada na revisão abaixo)

Fechar getEnchant, conteúdo da tag suportada e gates/consumidores específicos do veículo; não inferir parâmetros do host.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Revisão N2 primária 2.1.13 — 06/12/2026

Publisher `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`.

### Identidade

alexsmobs:straddle_jump; registro e JSON SHA-exatos iguais nos publishers; EntityStraddleboard SHA-256 fef46eed6191b19786f2a89837a81a65b5b6e9bee23b804a0feee612c1eebf13.

### Comportamento nativo

handleStartJump(I)V seta hasImpulse=true; se canJump(), jumpFor=5+(int)(input*(0.075f+0.05f*level)). canJump() delega isOnLava(): FluidTags.LAVA no getOnPos e ausência de lava em BlockPos.containing(x,y+0.4000000059604645,z). tick decrementa jumpFor positivo antes do movimento. tickMovement calcula Y base 0 na superfície, 0.1f dentro da lava, -1f caso contrário; se jumpFor>0 soma f+f*1.0f, f=min(1,jumpFor/5f). Atribui velocidade vertical, não altura.

### Parâmetros

max_level3, weight10, anvil_cost1, min=4+5*(level-1), max=28+6*(level-1). Horizontal: delta anterior*0.9750000238418579 + (-sin(yRot*0.017453292f),0,cos(...))*min(boardForwards,1). tick @385–442 move(SELF,delta), multiplica delta por 0.05f se água/bolha ou chão, senão 0.98f. onPlayerJump(I)V no-op; input vem do host, não presumir faixa/clamp.

### Targeting

Nível lido da stack via getEnchant/AMCompat.enchantLevel. Tag publisher #alexsmobs:straddleboard_enchantable, replace=false, alexsmobs:straddleboard, SHA-256 cf346bf03e78a6a39cebb774a766a6e284123888ff21360ddcb303868b0d4876. Gate da superfície de lava, não qualquer montaria.

### Custos

Custos declarativos host; nenhum débito por salto demonstrado no callback. Custos do veículo separados.

### Boundary de integração

Leitura de nível, canJump, handleStartJump e tickMovement observáveis. jumpFor não persistido pelo NBT próprio verificado. Não duplicar salto/movimento; altura, duração física, aceitação e hook não homologados.

### Validação

handleStartJump code SHA-256 57004b6e4cdbb111dca297fbe0e4f9a863a3e2cbe30858132b960016e961ba36; canJump e0a14024bd6a8fda775a1b0b496aea8446101595110b45855f3a19ac260a1d19; isOnLava f4b4fe3130b701000704dbbad58d5e096718542db10211b59e099ae5a670f07a; tickMovement d376ad7b7a0330dc06e8baf970ab4f5247aa7ea0db12acd010cb6033bd1a86c5.

CI 47598868027 (artifact 15967068079) e 47685366215 / job 146195559160 SUCCESS (artifact 16003330039); remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee, old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b, last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c, old-consumers.json 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6. SHA recalculados. Prova independente 2.3.0 preservada.

NO_MUTATION / fail-closed; universe não fechado.
