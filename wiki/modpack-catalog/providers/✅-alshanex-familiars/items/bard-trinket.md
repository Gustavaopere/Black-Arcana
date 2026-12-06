# Lost Melody

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:bard_trinket`; `net/alshanex/alshanex_familiars/item/curios/BardTrinket`, SHA-256 `c590a0c40fbd45bf25600fb26f585a7d82bc973aa73325fb9243079c57279a69`. Factory de ItemRegistry.<clinit> @225; `lambda$static$12()Lio/redspace/ironsspellbooks/item/curios/CurioBaseItem;`, code SHA-256 `857c18e7213554cd4e59eb8e9181d352d898b6edfddda947ceab70146adec495`. Construtor stack 1, EPIC. Registro condicionado à presença de Tunes N' Tomes (isTunesNTomesInstalled @216); holders de TAttributeRegistry, não atribuir a Iron's. [Replay SHA-exato](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Efeito no portador e parâmetros

`MELODY_MAGIC_RESIST +0,10; MELODY_SPELL_POWER +0,10 (Tunes)`; ambos ADD_MULTIPLIED_BASE. Factory chama withAttributes para FamiliarsCurios.FAMILIAR_TRINKET_SLOT. O consumidor CurioBaseItem.getAttributeModifiers exige igualdade de slot e usa o índice para criar modificadores; não é uma aplicação direta ao familiar. Os valores são magnitudes sobre a base do atributo, não multiplicadores finais de cast/dano. Não há custo de mana, cast ativo, alcance, projétil ou consumo declarado na factory.

## Familiar, aquisição e integração

A [documentação do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items#familiar-trinkets) associa o talismã ao tipo Bard e descreve benefício adicional do familiar. Não inferir seu valor/condições nem deduzi-lo dos atributos do portador: o replay complementar fechou a identidade do Curio válido, a troca de goal e os recursos de loot; a relação final entre qualidade, seleção de magia e nível ainda depende de createAttackGoal/WizardAttackGoal. Não atribuir Mastery por equip/tick e não duplicar benefício por leitura de atributo já aplicado.

## Validação

Factory @4 construtor, @7 slot, @20/23/26 primeiro atributo/magnitude/operação, @39/42/45 segundo, @52 withAttributes. Construtor `<init>()V`, code SHA-256 `d9a0d4c529dad72e84c0109ddc6b45ce7f02551692d00fdae557b1c7037933ea`. [Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

## Consumidor do familiar e aquisição — evidência complementar 5.1

`net/alshanex/alshanex_familiars/entity/BardPetEntity.getValidTrinket()Lnet/minecraft/world/item/Item;` @0–8 retorna o item do holder correspondente; class SHA-256 `9043b00cbf982d6e270a570bae74cd9e821d8fa4c73ad4e16f83f87b6a2a5cb0`, code SHA-256 `8de5a21d686b3933d0e68a9243748d181e3ea0fec450b9a4112dd896423a6359`. O gate comum verifica o equipamento do summoner a cada 20 ticks do servidor; troca goal na prioridade 2 ou posterga enquanto isActing; usa pares de qualidade nativos e mantém estados last/pending no NBT. O default de FamiliarsLib.getTrinketQualityValues é [0,4; 0,6], ainda não atribuído como valor final desta subclasse. Sem débito de mana ou item pela troca de goal. [Cadeia comum](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#talismãs--ciclo-comum).

Aquisição stock observada: nenhuma entrada nos recursos selecionados pela sonda; não prova ausência de aquisição. Não inferir ativação de inserts, distribuição total ou probabilidade global do baú. [Recursos e hashes](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md#loot-stock). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. Qualidade, consumo e rota de obtenção fechados no complemento abaixo.

## Construção de goal — replay SHA-exato

`net/alshanex/alshanex_familiars/entity/BardPetEntity.createAttackGoal(FF)Lio/redspace/ironsspellbooks/entity/mobs/goals/WizardAttackGoal;` — class SHA-256 `9043b00cbf982d6e270a570bae74cd9e821d8fa4c73ad4e16f83f87b6a2a5cb0`; code SHA-256 `126dd33d6558f46211888932286087bd46588c34e83eead032e5c729919688bb`: instancia WizardAttackGoal; speed 1.25, intervalo 40–50; single-use hymn_of_hope, delay 1400–1800 ticks, nível 2–4. Carrega listas de tags ATTACK, DEFENSE, MOVEMENT, SUPPORT; chamada setSpellQuality recebe os parâmetros da factory. Não é aumento direto de dano. [Cadeia de qualidade, fórmula e limites](../EXACT-5.1-TRINKET-GOALS.md). [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Dispatch e aquisição demonstrados abaixo. NO_MUTATION.

## Fechamento estático — goal e aquisição condicional

BardPetEntity → AbstractTerrestrianSpellCastingPet → AbstractSpellCastingPet; os pares herdados original [0,1;0,3] e trinket [0,4;0,6] são selados na [cadeia comum](../EXACT-5.1-TRINKET-GOALS.md). A factory instancia diretamente WizardAttackGoal, sem classe de dispatch intermediária; @65–73 define single-use hymn_of_hope com 1400–1800 e nível inteiro fixo 2–4, @76–77 habilita fleeing, @80–82 passa os floats de qualidade. O consumidor de single-use e níveis pertence ao host Iron's; não confundir argumentos do goal com garantia de cast. As tags stock em data/alshanex_familiars/tags/irons_spellbooks/spells/bard/ têm attack com oito referências opcionais, defense fortissimo, movement vazia, support celestial_chant. Os efeitos dos feitiços de Tunes são autoridade de Tunes, não do trinket. Rota positiva de obtenção: MysteriousOrb.use (code SHA-256 6f96ca3a69ffbc9623ac59717d64f62d0e4bbf727fc20a37d5248d7a575cdf7f) exige advancement anthropologist e Tunes instalado; @22–23 consome 1 orb, @37–66, se BARD_TRINKET holder não nulo, tenta Inventory.add de uma unidade e descarta retorno. A origem do orb permanece na [ficha própria](mysterious-orb.md), sem confundir origem com entrega garantida. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523). Certificado restrito ao contrato do talismã condicional. NO_MUTATION.
