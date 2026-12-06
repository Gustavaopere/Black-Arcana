# Lavawax

**✅ Contrato técnico estático certificado — publishers 2.1.13 e 2.3.0 (provas separadas).** Encantamento independente, não novo cast.

## Identidade e parâmetros declarativos

`alexsmobs:lavawax`; AMEnchantmentRegistry.<clinit> @8–13; key(String) no registry ENCHANTMENT; classfile SHA-256 `668a1ca58fafdfeb015d49ee21433d4c981efe22db5bfbc658fbe2bdced09bd4`. JSON data/alexsmobs/enchantment/lavawax.json SHA-256 `a3b4e0d81208e1e5995e4fda4cdcffd19ec9c6661588c204ff931a13d2409b8e`; max_level1, weight5, anvil_cost2, min_cost18+6/level, max_cost21+10/level; supported_items #alexsmobs:straddleboard_enchantable; slot mainhand; sem campo effects. Custos são declarativos do host (incremento por nível acima de 1), não XP de cast.

## Consumidor nativo

EntityStraddleboard.tick @482–559: controlador Player, tickCount%50==0, getEnchant>0; solicita FIRE_RESISTANCE 100 ticks amp0, ambient true, visible false. clearFire é outro ramo; não atribuir ao encantamento.

## Lacuna material

Lacuna fechada na seção abaixo. Não inferir parâmetros do host.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 — 05/12/2026

Publisher primário 2.1.13, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Registro, JSON e classfile AMEnchantmentRegistry idênticos nos dois publishers; tag `data/alexsmobs/tags/item/straddleboard_enchantable.json`, SHA-256 `cf346bf03e78a6a39cebb774a766a6e284123888ff21360ddcb303868b0d4876`, replace=false, único valor próprio alexsmobs:straddleboard (extensões pack não presumidas).

EntityStraddleboard class SHA-256 `fef46eed6191b19786f2a89837a81a65b5b6e9bee23b804a0feee612c1eebf13` igual. getEnchant(ResourceKey)I Code `171c7c391079672bb835e62a8effe24d8b3a1647bcf37f9f82ee05724e16e498` lê getItemBoard → getItemStack → SynchedEntityData.ITEMSTACK; AMCompat.enchantLevel(ResourceKey,ItemStack,LevelReader)I Code `07a520f3caf2ed7f54b37222999e95bdb5f2e9632deebecb282d9337fe630df8`, chama enchantHolder (Code `e9ae56e42869c5996caf5a6fc8b7173f76761f560ce8c066cc86f9d1168bc9d6`), registryAccess → registryOrThrow(ENCHANTMENT) → getHolderOrThrow; delega EnchantmentHelper.getItemEnchantmentLevel. Helpers e símbolos iguais. Sem lookup por nome de UI ou encantamentos do passageiro.

getControllingPlayer()Player Code `ddedcfd916a46b4500de8c7ded22726aef869c046b35c06cf2cc5e5719a3498a` retorna primeiro Player em getPassengers, ou null. tick()V Code `c60b5302856d4f0a9bab58ca5f2dd3d634fd9a7e777dd977b3cbad5132105045`, @207–219 lookup controlador e gate !isClientSide @385; @482–559, Player, tickCount % 50 == 0, level > 0, addEffect(FIRE_RESISTANCE,100,0,true,false), boolean descartado. Sem escala por nível acima de 1. O clearFire separado @560–580 exige remainingFireTicks>0 e extinguishTimer=0, não level de Lavawax. Não atribuir ao encantamento nem prometer imunidade contínua.

ITEMSTACK sincronizada nasce stack STRADDLEBOARD; save `BoardStack` via AMCompat.saveInto e load via AMCompat.loadItem/setItemStack quando presente. Persistência/aceitação host, não recomputar nível ou chamar segundo addEffect. Custo declarativo do JSON não equivale a mana/XP por tick. NO_MUTATION.

CI 47596734222 / job 145915367503 SUCCESS / artifact 15965670524; ZIP SHA-256 dc779351e07146a3322ef755ea1d792389939a97d9e1036d4c257e326f1aad58; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; confronto com independent.json 2.3.0 (artifact 15962321343).
