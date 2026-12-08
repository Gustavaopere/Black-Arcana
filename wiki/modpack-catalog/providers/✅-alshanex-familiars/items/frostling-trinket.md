# Frostbloom

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:frostling_trinket`; `net/alshanex/alshanex_familiars/item/curios/FrostlingTrinket`, SHA-256 `4cf63d9c84dde65a013618beab4759ae4b4739315b666d303b770190369a921f`. Factory de ItemRegistry.<clinit> @249; `lambda$static$13()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `600b816a8c9d6da048374d2a2368054efc74d459e8699697d8ac524a4daaba22`. Construtor stack 1, EPIC. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`ICE_MAGIC_RESIST +0,10; ICE_SPELL_POWER +0,10`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo Frostling e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: o replay complementar fechou a identidade do Curio válido, a troca de goal e os recursos de loot; a relação final entre qualidade, seleção de magia e nível ainda depende de createAttackGoal/WizardAttackGoal. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Consumidor do familiar e aquisição — evidência complementar 5.1

`net/alshanex/alshanex_familiars/entity/FrostlingPetEntity.getValidTrinket()Lnet/minecraft/world/item/Item;` @0–8 retorna o item do holder correspondente; class SHA-256 `f9ef78454736cd87dc35723bc527b0d0e3ab174a8de2f700d776b6c28ef2203c`, code SHA-256 `eed30c69ed8e79a6bbb9073431f9e81076085c0b03cf948ea8b926e4228eb9e5`. O gate comum verifica o equipamento do summoner a cada 20 ticks do servidor; troca goal na prioridade 2 ou posterga enquanto isActing; usa pares de qualidade nativos e mantém estados last/pending no NBT. O default de FamiliarsLib.getTrinketQualityValues é [0,4; 0,6], ainda não atribuído como valor final desta subclasse. Sem débito de mana ou item pela troca de goal. [Cadeia comum](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#talismãs--ciclo-comum).

Aquisição stock observada: `alshanex_familiars:chests/inserts/additional_ice_den_loot` (rolls 1, 1 entradas, condições [{"condition":"minecraft:random_chance","chance":0.3}]). Não inferir ativação de inserts, distribuição total ou probabilidade global do baú. [Recursos e hashes](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#loot-stock). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Qualidade e consumidor demonstrados abaixo.

## Construção de goal — replay SHA-exato

`net/alshanex/alshanex_familiars/entity/FrostlingPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `f9ef78454736cd87dc35723bc527b0d0e3ab174a8de2f700d776b6c28ef2203c`; code SHA-256 `3044c8343440f675f2a3549843e6d444204228d58f783607b517193f9893542b`: instancia WizardAttackGoal; speed 1.25, intervalo 40–60; single-use ICE_AGE, delay 400–600 ticks, nível via F2I; operandos demonstrados abaixo. Carrega listas de tags ATTACK, DEFENSE, MOVEMENT, SUPPORT; chamada setSpellQuality recebe os parâmetros da factory. Não é aumento direto de dano. [Cadeia de qualidade, fórmula e limites](../EXACT-5.1-TRINKET-GOALS.md). [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Dispatch, operandos e aquisição aplicável fechados abaixo. NO_MUTATION.

## Operandos single-use resolvidos — replay 47708945519

Factory @73–77 usa diretamente fload_1; f2i; fload_2; f2i antes de setSingleUseSpell. Com os pares originais [0,1;0,3] e equipados [0,4;0,6] herdados de AbstractSpellCastingPet, ambos os limites inteiros são zero. Não é a fórmula max(1,...) do cast normal; zero é argumento do single-use, não nível efetivo garantido. WizardAttackGoal.setSingleUseSpell grava o sorteio inclusivo no campo singleUseLevel @32. [Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. A passiva própria de proteção ao gelo é independente do trinket. NO_MUTATION.

## Fechamento estático — dispatch e aquisição

Replay confirma herança direta de AbstractTerrestrianSpellCastingPet → AbstractSpellCastingPet, sem override dos pares de qualidade nas classes relevantes. O goal concreto é WizardAttackGoal; qualidade normal usa a fórmula e gates de [dossiê](../EXACT-5.1-TRINKET-GOALS.md), enquanto single-use recebe int(qualityMin), int(qualityMax), ambos 0 para os pares nativos, delay 400–600. Não atribuir ao talismã um incremento de nível no ramo single-use. A ficha [Ice Age](../spells/ice-age.md) preserva o contrato de efeito; não presumir aceitação do cast de nível zero por outros consumidores. Loot stock: modifier ice_den_modifier.json SHA-256 `cbca33053f785542385f67df786ea5177aa2b32c8ed99ad25ceca8288bd840ae` registrado globalmente, aplica a basement/tower de ice_spider_den de Iron's; pool unitário chance 0,3, SHA-256 `92586e8a98f69b1293948955a42389f2d4746dddc12ce507a1c4687770817f11`. [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) success. Contrato estático delimitado ao talismã, não à proteção passiva de gelo. NO_MUTATION.
