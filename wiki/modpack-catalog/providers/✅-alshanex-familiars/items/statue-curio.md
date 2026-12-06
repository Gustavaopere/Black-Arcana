# Statue of Willpower

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:statue_curio`, classe `net/alshanex/alshanex_familiars/item/curios/StatueCurio`, SHA-256 `c9f79b66253f471a874b089bb150868e5dbf29b071bf28d5efdebe72c3705242`; ItemRegistry.<clinit> @303 e factory lambda$static$16. Raridade RARE, slot ring via SimpleDescriptiveCurio. Publisher e dependências pinados no [dossiê](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Parâmetros e comportamento

Atributo do portador: `SPELL_RESIST +0,05 ADD_MULTIPLIED_BASE`. curioTick chama superclass e em tickCount % 5 == 0 verifica entidade não nula, servidor e CurioUtils.isWearingCurio para o item. Busca entidades em AABB do portador inflada em 20 blocos (não esfera), com predicado AbstractSpellCastingPet cujo summoner resolvido é o portador. Gate por pet: HP ≤ maxHP/2. Solicitação nativa: OAKSKIN, 7 ticks, amplifier 3; flags false,false,true. Receita stock 4 mithril_ingot e greater_oakskin_elixir. Sem débito de mana no callback; consumidor do efeito pendente.

## Localizadores e integração

- `<init>(Lnet/minecraft/world/item/Item$Properties;)V` code SHA-256 `0c49f8c266dd3f61e9397be2d203492fbfa028309c48060f838d70532fb52ca6`; offsets 2, 5, 8, 11.
- `handleOakskin(Ltop/theillusivec4/curios/api/SlotContext;)V` code SHA-256 `c8f7b1dd0ec5fbd605fb4aed615a2eabc3fcb66a66e59eee1aabbbae21a76805`; offsets 1, 6, 10, 13, 16, 19, 23, 26, 29, 34, 37, 40, 45, 48, 52, 55.
- `curioTick(Ltop/theillusivec4/curios/api/SlotContext;Lnet/minecraft/world/item/ItemStack;)V` code SHA-256 `44f8bf9d0d955e5fc8b6713d44c12f6ef29eeaba56bc94877a2c185bee1a1f74`; offsets 3, 7, 10, 13, 14, 15, 20.
- `addOakskin(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;)V` code SHA-256 `69658f4fdd13bbc98c719e84ccdee1a02e4dba804c11de02950e6eddfefb5d7a`; offsets 3, 6, 9, 13, 18, 23, 32, 37, 42, 47, 54, 61, 66, 69, 70, 72, 81, 84, 86, 87, 88, 89, 90, 93, 96, 97.
- `lambda$addOakskin$0(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;)Z` code SHA-256 `2c47b8fe757175c540f296ad6e128e0cccacca1f200a9406b6ed78356b417960`; offsets 1, 4, 8, 13, 16, 20, 24, 27, 30, 31, 34.

A autoridade de efeitos e atributo pertence ao host. Não atribuir Mastery por tick, equip ou aplicação de efeito sem contrato próprio; não homologar hook. [Replay 47596409251](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754). `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Consumidor do host e aquisição — evidência complementar

OakskinEffect.reduceDamage lê effect/amplifier do alvo do evento e grava amount × (1−R). R=min(0,75F,(0,10F+0,05F×amplifier)×P), P=OAKSKIN_SPELL.getEntityPowerMultiplier(alvo), ou 1 se OakskinData.hasFromElixir. Amplifier 3 do anel dá coeficiente pré-multiplicador 0,25, não 25% invariável. OnEffectRemoved limpa OakskinData. Fonte de P e presença/ausência de attachment de elixir ainda precisam ser fechadas; não afirmar que este Curio escreve essa flag. A resistência mágica do portador é atributo separado.

Loot stock observado: `data/alshanex_familiars/loot_table/archaeology/origin_island.json`. Não inferir ativação de inserts. [Localizadores e recursos](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Limites desta etapa, complementados abaixo.

## Complemento de autoridade — replay 47682325633

`io/redspace/ironsspellbooks/api/spells/AbstractSpell.getEntityPowerMultiplier(Lnet/minecraft/world/entity/LivingEntity;)F` — class SHA-256 `c3bd39ac7811cc6ad92608466ffb590ce8f8f4ea5d27dd67c10b15e771933b83`; code SHA-256 `980d0473f0981e31cb9753910e8837e8e6013b88991fa23748c09e06cddf835d`: @1–10 lê POWER_MULTIPLIER da config e converte Double→float; entidade não nula usa SPELL_POWER e SchoolType.getPowerFor, multiplicação observada @21–46. Para o Oakskin, R=min(0,75,(0,1+0,05×amplifier)×P); se attachment de elixir presente, P=1. O ramo de anel amplifier 3 usa coeficiente 0,25 antes de P. Ainda falta selar SchoolType.getPowerFor e valor stock de POWER_MULTIPLIER/condições específicas do attachment; não atribuir o atributo de resistência do dono ao efeito do pet automaticamente.

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success; NO_MUTATION; Limites desta etapa, complementados abaixo.

## Fechamento estático — replay 47685863463

`io/redspace/ironsspellbooks/api/spells/SchoolType.getPowerFor(Lnet/minecraft/world/entity/LivingEntity;)D` — class SHA-256 `60af3a6bb109f402ac38a2f5c56f5d7c5850fbfbc1bb1561d9b40a850063b12f`; code SHA-256 `8d7a77529fc834d6bfe6bca20e80f1037cef625372c12837ed3ba71bb34ee3e4`: lê atributo de poder da escola quando presente no AttributeMap; caso ausente retorna 1. P=float(config POWER_MULTIPLIER) × SPELL_POWER efetivo do familiar × poder NATURE efetivo (ou 1 quando atributo da escola ausente), com conversões float/double do host; no ramo elixir P=1. `io/redspace/ironsspellbooks/spells/nature/OakskinSpell.<init>()V` — class SHA-256 `feaba6949bfcc156edf776b6b2306442e2ae0a085e840aa04361413c9cc31c4f`; code SHA-256 `e38cf9a81c034cd41f45ed0382b7ebc6b00c5f01a2cfabdf95da240d63f08432` declara NATURE; não chama setter de POWER_MULTIPLIER. Valor efetivo é config do host, não constante do anel. O anel não escreve OakskinData. Amp 3: R=min(0,75,0,25×P); evento recebe D×(1−R), não dano final garantido. Origin_island peso nominal 1/224 por rolagem stock; receita já documentada.

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098) success. Contrato estático stock; não garante resultado físico. `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `provider_universe_closed=false`.
