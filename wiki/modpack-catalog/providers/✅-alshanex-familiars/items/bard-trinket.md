# Lost Melody

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade

`alshanex_familiars:bard_trinket`; `net/alshanex/alshanex_familiars/item/curios/BardTrinket`, SHA-256 `c590a0c40fbd45bf25600fb26f585a7d82bc973aa73325fb9243079c57279a69`. Factory de ItemRegistry.<clinit> @225; `lambda$static$12()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `857c18e7213554cd4e59eb8e9181d352d898b6edfddda947ceab70146adec495`. Construtor stack 1, EPIC. Registro condicionado à presença de Tunes N' Tomes (isTunesNTomesInstalled @216); holders de TAttributeRegistry, não atribuir a Iron's. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`MELODY_MAGIC_RESIST +0,10; MELODY_SPELL_POWER +0,10 (Tunes)`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo Bard e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: a cadeia de consumidor específica e a rota de loot ainda exigem prova SHA-exata. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
