# Golden Bell

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:illusionist_trinket`; `net/alshanex/alshanex_familiars/item/curios/IllusionistTrinket`, SHA-256 `d3a38620ab9da22407157015bcf4b9942accf5462ae2ba9a146ac4647261544e`. Factory de ItemRegistry.<clinit> @151; `lambda$static$8()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `088120cec4d32440a2ae9e7aeffa93ddb49eba20ff173727bd4e67ab7b2fd50e`. Construtor stack 1, EPIC. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`EVOCATION_MAGIC_RESIST +0,10; EVOCATION_SPELL_POWER +0,10`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo Illusionist e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: o replay complementar fechou a identidade do Curio válido, a troca de goal e os recursos de loot; a relação final entre qualidade, seleção de magia e nível está detalhada no fechamento abaixo. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Consumidor do familiar e aquisição — evidência complementar 5.1

`net/alshanex/alshanex_familiars/entity/IllusionistPetEntity.getValidTrinket()Lnet/minecraft/world/item/Item;` @0–8 retorna o item do holder correspondente; class SHA-256 `203cf5a066ebbb3c95eccc2d5ce1f7607e13dbdb9e36d8d583d325d5ea4f0c2e`, code SHA-256 `36c3c2ac339dd75637dbd6d580332a7c05e2e2435ae2373db431260759143462`. O gate comum verifica o equipamento do summoner a cada 20 ticks do servidor; troca goal na prioridade 2 ou posterga enquanto isActing; usa pares de qualidade nativos e mantém estados last/pending no NBT. O default de FamiliarsLib.getTrinketQualityValues é [0,4; 0,6], confirmado nesta cadeia de herança no fechamento abaixo. Sem débito de mana ou item pela troca de goal. [Cadeia comum](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#talismãs--ciclo-comum).

Aquisição stock observada: `alshanex_familiars:archaeology/origin_island` (rolls 1, 24 entradas, condições []); `alshanex_familiars:chests/inserts/additional_mansion_loot` (rolls 1, 1 entradas, condições [{"condition":"minecraft:random_chance","chance":0.1}]). Não inferir ativação de inserts, distribuição total ou probabilidade global do baú. [Recursos e hashes](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#loot-stock). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Cadeia de qualidade e consumo fechada no complemento abaixo.

## Construção de goal — replay SHA-exato

`net/alshanex/alshanex_familiars/entity/IllusionistPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `203cf5a066ebbb3c95eccc2d5ce1f7607e13dbdb9e36d8d583d325d5ea4f0c2e`; code SHA-256 `93bbc7342b15b3d92e8cf7e944efccaccc1effc76f7936036252caaf60505378`: instancia WizardAttackGoal; speed 1, intervalo 40–60; single-use SUMMON_VEX, delay 2000–3000 ticks, nível 1–4. Carrega listas de tags ATTACK, DEFENSE, MOVEMENT, SUPPORT; chamada setSpellQuality recebe os parâmetros da factory. Não é aumento direto de dano. [Cadeia de qualidade, fórmula e limites](../EXACT-5.1-TRINKET-GOALS.md). [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Dispatch e aquisição stock fechados abaixo. NO_MUTATION.

## Fechamento do contrato do talismã — 5.1

[Replay 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. [Cadeia de herança, dispatch e hashes](../EXACT-5.1-TRINKET-GOALS.md#dispatch-comprovado--replay-47685863463): o familiar herda qualidade original [0,1;0,3] e equipada [0,4;0,6]; a substituição do goal respeita o estado de ação e a cadência de 20 ticks. Em cast normal de magia de nível máximo M, nível solicitado=max(1,trunc(M×lerp(U,min,max))), U=nextFloat. Single-use declarado na factory tem delay e nível fixados por sorteio inteiro independente do par. WizardAttackGoal direto consome os parâmetros. O efeito do talismã é mudança da qualidade/goal, não multiplicação direta do dano ou garantia de cast. O portador recebe os modificadores da ficha; não duplicar por leitura de atributo efetivo.

Aquisição: mansion_modifier.json; pool insert 0,1; arqueologia 1/224 por roll stock. [Vínculos stock de loot](../EXACT-5.1-LOOT-BINDINGS.md). Sem inferir overrides de datapack, sorteio físico, sucesso do cast, cooldown garantido ou Mastery. Contrato estático da função deste item, não das demais habilidades independentes do familiar ou de todas as magias do host. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.
