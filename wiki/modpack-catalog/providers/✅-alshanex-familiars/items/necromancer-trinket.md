# Insignia of Lich

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade

`alshanex_familiars:necromancer_trinket`; `net/alshanex/alshanex_familiars/item/curios/NecromancerTrinket`, SHA-256 `8e60f394784b0dd2af57f9f1aa6594c6f5ea8eb8298def22ca94417029edb2e8`. Factory de ItemRegistry.<clinit> @83; `lambda$static$4()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `5515f6eb43f0829575be54094b04f895c9646a1ef9ae897dce62c39366298afa`. Construtor stack 1, EPIC. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`SUMMON_DAMAGE +0,15; BLOOD_SPELL_POWER +0,05`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo Necromancer e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: o replay complementar fechou a identidade do Curio válido, a troca de goal e os recursos de loot; a relação final entre qualidade, seleção de magia e nível ainda depende de createAttackGoal/WizardAttackGoal. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Consumidor do familiar e aquisição — evidência complementar 5.1

`net/alshanex/alshanex_familiars/entity/NecromancerPetEntity.getValidTrinket()Lnet/minecraft/world/item/Item;` @0–8 retorna o item do holder correspondente; class SHA-256 `7dda952d7bd05bedfc5ea0d27691542f609d82e87618052603d0a5361e6728b8`, code SHA-256 `66ef14b8f3fa229159300ea238ffa676e3e88fbb92bde14a669b7dd8dcef9dd6`. O gate comum verifica o equipamento do summoner a cada 20 ticks do servidor; troca goal na prioridade 2 ou posterga enquanto isActing; usa pares de qualidade nativos e mantém estados last/pending no NBT. O default de FamiliarsLib.getTrinketQualityValues é [0,4; 0,6], ainda não atribuído como valor final desta subclasse. Sem débito de mana ou item pela troca de goal. [Cadeia comum](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#talismãs--ciclo-comum).

Aquisição stock observada: `alshanex_familiars:chests/graveyard/treasure` (rolls 1, 1 entradas, condições [{"condition":"minecraft:random_chance","chance":0.8}]). Não inferir ativação de inserts, distribuição total ou probabilidade global do baú. [Recursos e hashes](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#loot-stock). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Pendência: qualidade por subclasse, construção e consumo do goal; manter parcial.

## Construção de goal — replay SHA-exato

`net/alshanex/alshanex_familiars/entity/NecromancerPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `7dda952d7bd05bedfc5ea0d27691542f609d82e87618052603d0a5361e6728b8`; code SHA-256 `16e1f12df6504568f43c3b8c51a5c619017b404d8cd6a52f72c170d120062e1f`: instancia WizardAttackGoal; speed 1, intervalo 60–100; single-use RAISE_DEAD, delay 2000–3000 ticks, nível 1–4. Carrega listas de tags ATTACK, DEFENSE, MOVEMENT, SUPPORT; chamada setSpellQuality recebe os parâmetros da factory. Não é aumento direto de dano. [Cadeia de qualidade, fórmula e limites](../EXACT-5.1-TRINKET-GOALS.md). [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Mantém parcial enquanto dispatch/overrides e aquisição aplicável não forem fechados. NO_MUTATION.
