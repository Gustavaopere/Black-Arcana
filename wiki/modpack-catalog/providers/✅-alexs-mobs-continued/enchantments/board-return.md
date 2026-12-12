# Board Return

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; prova 2.3.0 preservada.** Encantamento independente, não novo cast.

## Identidade e parâmetros declarativos

`alexsmobs:board_return`; AMEnchantmentRegistry.<clinit> @24–29; key(String) no registry ENCHANTMENT; classfile SHA-256 `668a1ca58fafdfeb015d49ee21433d4c981efe22db5bfbc658fbe2bdced09bd4`. JSON data/alexsmobs/enchantment/board_return.json SHA-256 `a6832f0a272d587b769fd4e8370b82f8f45720f78fe97c0800552fda9f679cb6`; max_level1, weight5, anvil_cost2, min_cost18+6/level, max_cost21+10/level; supported_items #alexsmobs:straddleboard_enchantable; slot mainhand; sem campo effects. Custos são declarativos do host (incremento por nível acima de 1), não XP de cast.

## Consumidor nativo

EntityStraddleboard.tick @115–204: removeIn<=0 no servidor, getEnchant>0: returnToPlayer!=null tenta addItem(getItemBoard()); falso gera drop, null não gera drop nesse ramo. Sem encantamento drop. discard. @495–498 captura controlador atual em returnToPlayer. Não afirmar retorno universal ou ausência de perda.

## Lacuna material histórica

Complementada na seção de fechamento N2 abaixo. Limites de host e QA continuam explícitos.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Minecraft 1.21.1 / NeoForge 21.1.250 (modlist) / Java 21. Publisher 2.3.0 anterior permanece evidência separada; não afirmar estado físico atual.

### Identidade

AMEnchantmentRegistry.<clinit> @24–29, class SHA-256 668a1ca58fafdfeb015d49ee21433d4c981efe22db5bfbc658fbe2bdced09bd4. JSON board_return SHA-256 a6832f0a272d587b769fd4e8370b82f8f45720f78fe97c0800552fda9f679cb6. Ambos idênticos nos dois publishers. Tag supported_items #alexsmobs:straddleboard_enchantable, recurso SHA-256 cf346bf03e78a6a39cebb774a766a6e284123888ff21360ddcb303868b0d4876, replace=false, valor alexsmobs:straddleboard; não inferir extensões datapack.

### Comportamento e cadeia causal

EntityStraddleboard.hurt(DamageSource,F)Z @0–44: se AMCompat.isInvulnerableTo retorna true, retorna false; caso contrário no servidor e !isRemoved solicita REMOVE_SOON=true, retorna true; cliente/removido também retorna true, sem a escrita nesse ramo. onSyncedDataUpdated(EntityDataAccessor)V @5–17 se accessor REMOVE_SOON, removeIn=5. tick @60–114 se REMOVE_SOON true decrementa removeIn e roda animação; @115–204 se removeIn<=0 no servidor, zera contador e consulta nível. Nível>0 e returnToPlayer!=null: tenta Player.addItem(getItemBoard()), drop iff retorno false; nível>0 e referência null: não solicita drop; nível<=0: solicita drop. Quando flag drop true chama AMCompat.spawnAtLocation(this,getItemStack().copy()) e descarta retorno; depois discard() independentemente do retorno de addItem/drop. Não garantir retorno ou perda zero.

### Parâmetros

Max level 1, weight5, anvil_cost2, min_cost 18+6*(level−1), max 21+10*(level−1), slot mainhand; execução testa >0 sem escala. Contador inicial 5 após atualização de REMOVE_SOON, decremento por tick; não inferir temporização exata na rede. tick @89–112 calcula rotação sin(removeIn*0.3f*π)*50. Não é teleport, summon ou multiplicação de itens.

### Targeting

getControllingPlayer() retorna primeiro Player entre passageiros ou null. tick servidor @482–498 atualiza returnToPlayer para esse Player. Não é UUID de dono, não é necessariamente quem criou o board. ITEMSTACK vem de SynchedEntityData; getItemBoard delega getItemStack; getEnchant(ResourceKey) chama AMCompat.enchantLevel(key,stack,level) → enchantHolder via registryAccess/registryOrThrow(ENCHANTMENT)/getHolderOrThrow → EnchantmentHelper.getItemEnchantmentLevel. Nível é da stack do veículo, não do jogador.

### Custos e estado

Custos declarativos do JSON pertencem ao host de encantamentos, não há mana ou custo adicional do retorno. O efeito move a stack para inventário ou solicita drop dependendo de retorno host; não tentar restituição suplementar. NBT BoardStack gravado se stack não vazia via AMCompat.saveInto e carregado via AMCompat.loadItem/setItemStack; também IsDefColor e Color. returnToPlayer, removeIn e jumpFor não são escritos nesses métodos de persistência; returnToPlayer é referência em memória.

### Integração e limites

EntityStraddleboard SHA-256 fef46eed6191b19786f2a89837a81a65b5b6e9bee23b804a0feee612c1eebf13 em ambos. tick Code c60b5302856d4f0a9bab58ca5f2dd3d634fd9a7e777dd977b3cbad5132105045; hurt 5f2a227daa373a985bbfef1e9a0f00c586f68105f5a7a31a214d1b61c913caa9; onSyncedDataUpdated 734f97e48a69b6fd156d62bcb27bb1bf2fd6af1081053b7f2f26e2bcead74120; getEnchant 171c7c391079672bb835e62a8effe24d8b3a1647bcf37f9f82ee05724e16e498. AMCompat.spawnAtLocation(Entity,ItemStack) Code 00e30c59ccc5cf3936f3a5e627a5c7e8974551ea2b07c8a49991bf989244ad3d igual nos dois no report.json; consumers.json 2.3.0 resolve delegação a Entity.spawnAtLocation(ItemStack). AMCompat.isInvulnerableTo Code 693c51ac3680873442b6900ae10c555bfbb9e04e7851648ed25166f7db9d6afb igual nos dois; não inferir lista de fontes imunes. N2 do settlement do encantamento condicionado ao gatilho REMOVE_SOON, não de toda a física/vida do veículo ou garantias host de inserção/drop. NO_MUTATION.

### Evidência reproduzível

CI 47598868027 / job 145922217631 SUCCESS / artifact 15967068079; ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. ZIP e membros recalculados nesta sessão; confronto com independent.json 2.3.0 (15962321343) e report.json/consumers.json (15666579488) para helpers. Reprodução no auditor existente docs/qa/alexsmobs_230_differential.py --remaining-output e --old-independent-output.
