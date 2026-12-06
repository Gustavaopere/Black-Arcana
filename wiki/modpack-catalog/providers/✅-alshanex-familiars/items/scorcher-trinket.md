# Conjurer’s Candlestick

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:scorcher_trinket`; `net/alshanex/alshanex_familiars/item/curios/ScorcherTrinket`, SHA-256 `9b6b11f57619cb7597d4e96ef48d8f3ce738d84477894c202ed1f6df2841c044`. Factory de ItemRegistry.<clinit> @168; `lambda$static$9()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `a34dd8981ec4e0a837b1c2d8e18338ecf17817252b047517602751952d5eb767`. Construtor stack 1, EPIC. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`FIRE_MAGIC_RESIST +0,10; FIRE_SPELL_POWER +0,10`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo Scorcher e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: o replay complementar fechou a identidade do Curio válido, a troca de goal e os recursos de loot; a relação final entre qualidade, seleção de magia e nível ainda depende de createAttackGoal/WizardAttackGoal. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Consumidor do familiar e aquisição — evidência complementar 5.1

`net/alshanex/alshanex_familiars/entity/ScorcherPetEntity.getValidTrinket()Lnet/minecraft/world/item/Item;` @0–8 retorna o item do holder correspondente; class SHA-256 `f74ee504a9e943f570edb552f17a63c7cacc7d62d90938b134f92e49abb9000f`, code SHA-256 `97ee6b09fcc11fb4179b4c691cf7bd4641d90c503bc3d89f30e6975820a82643`. O gate comum verifica o equipamento do summoner a cada 20 ticks do servidor; troca goal na prioridade 2 ou posterga enquanto isActing; usa pares de qualidade nativos e mantém estados last/pending no NBT. O default de FamiliarsLib.getTrinketQualityValues é [0,4; 0,6], ainda não atribuído como valor final desta subclasse. Sem débito de mana ou item pela troca de goal. [Cadeia comum](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#talismãs--ciclo-comum).

Aquisição stock observada: `alshanex_familiars:archaeology/origin_island` (rolls 1, 24 entradas, condições []); `alshanex_familiars:chests/inserts/additional_pyromancer_tower_loot` (rolls 1, 1 entradas, condições [{"condition":"minecraft:random_chance","chance":0.4}]). Não inferir ativação de inserts, distribuição total ou probabilidade global do baú. [Recursos e hashes](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#loot-stock). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Qualidade e consumidor demonstrados abaixo.

## Construção de goal — replay SHA-exato

`net/alshanex/alshanex_familiars/entity/ScorcherPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `f74ee504a9e943f570edb552f17a63c7cacc7d62d90938b134f92e49abb9000f`; code SHA-256 `9020784a041b8e5085f1d88dafa0e2238212bb77adf1f4fa8777e1779b5b958a`: instancia WizardAttackGoal; speed 1.25, intervalo 50–75; single-use HIKEN, delay 400–500 ticks, nível via F2I; operandos demonstrados abaixo. Carrega listas de tags ATTACK, DEFENSE, MOVEMENT, SUPPORT; chamada setSpellQuality recebe os parâmetros da factory. Não é aumento direto de dano. [Cadeia de qualidade, fórmula e limites](../EXACT-5.1-TRINKET-GOALS.md). [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Dispatch, operandos e aquisição aplicável fechados abaixo. NO_MUTATION.

## Operandos single-use resolvidos — replay 47708945519

Factory @73–77 usa diretamente fload_1; f2i; fload_2; f2i antes de setSingleUseSpell. Com os pares originais [0,1;0,3] e equipados [0,4;0,6] herdados de AbstractSpellCastingPet, ambos os limites inteiros são zero. Não é a fórmula max(1,...) do cast normal; zero é argumento do single-use, não nível efetivo garantido. WizardAttackGoal.setSingleUseSpell grava o sorteio inclusivo no campo singleUseLevel @32. [Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. A passiva de resistência a fogo é independente do trinket. NO_MUTATION.

## Fechamento estático — dispatch e aquisição

Replay confirma herança direta de AbstractTerrestrianSpellCastingPet → AbstractSpellCastingPet, sem override dos pares de qualidade nas classes relevantes. Goal concreto WizardAttackGoal; qualidade normal usa fórmula e gates de [dossiê](../EXACT-5.1-TRINKET-GOALS.md); single-use HIKEN recebe int(qualityMin), int(qualityMax), ambos 0 para os pares nativos, delay 400–500. Não atribuir aumento de nível no ramo single-use; [Fire Fist](../spells/fire-fist.md) documenta a ação, sem presumir aceitação do nível zero. Loot stock: pyromancer_tower_modifier.json SHA-256 `255d6b396adb5f19e1736588f2328f53289e5355f5208eb3f5e147d8243d47b3` registrado globalmente, vincula pyromancer_tower/burnt_chest; pool unitário chance 0,4, SHA-256 `b04497be1fbe3e87f7ac27282f2cbee269c0560197e632debf5acff259416be5`. Arqueologia conforme ficha. [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) success. Contrato delimitado ao talismã, não à passiva de fogo. NO_MUTATION.
