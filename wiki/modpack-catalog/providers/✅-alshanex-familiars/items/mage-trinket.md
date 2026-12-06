# Emblem of Electricity

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:mage_trinket`; `net/alshanex/alshanex_familiars/item/curios/MageTrinket`, SHA-256 `e7ab465eaf3886077be84e31b80ff482f99a930f2f2f172f31af439c6695ef33`. Factory de ItemRegistry.<clinit> @134; `lambda$static$7()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `f2a0df26cf9013038930486dfd4cc84a140b9d12503f6e7794b9c86583ab5250`. Construtor stack 1, EPIC. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`LIGHTNING_MAGIC_RESIST +0,10; LIGHTNING_SPELL_POWER +0,10`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo Mage e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: o replay complementar fechou a identidade do Curio válido, a troca de goal e os recursos de loot; a relação final entre qualidade, seleção de magia e nível ainda depende de createAttackGoal/WizardAttackGoal. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Consumidor do familiar e aquisição — evidência complementar 5.1

`net/alshanex/alshanex_familiars/entity/MagePetEntity.getValidTrinket()Lnet/minecraft/world/item/Item;` @0–8 retorna o item do holder correspondente; class SHA-256 `c034d3e9df52dc483daf17df2ff32cc881252549dc7a3be0c1f4daadf17fb4a1`, code SHA-256 `6d2091b6bcee2a05b6a1250ca4560d91f00d095a53bb795137b98c128dba54c3`. O gate comum verifica o equipamento do summoner a cada 20 ticks do servidor; troca goal na prioridade 2 ou posterga enquanto isActing; usa pares de qualidade nativos e mantém estados last/pending no NBT. O default de FamiliarsLib.getTrinketQualityValues é [0,4; 0,6], ainda não atribuído como valor final desta subclasse. Sem débito de mana ou item pela troca de goal. [Cadeia comum](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#talismãs--ciclo-comum).

Aquisição stock observada: `alshanex_familiars:archaeology/origin_island` (rolls 1, 24 entradas, condições []); `alshanex_familiars:chests/inserts/additional_mountain_tower_loot` (rolls 1, 1 entradas, condições [{"condition":"minecraft:random_chance","chance":0.3}]). Não inferir ativação de inserts, distribuição total ou probabilidade global do baú. [Recursos e hashes](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#loot-stock). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Cadeia de qualidade, construção e consumo fechada no complemento abaixo.

## Construção de goal — replay SHA-exato

`net/alshanex/alshanex_familiars/entity/MagePetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `c034d3e9df52dc483daf17df2ff32cc881252549dc7a3be0c1f4daadf17fb4a1`; code SHA-256 `737bcee6b5461054d32ff07c809d8dd408e2f235a5f5cda3a8f0784df4332729`: instancia FlyingWizardAttackGoal; speed 1, intervalo 40–60; single-use LIGHTNING_BOLT / MEGIDO, delay 160–300 / 400–500 ticks, nível F2I; operandos pendentes. Carrega listas de tags ATTACK, DEFENSE, MOVEMENT, SUPPORT; chamada setSpellQuality recebe os parâmetros da factory. Não é aumento direto de dano. [Cadeia de qualidade, fórmula e limites](../EXACT-5.1-TRINKET-GOALS.md). [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Dispatch e aquisição fechados no complemento abaixo. NO_MUTATION.

## Operandos e sobrescrita single-use — replay 47708945519

@90–94 e @114–118 convertem diretamente os dois argumentos float para int. Os pares de qualidade herdados, ambos abaixo de 1, fornecem limites inteiros zero. As duas chamadas têm owner declarado WizardAttackGoal; o método grava singleUseSpell @2, singleUseDelay @16, singleUseLevel @32. Se não houver override dinâmico, a segunda chamada MEGIDO substitui LIGHTNING_BOLT antes do retorno, não são dois slots. Factory também passa preferredHeight 4, combatRanges 4/6/10 e threatAwarenessRadius 10 (@44–60); não confundir com alcance do feitiço. [Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. NO_MUTATION.

## Fechamento estático — despacho e aquisição

A hierarquia exata é MagePetEntity → AbstractFlyingSpellCastingPet → AbstractSpellCastingPet, sem override de getOriginalQualityValues/getTrinketQualityValues; os pares nativos [0,1;0,3] e [0,4;0,6] são herdados. FlyingWizardAttackGoal estende WizardAttackGoal, sem override de setSingleUseSpell; handleAttackLogic(D)V (SHA-256 `eebf7b3a9589749f7895354f1764223ed1d944be92bfb314c9fb837de95f8b76`) chama super @185. WizardAttackGoal.handleAttackLogic chama doSpellAction, que usa singleUseSpell e singleUseLevel @44–51. A segunda chamada da factory substitui os campos do single-use: MEGIDO, delay 400–500, nível inteiro 0 para ambos os pares; não confundir com nível efetivo de magia após clamp no cast. O ramo normal usa fórmula e tags no dossiê de goals. `mountain_tower_modifier.json` SHA-256 `ef837c2c395fe9de055806c4c91e7ebfc46a440857fe4900e6ffadec569de4b3` liga loot de irons_spellbooks:chests/mountain_tower/mountain_tower ao insert additional_mountain_tower_loot, registrado globalmente, condição stock 0,3 por rolagem. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523). Certificado estático da contribuição do talismã, não das passivas independentes ou de execução de MEGIDO. NO_MUTATION.
