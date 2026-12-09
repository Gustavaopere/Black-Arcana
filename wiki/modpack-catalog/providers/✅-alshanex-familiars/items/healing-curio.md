# Holy Water Grail

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:healing_curio`, classe `net/alshanex/alshanex_familiars/item/curios/HealingCurio`, SHA-256 `43fa2d8e1261ba8869bf03c5d8be9a792f5691b98215ae0e0f42aef999208adb`; ItemRegistry.<clinit> @286 e factory lambda$static$15. Raridade UNCOMMON, slot ring via SimpleDescriptiveCurio. Publisher e dependências pinados no [dossiê](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Parâmetros e comportamento

Atributo do portador: `MANA_REGEN +0,05 ADD_MULTIPLIED_BASE`. curioTick chama superclass e em tickCount % 10 == 0 verifica entidade não nula, servidor e CurioUtils.isWearingCurio para o item. Busca entidades em AABB do portador inflada em 20 blocos (não esfera), com predicado AbstractSpellCastingPet cujo summoner resolvido é o portador. Gate por pet: HP < maxHP, dono ServerPlayer e mana ≥5. Solicitação nativa: setMana(max(0,mana−5)), heal(1F), SyncManaPacket por pet elegível; sequência por lista de busca. 5 mana por tentativa elegível, não cast; não garantir cura efetiva além da chamada heal. Aquisição exata e consumidor de MANA_REGEN pendentes.

## Localizadores e integração

- `<init>(Lnet/minecraft/world/item/Item$Properties;)V` code SHA-256 `0c49f8c266dd3f61e9397be2d203492fbfa028309c48060f838d70532fb52ca6`; offsets 2, 5, 8, 11.
- `handleHeal(Ltop/theillusivec4/curios/api/SlotContext;)V` code SHA-256 `c8f7b1dd0ec5fbd605fb4aed615a2eabc3fcb66a66e59eee1aabbbae21a76805`; offsets 1, 6, 10, 13, 16, 19, 23, 26, 29, 34, 37, 40, 45, 48, 52, 55.
- `curioTick(Ltop/theillusivec4/curios/api/SlotContext;Lnet/minecraft/world/item/ItemStack;)V` code SHA-256 `d1240e9b488301669d329f3ad477ab0e5d4a576bb68f998ef496190aac95dc04`; offsets 3, 7, 10, 13, 15, 16, 21.
- `healPets(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;)V` code SHA-256 `f69b5e783b812448180d9e760f972270aa901b61db82e9e207cadfb15a64fee8`; offsets 3, 6, 9, 13, 18, 23, 32, 37, 42, 47, 54, 61, 66, 70, 74, 77, 81, 88, 95, 98, 101, 106, 109, 111, 112, 113, 122, 127, 128, 139, 142, 146, 149.
- `lambda$healPets$0(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;)Z` code SHA-256 `796190db2698573e773345327470f9edc0eb467625bce228dc8fba025fc2c71b`; offsets 1, 4, 8, 13, 16, 20, 24, 27, 30, 31, 34.

A autoridade de efeitos e atributo pertence ao host. Não atribuir Mastery por tick, equip ou aplicação de efeito sem contrato próprio; não homologar hook. [Replay 47596409251](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754). `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Consumidor do host e aquisição — evidência complementar

MagicManager.regenPlayerMana(ServerPlayer,MagicData)Z lê MAX_MANA convertido para int e mana atual; se diferentes, calcula Δ=(float MAX_MANA convertido a int) × MANA_REGEN efetivo × 0,01F × MANA_REGEN_MULTIPLIER (config float), grava clamp(mana+Δ,0,maxMana), retorna true. Config declara default 1,0. Cadência do chamador não selada; não interpretar Δ como mana por tick. O anel debita 5 por pet elegível em seu relógio próprio.

Loot stock observado: `data/alshanex_familiars/loot_table/archaeology/origin_island.json`; `data/alshanex_familiars/loot_table/chests/inserts/additional_priest_house_loot.json`. Não inferir ativação de inserts. [Localizadores e recursos](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Limites desta etapa, complementados abaixo.

## Complemento de autoridade — replay 47682325633

`io/redspace/ironsspellbooks/capabilities/magic/MagicManager.lambda$tick$0(ZLnet/minecraft/world/entity/player/Player;)V` — class SHA-256 `e2d8059c1567df8e9405dfd8b1f4c6e33e8962cfbbb51dd80f7f0967e05e8274`; code SHA-256 `a44401eb7e629fcdd8bb717c433f0178090038e28815858b4fae8ae75625bf36`: ServerPlayer @1–8, flag booleana capturada controla chamada regenPlayerMana @322–332 e envio SyncManaPacket @342–349 quando retorna true. Cadência não dedutível da lambda isolada: falta produtor MagicManager.tick e valor da flag. O débito do anel de 5 por familiar elegível permanece independente da regeneração.

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success; NO_MUTATION; Limites desta etapa, complementados abaixo.

## Fechamento estático — replay 47685863463

`io/redspace/ironsspellbooks/capabilities/magic/MagicManager.tick(Lnet/minecraft/world/level/Level;)V` — class SHA-256 `e2d8059c1567df8e9405dfd8b1f4c6e33e8962cfbbb51dd80f7f0967e05e8274`; code SHA-256 `4b084a990654e5a13efd7657fa4b7f58d1dc08626baa852f407dd7b4c511b9b2`: @1–18 flag serverTickCount %10==0, @20–40 lista players e lambda capturada; esta limita a ServerPlayer e flag verdadeira. Δ de regeneração por 10 ticks do servidor (2/s a 20 TPS), separado do débito de cura. `io/redspace/ironsspellbooks/capabilities/magic/MagicManager.regenPlayerMana(Lnet/minecraft/server/level/ServerPlayer;Lio/redspace/ironsspellbooks/api/magic/MagicData;)Z` — class SHA-256 `e2d8059c1567df8e9405dfd8b1f4c6e33e8962cfbbb51dd80f7f0967e05e8274`; code SHA-256 `3647dcf5eda22ce22031f5f8fc2dfe6f421a88719e680515b07bcf33d12878e8` confirma MAX_MANA inteiro, MANA_REGEN efetivo e multiplicador config; clamp e setMana. Aquisição: origin_island, peso default 1 entre total 224 (14×1, seis×15, quatro×30); chance nominal 1/224 por rolagem stock. `data/alshanex_familiars/loot_modifiers/chest_loot/priest_house_modifier.json` SHA-256 `190e762b4d01ac4fd30956efa51ef866e0ca2ee1d3cb7491147a8ae8f6189811` liga irons_spellbooks:chests/priest_house ao insert 30%, duas entradas de peso default (0,15 por rolagem do insert). [Vínculos](../EXACT-5.1-LOOT-BINDINGS.md).

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098) success. Contrato estático stock; não garante resultado físico. `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `provider_universe_closed=false`.
