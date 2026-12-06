# Blessed Calyx

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:cleric_trinket`; `net/alshanex/alshanex_familiars/item/curios/ClericTrinket`, SHA-256 `acf0e11fa0af1c057037e7670c5161efab96065a507868dcfccb7bc794d60055`. Factory de ItemRegistry.<clinit> @185; `lambda$static$10()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `8b7eed85877eaa6a29607572380e1f5174703ab5646122c0e4b919c1b8299ed2`. Construtor stack 1, EPIC. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`HOLY_MAGIC_RESIST +0,10; HOLY_SPELL_POWER +0,10`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo Cleric e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: o replay complementar fechou a identidade do Curio válido, a troca de goal e os recursos de loot; a relação final entre qualidade, seleção de magia e nível está detalhada no fechamento abaixo. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Consumidor do familiar e aquisição — evidência complementar 5.1

`net/alshanex/alshanex_familiars/entity/ClericPetEntity.getValidTrinket()Lnet/minecraft/world/item/Item;` @0–8 retorna o item do holder correspondente; class SHA-256 `34199d69981a9ab9ebb27a85da0b5762bbb16bf6a02cdf6bce93eec00e467b67`, code SHA-256 `206b610471968f679cb8496331512ef25512a8ed3542aef72651b0c86e2e5ae0`. O gate comum verifica o equipamento do summoner a cada 20 ticks do servidor; troca goal na prioridade 2 ou posterga enquanto isActing; usa pares de qualidade nativos e mantém estados last/pending no NBT. O default de FamiliarsLib.getTrinketQualityValues é [0,4; 0,6], confirmado nesta cadeia de herança no fechamento abaixo. Sem débito de mana ou item pela troca de goal. [Cadeia comum](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#talismãs--ciclo-comum).

Aquisição stock observada: `alshanex_familiars:archaeology/origin_island` (rolls 1, 24 entradas, condições []); `alshanex_familiars:chests/inserts/additional_priest_house_loot` (rolls 1, 2 entradas, condições [{"condition":"minecraft:random_chance","chance":0.3}]). Não inferir ativação de inserts, distribuição total ou probabilidade global do baú. [Recursos e hashes](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#loot-stock). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Cadeia de qualidade e consumo fechada no complemento abaixo.

## Construção de goal — replay SHA-exato

`net/alshanex/alshanex_familiars/entity/ClericPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `34199d69981a9ab9ebb27a85da0b5762bbb16bf6a02cdf6bce93eec00e467b67`; code SHA-256 `99d5b4b48e6549f826f24a8880f779bc6c5d4a934079740bc013f5e5bd83c3ee`: instancia WizardAttackGoal; speed 1.25, intervalo 50–75; single-use GREATER_HEAL, delay 800–1000 ticks, nível 1. Carrega listas de tags ATTACK, DEFENSE, MOVEMENT, SUPPORT; chamada setSpellQuality recebe os parâmetros da factory. Não é aumento direto de dano. [Cadeia de qualidade, fórmula e limites](../EXACT-5.1-TRINKET-GOALS.md). [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Dispatch e aquisição stock fechados abaixo. NO_MUTATION.

## Fechamento do contrato do talismã — 5.1

[Replay 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098), success. [Cadeia de herança, dispatch e hashes](../EXACT-5.1-TRINKET-GOALS.md#dispatch-comprovado--replay-47685863463): o familiar herda qualidade original [0,1;0,3] e equipada [0,4;0,6]; a substituição do goal respeita o estado de ação e a cadência de 20 ticks. Em cast normal de magia de nível máximo M, nível solicitado=max(1,trunc(M×lerp(U,min,max))), U=nextFloat. Single-use declarado na factory tem delay e nível fixados por sorteio inteiro independente do par. WizardAttackGoal direto consome os parâmetros. O efeito do talismã é mudança da qualidade/goal, não multiplicação direta do dano ou garantia de cast. O portador recebe os modificadores da ficha; não duplicar por leitura de atributo efetivo.

Aquisição: priest_house_modifier.json; pool insert 0,3 × 1/2=0,15 por execução; arqueologia 1/224 por roll stock. [Vínculos stock de loot](../EXACT-5.1-LOOT-BINDINGS.md). Sem inferir overrides de datapack, sorteio físico, sucesso do cast, cooldown garantido ou Mastery. Contrato estático da função deste item, não das demais habilidades independentes do familiar ou de todas as magias do host. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.
