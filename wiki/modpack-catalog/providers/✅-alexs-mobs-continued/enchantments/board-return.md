# Board Return

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** Encantamento independente, não novo cast.

## Identidade e parâmetros declarativos

`alexsmobs:board_return`; AMEnchantmentRegistry.<clinit> @24–29; key(String) no registry ENCHANTMENT; classfile SHA-256 `668a1ca58fafdfeb015d49ee21433d4c981efe22db5bfbc658fbe2bdced09bd4`. JSON data/alexsmobs/enchantment/board_return.json SHA-256 `a6832f0a272d587b769fd4e8370b82f8f45720f78fe97c0800552fda9f679cb6`; max_level1, weight5, anvil_cost2, min_cost18+6/level, max_cost21+10/level; supported_items #alexsmobs:straddleboard_enchantable; slot mainhand; sem campo effects. Custos são declarativos do host (incremento por nível acima de 1), não XP de cast.

## Consumidor nativo

EntityStraddleboard.tick @115–204: removeIn<=0 no servidor, getEnchant>0: returnToPlayer!=null tenta addItem(getItemBoard()); falso gera drop, null não gera drop nesse ramo. Sem encantamento drop. discard. @495–498 captura controlador atual em returnToPlayer. Não afirmar retorno universal ou ausência de perda.

## Lacuna material

Fechar getEnchant, conteúdo da tag suportada e gates/consumidores específicos do veículo; não inferir parâmetros do host.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
