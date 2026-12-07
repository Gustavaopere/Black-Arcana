# Dragon Tear

**✅ Contrato técnico estático certificado — Alshanex 5.1.**

## Identidade

`alshanex_familiars:dragon_warrior_trinket`; `net/alshanex/alshanex_familiars/item/curios/DragonWarriorTrinket`, SHA-256 `856a04a0a33e16a3df092709dd36e153bc81588d88e6ceb74b9c613b1b5158ed`. Factory de ItemRegistry.<clinit> @266; `lambda$static$14()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `6d9340c8a2879ee94abd638ccc6b417d1de801dd2ec915d6a2011afceb0d9dd2`. Construtor stack 1, EPIC. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`ENDER_MAGIC_RESIST +0,10; ENDER_SPELL_POWER +0,10`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo DragonWarrior e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: o replay complementar fechou a identidade do Curio válido, a troca de goal e os recursos de loot; a relação final entre qualidade, seleção de magia e nível ainda depende de createAttackGoal/WizardAttackGoal. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Consumidor do familiar e aquisição — evidência complementar 5.1

`net/alshanex/alshanex_familiars/entity/DragonWarriorPetEntity.getValidTrinket()Lnet/minecraft/world/item/Item;` @0–8 retorna o item do holder correspondente; class SHA-256 `0caee62f1146c91db9519150cbfc700c4d9d1072c9c85df92b5d8b1b52404c97`, code SHA-256 `a199e2af3411fe0b1d310c00caf11b895ccd5bda12e37d7eafc7567718b6ab97`. O gate comum verifica o equipamento do summoner a cada 20 ticks do servidor; troca goal na prioridade 2 ou posterga enquanto isActing; usa pares de qualidade nativos e mantém estados last/pending no NBT. O default de FamiliarsLib.getTrinketQualityValues é [0,4; 0,6], confirmado para a subclasse no fechamento abaixo. Sem débito de mana ou item pela troca de goal. [Cadeia comum](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#talismãs--ciclo-comum).

Aquisição stock observada: `alshanex_familiars:entities/additional_dragon_loot` (rolls 1, 1 entradas, condições [{"condition":"minecraft:killed_by_player"},{"condition":"minecraft:random_chance_with_enchanted_bonus","enchantment":"minecraft:looting","unenchanted_chance":0.5,"enchanted_chance":{"type":"minecraft:linear","base":0.5,"per_level_above_first":0.05}}]). Não inferir ativação de inserts, distribuição total ou probabilidade global do baú. [Recursos e hashes](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#loot-stock). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Cadeia fechada no complemento abaixo.

## Construção de goal — replay SHA-exato

`net/alshanex/alshanex_familiars/entity/DragonWarriorPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `0caee62f1146c91db9519150cbfc700c4d9d1072c9c85df92b5d8b1b52404c97`; code SHA-256 `8e2ea1fca6cbb1a4894b9b413191b03ab8fb03cd68d6af0ec884cb6d1f9e44f2`: instancia FlyingSkirmisherAttackGoal; speed 1.25, intervalo 40–50; single-use MAYHEM, delay 2000–2400 ticks, nível F2I; operandos pendentes. Carrega listas de tags ATTACK, DEFENSE, MOVEMENT, SUPPORT; chamada setSpellQuality recebe os parâmetros da factory. Não é aumento direto de dano. [Cadeia de qualidade, fórmula e limites](../EXACT-5.1-TRINKET-GOALS.md). [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Dispatch e aquisição fechados no complemento abaixo. NO_MUTATION.

## Parâmetros do goal melee — replay 47708945519

Factory @45–58 fornece SHADOW_SLASH como gap closer com (int) segundo argumento; @61–102 gapCloserDistance 3, preferredDistance 6, disengageDistance 8, engageCooldown 30 ticks, maxCombos 2, maxEngageTicks 60, maxDisengageTicks 50, threatAwarenessRadius 12, crowdedThreshold 3. Moveset @109–146: dois ataques animados de 20 ticks, janelas 6 e 10; comboChance 0,4; intervalo melee 15–20, modificador speed 1,5. MAYHEM @190–200 delay 2000–2400, nível via fload_1/f2i e fload_2/f2i. Consumidor declarado WarlockAttackGoal, não assumir dispatch de WizardAttackGoal. [Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. NO_MUTATION.

## Fechamento — dispatch melee e aquisição stock 5.1

O replay SHA-exato 47891099803/job 146881264135 confirma a cadeia FlyingSkirmisherAttackGoal → GenericAnimatedWarlockAttackGoal → WarlockAttackGoal → WizardAttackGoal. A cadeia de pet não sobrescreve os métodos de qualidade selecionados pela sonda; pares original [0,1;0,3] e equipado [0,4;0,6], como no [dossiê comum](../EXACT-5.1-TRINKET-GOALS.md). WarlockAttackGoal.setSpellQuality(FF) delega à base (code SHA-256 `707378630754c38b67e16524715a3bb68a2af87c471456c6aecdc14d9368d8cc`); setSingleUseSpell(AbstractSpell,IIII) idem (`327de4c663be5a0088fec153d2b5f1bd011f951484970ce8c3ac9932fe2f2ccd`). Para cast normal o consumidor WizardAttackGoal.doSpellAction usa max(1,trunc(M×lerp(U,min,max))), M nível máximo da magia, U=nextFloat. FlyingSkirmisherAttackGoal.handleSpellCasting(D)V (`e4b043c9ee0582c9e2753f2401be02e0520fba33228e4a733958e63f68a2ac1f`) chama doSpellAction @54 após gate seeTime≥−50, timer e ausência de cast/potion; pode cancelar cast se alvo morto ou shouldAIStopCasting. 

Factory @56–58 usa fload_2/f2i para SHADOW_SLASH e @196–200 usa fload_1/f2i, fload_2/f2i para MAYHEM. Ambos os pares produzem inteiro 0 nesses caminhos especiais; não aplicar o clamp da fórmula normal nem presumir execução aceita de nível 0. shouldCastGapCloserSpell(D)Z (`08105dc660899f0ebd840a165830753c04299274b4bc67abc1a63a6291e2f6ad`) exige ENGAGE, spell e target, cooldown≤0, sem casting/melee e distância² > max(3²,2,25×meleeRange²). castGapCloserSpell()V (`f215672eff778d48cc31424b5ce1e2cb7b18eedbcee053705af55453b46cfd17`) solicita initiateCastSpell com nível armazenado e grava cooldown 60. Não é garantia de cast/teleporte bem-sucedido.

Tags stock dragon_warrior: attack magic_missile/dragon_breath/shadow_slash (SHA-256 `a04d83befc35ca8b0b3d4914a3df3cff5a512e1e6d9aff3afe7d356a27f9a753`), defense e support evasion (`ad169471c64e0bf1c0de8e49abd2353fc63b13cf8a98658efa802b07ef281c91`), movement teleport/shadow_slash (`7ec26c438f0879023701a72d12f77c46c230c1a365321b46290b00634f6ebd83`). Todos replace=false e namespace irons_spellbooks. Modifier dragon_tear_drop (`98b67aab7c1ef0c7fac9524773149bd58f5c18bbbfaad8e912139ccc93c23c20`) append_loot condicionado à tabela minecraft:entities/ender_dragon, insert additional_dragon_loot (`b1e338fb86ee0bf1559d0bcb04aeae206180b0edff545c990984bef26bf70f9a`), killed_by_player, 1 roll: 0,5 sem Looting; 0,5+0,05(L−1) para L≥1. Não equivale a distribuição global alterada por datapacks. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135). Contrato do talismã, não homologação das magias Iron’s. NO_MUTATION.
