# Hunter Smelling Loot

**✅ Contrato técnico estático certificado — ação específica do Hunter Alshanex, consumidor FamiliarsLib 2.1.**

## 1. Identidade e proveniência

Ação de marcação de alvos do Hunter, descrita pelo [publisher](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/familiars). Alshanex Familiars 5.1, mod ID alshanex_familiars, CF 9681347, JAR alshanex_familiars-1.21.1_v5.1.jar, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; Minecraft 1.21.1 / NeoForge / Java 21. Consumidor pertence à FamiliarsLib 2.1; prova exata no [replay 47972031659/job 147160212135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47972031659/job/147160212135). Igualdade binária instalada não demonstrada. Interação do Hunter Alshanex, distinta de Hunter Watcher; não criar spell ID nem contar novamente mecanismo genérico da biblioteca.

## 2. Ativação e condições

`net/alshanex/familiarslib/entity/AbstractSpellCastingPet.mobInteract(Player,InteractionHand)InteractionResult`, classe SHA-256 `cd6e50db1ec21d2f519336d89a644ddefefa2c45eb5f0386c02b9f7a44eebc57`, corpo `3cd6bfacdca443920480297d3d693d23483a6f959810b001ff9e19a60ad3edf7`. Lê stack da mão @0–5. Ramo casa @6–191 retorna antes da marcação se getIsInHouse e housePosition não nulo. Interação de sentar com item adequado e dono correspondente @192–281 também retorna antes. @282–310 exige lado servidor, UUID de dono não nulo e igual ao jogador. Consumível não PASS @349–367, berry @368–502, alimentação com HP faltante @503–587 têm precedência. @588–603 exige isHunterPet() verdadeiro, stack não nula e diferente por referência de ItemStack.EMPTY (não chamada isEmpty). O override isHunterPet() do Hunter concreto e o default da base foram comprovados abaixo.

## 3. Efeitos e targeting

Extrai Item da stack @606–610. Level.getEntities exclui entidade de origem e usa bounding box do familiar inflada 20.0 em cada eixo @612–639 (não esfera). Predicado @634 vincula lambda$mobInteract$6(Item,Entity)Z, SHA-256 `72824236f8a6e6455e47d0976e07a6546a7f5de792625516501cffb587dcc788`: LivingEntity @1–4, cast a ServerLevel, FamiliarHelper.canDropItem(level,entity,item) verdadeiro @7–19 e tipo não integrante de HUNTER_CANNOT_MARK @22–32. ModTags.<clinit> SHA-256 `0362159f48b1351c27ca79d3d6a1bb51d6d4b0c5ce5f2d0a7a9067684631b649` @76–93 declara entity type tag `familiarslib:hunter_cannot_mark`. Conteúdo stock e algoritmo canDropItem fechados abaixo; não inferir probabilidade de drop de tabela modificada.

## 4. Parâmetros e efeitos secundários

Para cada LivingEntity @644–711 solicita MobEffects.GLOWING, 200 ticks (10 s nominais), amplificador 0, ambient=false, visible=true via MobEffectInstance(Holder,int,int,boolean,boolean). Retorno de addEffect descartado @711; não afirmar aplicação garantida. Não há teste explícito de linha de visão, mana, dano, limite de quantidade, consumo do item ou cooldown nesse ramo. @715–721 retorna super.mobInteract; retorno delegado à interação genérica do host, após solicitar Glowing; sem débito próprio demonstrado. Não há prêmio de loot direto pela marcação.

## 5. Localizadores

`HunterPetEntity` do Alshanex, classe SHA-256 `b459dcd0563c5a1571180be2a58bc48e347233554b0a0912076d4aee320ad0c7`, estende AbstractTerrestrianSpellCastingPet da FamiliarsLib. registerGoals()V (corpo `c5548e13b3bb69cb2968988233cbb30bbbe20f90e66ed3ef04b95c6d068aecee`) registra Watcher e alvo skeleton, não marcação; ver [Hunter Watcher](hunter-watcher.md). Dispatch concreto, tag e cadeia canDropItem comprovados abaixo. Não confundir items_from_sniffing.json (loot vanilla do Sniffer para Crystal Berry) com Hunter.

