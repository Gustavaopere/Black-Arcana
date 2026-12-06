# Contaminated Cheese

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade

`alshanex_familiars:plague_trinket`; `net/alshanex/alshanex_familiars/item/curios/PlagueTrinket`, SHA-256 `528b62b91bb7357bc9d0d8155d0cfed3b91c6b185430a053fd659c9e371e8e6f`. Factory de ItemRegistry.<clinit> @202; `lambda$static$11()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `4608ec69c67dc3b657272941ee171b6077fbef1be89c958e9dcf0811a23bf69d`. Construtor stack 1, EPIC. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`NATURE_MAGIC_RESIST +0,05; NATURE_SPELL_POWER +0,15`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo Plague e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: a cadeia de consumidor específica e a rota de loot ainda exigem prova SHA-exata. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
