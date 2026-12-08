# Hunter Smelling Loot

**⚠️ Contrato parcial — interação, efeito e filtro de exclusão comprovados; binding do tipo Hunter e consumidor de loot pendentes.**

## 1. Identidade e proveniência

Ação de marcação de alvos do Hunter, descrita pelo [publisher](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/familiars). Alshanex Familiars 5.1, mod ID alshanex_familiars, CF 9681347, JAR alshanex_familiars-1.21.1_v5.1.jar, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; Minecraft 1.21.1 / NeoForge / Java 21. Consumidor pertence à FamiliarsLib 2.1; prova exata no [replay 47972031659/job 147160212135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47972031659/job/147160212135). Igualdade binária instalada não demonstrada. Interação do Hunter Alshanex, distinta de Hunter Watcher; não criar spell ID nem contar novamente mecanismo genérico da biblioteca.

## 2. Ativação e condições

`net/alshanex/familiarslib/entity/AbstractSpellCastingPet.mobInteract(Player,InteractionHand)InteractionResult`, classe SHA-256 `cd6e50db1ec21d2f519336d89a644ddefefa2c45eb5f0386c02b9f7a44eebc57`, corpo `3cd6bfacdca443920480297d3d693d23483a6f959810b001ff9e19a60ad3edf7`. Lê stack da mão @0–5. Ramo casa @6–191 retorna antes da marcação se getIsInHouse e housePosition não nulo. Interação de sentar com item adequado e dono correspondente @192–281 também retorna antes. @282–310 exige lado servidor, UUID de dono não nulo e igual ao jogador. Consumível não PASS @349–367, berry @368–502, alimentação com HP faltante @503–587 têm precedência. @588–603 exige isHunterPet() verdadeiro, stack não nula e diferente por referência de ItemStack.EMPTY (não chamada isEmpty). ID exato do tipo aceito e cadeia de resolução ainda precisam de prova binária.

## 3. Efeitos e targeting

Extrai Item da stack @606–610. Level.getEntities exclui entidade de origem e usa bounding box do familiar inflada 20.0 em cada eixo @612–639 (não esfera). Predicado @634 vincula lambda$mobInteract$6(Item,Entity)Z, SHA-256 `72824236f8a6e6455e47d0976e07a6546a7f5de792625516501cffb587dcc788`: LivingEntity @1–4, cast a ServerLevel, FamiliarHelper.canDropItem(level,entity,item) verdadeiro @7–19 e tipo não integrante de HUNTER_CANNOT_MARK @22–32. ModTags.<clinit> SHA-256 `0362159f48b1351c27ca79d3d6a1bb51d6d4b0c5ce5f2d0a7a9067684631b649` @76–93 declara entity type tag `familiarslib:hunter_cannot_mark`. Conteúdo stock e algoritmo canDropItem pendentes; não inferir probabilidade de drop.

## 4. Parâmetros e efeitos secundários

Para cada LivingEntity @644–711 solicita MobEffects.GLOWING, 200 ticks (10 s nominais), amplificador 0, ambient=false, visible=true via MobEffectInstance(Holder,int,int,boolean,boolean). Retorno de addEffect descartado @711; não afirmar aplicação garantida. Não há teste explícito de linha de visão, mana, dano, limite de quantidade, consumo do item ou cooldown nesse ramo. @715–721 retorna super.mobInteract; verificar consumidor antes de concluir ausência de custo posterior. Não há prêmio de loot direto pela marcação.

## 5. Localizadores

`HunterPetEntity` do Alshanex, classe SHA-256 `b459dcd0563c5a1571180be2a58bc48e347233554b0a0912076d4aee320ad0c7`, estende AbstractTerrestrianSpellCastingPet da FamiliarsLib. registerGoals()V (corpo `c5548e13b3bb69cb2968988233cbb30bbbe20f90e66ed3ef04b95c6d068aecee`) registra Watcher e alvo skeleton, não marcação; ver [Hunter Watcher](hunter-watcher.md). Pendente confirmar dispatch concreto, tag e cadeia canDropItem. Não confundir items_from_sniffing.json (loot vanilla do Sniffer para Crystal Berry) com Hunter.

## 6. Autoria, estado e interoperabilidade

Autoridade de interação no servidor, seleção centrada no familiar, UUID comparado ao dono. Overload de addEffect não recebe autoria explícita. Persistência/duração real seguem engine; nenhum estado próprio de marcação persistido demonstrado. Pontos observáveis: range, tag, algoritmo de busca, duração/amplificador. Não premiar por tentativa de addEffect, não contabilizar como cast, kill ou geração de loot.

## 7. Validação e limites

Reproduzir sonda existente docs/qa/alshanex_51_switcheroo.py com publishers pinados conforme [prova Switcheroo](../EXACT-5.1-SWITCHEROO.md), extração ALSHANEX_51_NEXT e recursos/bindings. Replay citado aprovado no HEAD anterior; novas extrações isHunterPet, FamiliarHelper, super.mobInteract e tag ainda não executadas. Sem novo certificado até completar lacunas. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