## 6. Autoria, estado e interoperabilidade

Autoridade de interação no servidor, seleção centrada no familiar, UUID comparado ao dono. Overload de addEffect não recebe autoria explícita. Persistência/duração real seguem engine; nenhum estado próprio de marcação persistido demonstrado. Pontos observáveis: range, tag, algoritmo de busca, duração/amplificador. Não premiar por tentativa de addEffect, não contabilizar como cast, kill ou geração de loot.

## 7. Validação e limites

Reproduzir sonda existente docs/qa/alshanex_51_switcheroo.py com publishers pinados conforme [prova Switcheroo](../EXACT-5.1-SWITCHEROO.md), extração ALSHANEX_51_NEXT e recursos/bindings. Replays aprovados citados nesta ficha; prova complementar abaixo. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## 8. Fechamento SHA-exato — dispatch e teste probabilístico de loot

[Replay publisher 47978802747 / job 147182790030](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47978802747/job/147182790030) SUCCESS. `HunterPetEntity.isHunterPet()Z`, corpo SHA-256 `95ef737cd8a13db65e3eb3c18e8816a5179dcbdf341309522ab00e95d5aae6d2`, retorna true @0–1; `AbstractSpellCastingPet.isHunterPet()Z`, `42ca1f85243342bd41983ab86f2235408fa46ded7466d4525196f66b9dbb5f3e`, retorna false. Binding virtual @589 resolve o override para Hunter do Alshanex (não enum presumido, nem exclusivo de outros addons).

`net/alshanex/familiarslib/util/familiars/FamiliarHelper`, classe `fdc8cfc7c83b265becad15ca57871100915fc60fe008e0d47b502e58ae40814e`; canDropItem(ServerLevel,Entity,Item)Z `0d332c9e165c23b14b447b6580e60c5793af4957e59551160bf99d9e944e5098`. Exclui não LivingEntity e loot table nula @0–29. Resolve tabela pela registry recarregável do servidor @30–42. Cria LootParams com THIS_ENTITY=alvo, ORIGIN=posição do alvo, DAMAGE_SOURCE=generic(), param set ENTITY @47–88. **Executa getRandomItems(LootParams) uma vez por candidato** @90–97, testa anyMatch @99–117 com lambda `ff455976a20ee801ed8e25cb4c33ac9d4df2d7fdf8f6c2db790156a171924e78`: identidade por referência de ItemStack.getItem()==item apresentado, não tag/NBT/contagem. Resultado é uma rolagem de loot, não conjunto de todos os drops possíveis: falsos negativos aleatórios e condicionados a contexto são inerentes. Não fornece ATTACKING_ENTITY, DIRECT_ATTACKING_ENTITY ou LAST_DAMAGE_PLAYER explicitamente; tabelas que exigem esses parâmetros podem não produzir o item. Efeitos de GLMs, RNG e datapacks pertencem ao host e à configuração implantada; a lista retornada não é entregue ao jogador nem spawnada pelo consumidor.

Tag stock `data/familiarslib/tags/entity_type/hunter_cannot_mark.json` SHA-256 `8e3500850dc06738085bc32a28367a66884b415b04cad6ad3e2e9e9d2e75cd6a`: replace=false, values=[]; datapacks podem acrescentar exclusões. A base Iron's AbstractSpellCastingMob estende PathfinderMob e não declara override de mobInteract na [fonte nominal 3.16.4](https://github.com/iron431/irons-spells-n-spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob.java) (blob 894c1115043a0fa6ae20cf71c86fea86169b5436); o invokespecial pós-marcação devolve o resultado da interação herdada, não é um requisito para que a tentativa de efeito anterior ocorra. Não afirmar SUCCESS nem ausência de custo de outro comportamento injetado pelo modpack. O ramo de marcação não consome stack, mana ou cooldown por si. Sem novo spell/cast, sem drops concedidos, sem autoria explícita do efeito e sem hook mutador. Eventuais efeitos colaterais do loot pipeline são fronteiras de integração, não autorização de chamar getRandomItems extra. NO_MUTATION, fail-closed.
