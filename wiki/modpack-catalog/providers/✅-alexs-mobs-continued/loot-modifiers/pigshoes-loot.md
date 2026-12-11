# Pigshoes Loot

**⚠️ Contrato técnico estático N2 parcial — 11/12/2026.** NO_MUTATION; fail-closed.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 / NeoForge 21.1.250. Modlist #021, publisher SHA1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. ID positivo `alexsmobs:pigshoes`; `com.github.alexthe666.alexsmobs.misc.PigshoesLootModifier` class SHA256 `f4d38a7115246404dca0bfa23cedf570c04b842d79105f91dab2dbcf12201f2b`. `AMLootRegistry.<clinit>()V` Code `daf5000d84c202e17f1d717c15326067f98f870d52da1288ed7fb436880dfa31`, DeferredRegister GLOBAL_LOOT_MODIFIER_SERIALIZERS, supplier CODEC. Recurso `data/alexsmobs/loot_modifiers/pigshoes.json` SHA256 `66cf0cd7d8ca677001dfe5754b8a171edc9b538bcf8e4b3594236803f26d3bc7`; lista global `data/neoforge/loot_modifiers/global_loot_modifiers.json` SHA256 `805fe2516510270dded99020cdb602455c85a9ff763eb5bcbeb5027cdc7a091a`, replace false, quatro entradas. Objeto de produção de loot distinto de uso do item obtido; não duplicar a ação de combate ou entidade.

## Comportamento, targeting, parâmetros e custo

Targeting do recurso stock: condições neoforge:loot_table_id para minecraft:gameplay/piglin_bartering. `<init>(LootItemCondition[])V` Code `d0a756208de283f5ee13be92ed8d36495cf01816117649a71cab43c6a9e99feb`: condições retidas, AMPlatform.orConditions gera predicado. `apply(ObjectArrayList,LootContext)ObjectArrayList` Code `dbb9dfcf7b13e452a402b1483e25bec0dfed1a3d6ad2d540178dc835aa5b344b`: predicado true delega doApply, false devolve lista. `doApply(ObjectArrayList,LootContext)ObjectArrayList` Code `e1ccf571b901362794fed734a5aee1d7fe796905fdda6f84c556ebcf3f821f8f`: AMConfig.addLootToChests; nextFloat convertido a double <= AMConfig.tusklinShoesBarteringChance (dcmpg/ifgt) adiciona uma Pigshoes; sem substituição nem novo pagamento. Não aproximar a chance discreta como igualdade exata à configuração. Preserva lista e adiciona item quando gate passa. Sem mana, cooldown, cast ou dano próprios; custos do evento originário são host/loot table. Não garante resultado físico ou ausência de outros modificadores.

## Integração e limites

Boundary observável: condições de loot, parâmetros/configuração, RNG e append na lista. Ainda não demonstrado o despacho host/registro completo e a implementação de orConditions; `AMLootModifiers.resolve` possui caminho alternativo de appender por identidade de LootTable, não assumir que ambos executem ou que haja duplicação. Defaults/configuração efetiva e, quando aplicável, helpers de ferramenta/encantamento devem ser distinguidos. Nenhum hook mutador homologado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `provider_universe_closed=false`.

## Evidência reproduzível

Run [48707862462](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48707862462) SUCCESS, HEAD `4d3aaa4fd289d7a4a631ddb8993c3a492b350480`, artifact 16485071259 ZIP SHA256 `cb4ca56ad91aea2cb86d67fc88f8b67fb0d50c464ab894d6b6bd1e25f117fa1c`, interoperability-followup.json SHA256 `a874b805f7c89225b27e666f26e62f189cdf271d66c2d56968199c5588bd2b2a`, grupo `loot_dispense_fuel_disposition`. Host artifact 16484281924 ZIP `435e22375066acc9add5c61a82bb8518fc6b5b5ae5c3a3885be565e8fcb0dc7e`, host-followup.json `a3719fd9716c4e3e7716c5b3b8f4d1db3eb3047b6aa2e8a618bf63ef4a649dfc`. ZIPs e JSONs recalculados; comparação com digest Actions. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado. Próxima coleta: despacho NeoForge, predicado, defaults e helpers relevantes.
