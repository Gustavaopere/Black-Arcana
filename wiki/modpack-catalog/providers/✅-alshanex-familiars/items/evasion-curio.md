# Heart of Ender

**✅ Contrato técnico estático certificado — Alshanex 5.1.**

## Identidade

`alshanex_familiars:evasion_curio`, classe `net/alshanex/alshanex_familiars/item/curios/EvasionCurio`, SHA-256 `f035f148da2a110f1d5f2c952699232b8bd15b631d7bcdfb797c18e7094333c4`; ItemRegistry.<clinit> @337 e factory lambda$static$18. Raridade EPIC, slot ring via SimpleDescriptiveCurio. Publisher e dependências pinados no [dossiê](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Parâmetros e comportamento

Atributo do portador: `COOLDOWN_REDUCTION +0,15 ADD_MULTIPLIED_BASE`. curioTick chama superclass e em tickCount % 100 == 0 verifica entidade não nula, servidor e CurioUtils.isWearingCurio para o item. Busca entidades em AABB do portador inflada em 20 blocos (não esfera), com predicado AbstractSpellCastingPet cujo summoner resolvido é o portador. Gate por pet: HP ≤ maxHP/4. Solicitação nativa: EVASION, 100 ticks, amplifier 2; flags false,false,true. Sem custo de mana declarado neste callback. Aquisição exata e consumidor do efeito no host pendentes.

## Localizadores e integração

- `<init>(Lnet/minecraft/world/item/Item$Properties;)V` code SHA-256 `0c49f8c266dd3f61e9397be2d203492fbfa028309c48060f838d70532fb52ca6`; offsets 2, 5, 8, 11.
- `handleEvasion(Ltop/theillusivec4/curios/api/SlotContext;)V` code SHA-256 `c8f7b1dd0ec5fbd605fb4aed615a2eabc3fcb66a66e59eee1aabbbae21a76805`; offsets 1, 6, 10, 13, 16, 19, 23, 26, 29, 34, 37, 40, 45, 48, 52, 55.
- `curioTick(Ltop/theillusivec4/curios/api/SlotContext;Lnet/minecraft/world/item/ItemStack;)V` code SHA-256 `82ec96090f6b51764ce2c3a89f530ae08f2dcee72e8997c88373dace546a10c2`; offsets 3, 7, 10, 13, 15, 16, 21.
- `addEvasion(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;)V` code SHA-256 `cecf68169d1aa90c0bcc54a350bc83dd358a05bb19e7aaed896e74386dd500b0`; offsets 3, 6, 9, 13, 18, 23, 32, 37, 42, 47, 54, 61, 66, 69, 71, 73, 82, 85, 87, 88, 89, 90, 91, 94, 97, 98.
- `lambda$addEvasion$0(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;)Z` code SHA-256 `2c0185562cf12f8d4b4ff3e1dfdbaaf782830712d107947c7e26e613a612478a`; offsets 1, 4, 8, 13, 16, 20, 24, 27, 30, 31, 34.

A autoridade de efeitos e atributo pertence ao host. Não atribuir Mastery por tick, equip ou aplicação de efeito sem contrato próprio; não homologar hook. [Replay 47596409251](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754). `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Consumidor do host e aquisição — evidência complementar

O host Iron's verifica vítima ServerPlayer ou IMagicEntity no handler de dano; EVASION presente chama EvasionEffect.doEffect, cujo retorno true cancela o evento (@129–151). O handler de impacto também consulta EVASION e cancela impacto quando doEffect retorna true. doEffect exclui cliente, IS_FALL, BYPASSES_INVULNERABILITY e BYPASS_EVASION; subtrai contador sincronizado, remove efeito se contador <0, procura destino por até 24 tentativas, exige noCollision e suporte não-air, solicita teleporte e retorna true mesmo sem destino aceito. onEffectAdded grava amplifier no contador; descrição usa amplifier+1. Falta verificar subtractEvasionHit, gates completos de impacto e refresh do efeito para fechar contagem exata. O cooldown do portador usa a fórmula de [Cracked Hourglass](cracked-hourglass.md).

Loot stock observado: `data/alshanex_familiars/loot_table/chests/end_laboratory/treasure.json`; `data/alshanex_familiars/loot_table/chests/inserts/additional_end_city_loot.json`. Não inferir ativação de inserts. [Localizadores e recursos](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Manter parcial enquanto lacuna material permanecer.

## Complemento de autoridade — replay 47682325633

`io/redspace/ironsspellbooks/capabilities/magic/SyncedSpellData.subtractEvasionHit()V` — class SHA-256 `61e9b148fc62f0ee5513b79264f5874b7dcd3058f9e153bc043b3315995fdf59`; code SHA-256 `e8558e4f483b2e8f48ae9fc718e3f86c597108a92fcd22c9a197eb413b4c97e5`: @2–7 grava contador anterior−1; @11 doSync. `io/redspace/ironsspellbooks/effect/EvasionEffect.onEffectAdded(Lnet/minecraft/world/entity/LivingEntity;I)V` — class SHA-256 `235f92762d631de047bcb331cb6d94e1821ae394374e29e7e7be52e36d9e807d`; code SHA-256 `79d80beabd2a13a91657117daa186b27d8c38dde349fc9456aee19ef60f81472`: @14 inicializa contador com amplifier. Portanto amplifier 2 permite três chamadas aceitas se não houver nova inicialização: 2→1→0→−1, remoção apenas quando negativo. `io/redspace/ironsspellbooks/player/ServerPlayerEvents.onProjectileImpact(Lnet/neoforged/neoforge/event/entity/ProjectileImpactEvent;)V` — class SHA-256 `06bfa4980ac3ec0c6d147d897514c4c289a1619be37ef510b30551e1f4310af8`; code SHA-256 `a52a3992fe1e7243f0237db82b63bc607a2decdbddbe87bef000f429a8b7b4f6`: EntityHitResult, alvo IMagicEntity ou Player @18–37; EVASION presente @42–48; monta indirectMagic(projectile,owner) @53–67 e cancela impacto se doEffect retorna true @70–78. A exclusão IS_FALL/BYPASSES_INVULNERABILITY/BYPASS_EVASION ocorre dentro de doEffect. Tentativa de teleporte exige distância²>4, colisão livre, suporte não-air; o retorno do teleporte é descartado. Ainda falta provar refresh/reaplicação e vínculo do loot insert; não afirmar três esquivas para toda a duração independentemente de outras aplicações.

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success; NO_MUTATION; manter parcial enquanto as lacunas materiais indicadas permanecerem.

## Vínculo positivo dos recursos — replay 47708945519

O modifier chest_loot/end_city_modifier.json (SHA-256 1f304a2d639cfd8ceef907f4d2e8474bbf083bfe6c00ab2b2d093b296440f9b2) é irons_spellbooks:append_loot, condiciona minecraft:chests/end_city_treasure e aponta additional_end_city_loot. Registro global (SHA-256 a72375e00b9a5d856b00d3d78223fcf8f533dac9f3834155c7411d9310ac602d) inclui o modifier. O insert (SHA-256 61c3d3cbb5a52c17db25ce27c3f26aaab95b11762435fa9b5c545ccd6306afbd) tem 1 roll, condição 0,1 e duas entradas item sem peso explícito: evasion_curio e archmage_trinket. End Laboratory treasure (SHA-256 5e9e53bfb95245af97659136db60392511ebd5e07ef90eb7aa7a8550967c55b0) tem pool próprio 1 roll com evasion_curio, chance 0,3. Não confundir probabilidade por pool com chance global. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523). Permanece parcial somente quanto à semântica de refresh/reaplicação do efeito no host, sem assumir reset do contador em toda tentativa de addEffect.

## Complemento SHA-exato — 47897813014

A tag `data/irons_spellbooks/tags/damage_type/bypass_evasion.json`, SHA-256 `fab305f35e3c52bcdb0f7adfce163cb72bcea8fdefca3a37232836d6ad233187`, inclui minecraft:on_fire, wither, freeze, starve, drown, stalagmite, outside_border, out_of_world, dry_out, in_wall; irons_spellbooks:blood_cauldron, heartstop e neoforge:poison opcional. Isso não substitui os outros gates de dano. Refresh/merge de mesma instância continua sem prova exata do motor. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251).

## Complemento — refresh do host 21.1.250

LivingEntity.addEffect(MobEffectInstance,Entity)Z (`1392f459d6eb4e5745b7d971b0deb43948af52984e7ef440909748ffe4c6c5be`) insere instância e chama onEffectAdded @55–81 somente se ausente; update existente @87–103; incoming.onEffectStarted @105–107 mesmo se update false. MobEffectInstance.update (`3a78f4d49785b4657224cc5410bac4642e29b844a26ddfc37a36641a42dde3bf`) com amp igual e duração finita aumenta apenas se nova maior. Assim, refresh amp2 abaixo de 100 ticks leva a 100, sem chamar novamente o onEffectAdded específico que inicializa contador. Falta verificar hierarquia CustomDescriptionMobEffect/onEffectStarted para excluir outro caminho de reset; mantém parcial. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47962920814/job/147129596875), [evidência extraída](../EXACT-5.1-ENGINE-EFFECT-LIFECYCLE.json). Artefato de desenvolvimento NeoForge 21.1.250 gerado para Minecraft 1.21.1; não equivale a verificar a cópia instalada.

## Fechamento — dispatch de refresh e contador (47967685831)

No host Iron's 3.16.4, a hierarquia observada é EvasionEffect → CustomDescriptionMobEffect → MagicMobEffect → MobEffect. Os dois primeiros não sobrescrevem onEffectStarted; MagicMobEffect.onEffectStarted(LivingEntity,I)V, corpo SHA-256 `566936eb3880c62655290af3738b670afaf28223e3c4407ae5ba4f8863e74dcc`, delega @3 ao MobEffect.onEffectStarted, corpo `149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d`, retorno sem ação. Assim o callback @107 de LivingEntity.addEffect não reinicializa o contador, mesmo quando admitido sem mudança de duração. A inicialização ocorre no onEffectAdded específico quando a instância entra no mapa. Para amp2 finito e sem outras aplicações/interferências, a renovação estende a duração até 100 se inferior, sem repor os três usos potenciais; após remoção/expiração, uma nova inserção admitida reinicializa a 2. O cancelamento da expiração por terceiros e efeitos ocultos seguem o host; não inferir garantia de teleporte ou esquiva física. A evidência anterior da aquisição, targeting, custos e consumidor está preservada; as pendências históricas de refresh e loot estão resolvidas.

[Publisher replay 47967685831/job 147145506254](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47967685831/job/147145506254) e [engine job 147145505661](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47967685831/job/147145505661), ambos success. Publisher e motor conforme os hashes e versões já indicados; identidade instalada não verificada, NO_MUTATION, fail-closed, sem QA física.
