# Heart of Ender

**⚠️ Contrato parcial — Alshanex 5.1.**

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
