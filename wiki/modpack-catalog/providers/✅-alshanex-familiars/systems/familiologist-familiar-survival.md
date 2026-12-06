# Familiologist Armor — sobrevivência do familiar

**Alshanex’s Familiars 5.1 · passiva de conjunto · contrato técnico estático certificado.**

O conjunto completo Familiologist pode impedir a morte de um familiar vinculado. O Alshanex restaura sua vida, cancela o evento de morte e aplica atordoamento. A FamiliarsLib bloqueia ações durante o efeito e conserva o tempo restante no save. O guia do mod chama esse bônus de *Last stand*. A identidade técnica é `FamiliarsStunHandler.onLivingDeath` associado ao conjunto `familiar_armor`.

## Ativação, alvo e custo

| Campo | Comportamento no publisher 5.1 |
| --- | --- |
| Disparo | `FamiliarsStunHandler.onLivingDeath(LivingDeathEvent)` é inscrito em `HIGHEST`. O handler ignora o cliente e exige uma vítima `AbstractSpellCastingPet` com `getSummoner()` resolvido como `ServerPlayer`. Depois verifica o conjunto completo e a presença do UUID da vítima no roster persistente desse jogador (@7–68). |
| Equipamento | `ArmorSetUtils.hasCompleteFamiliarSet` usa `AFArmorSets.FAMILIAR_SET`. `ArmorSetDefinition.isFullSetEquipped` verifica as quatro stacks equipadas e compara a identidade de cada item. As peças são `familiar_helmet`, `familiar_chestplate`, `familiar_leggings` e `familiar_boots` do Alshanex. |
| Contagem | `FamiliarManager.refreshSummonedFamiliars` percorre os UUIDs salvos e consulta as entidades disponíveis no `ServerLevel` do invocador. Aceita a classe de familiar e exige `getSummoner().is(dono)`. A rotina reconcilia o conjunto de invocados no attachment do jogador, e `getSummonedFamiliarCount` devolve seu tamanho. Esse método de reconciliação não filtra explicitamente por `isAlive`. A inclusão da vítima durante o evento deve ser conferida em jogo. |
| Alvo, dano e geometria | A ação afeta apenas a vítima do evento (@136–151). Ela não usa raio, raycast, posição da mira ou facção para seleção. Não cria projétil ou hitbox e não lê `DamageSource`. O efeito dura pelo contador da entidade. |
| Custo e cooldown | O equipamento e o vínculo são os requisitos. O handler não cobra mana, stamina, durabilidade ou consumível e não registra cooldown separado. Com `alshanex_familiars:cracked_hourglass` equipado no inventário Curios do dono, a duração cai à metade por divisão inteira (@111–132). O item pertence à tag `curios:familiar_trinket` e continua equipado. |

## Duração e ciclo de vida

`Config.STUN_TIME_PER_FAMILIAR` registra a chave de servidor `stunTimePerFamiliar` em segundos. O padrão é **5**, com intervalo declarado de **1 a 2.147.483.647**. O handler calcula `20 × segundos × max(1, invocados)` em `int` e só então divide por dois se o Curio estiver equipado (@76–132).

| Familiares invocados contados | Tempo padrão | Com Cracked Hourglass |
| ---: | ---: | ---: |
| 0 ou 1 | 100 ticks | 50 ticks |
| 2 | 200 ticks | 100 ticks |
| 3 | 300 ticks | 150 ticks |

1. **Entrada.** O Alshanex chama `setHealth(getMaxHealth())`, `setCanceled(true)` e `setStunned(true, ticks)`, nessa ordem (@136–151). Na FamiliarsLib, `setStunned` grava `DATA_STUNNED` sincronizado e `stunTimer`, limpa o alvo e para a navegação (@4–32).
2. **Durante o efeito.** `AbstractSpellCastingPet.tick` chama primeiro o tick da classe base. O cliente gera partículas e o servidor chama `handleStunTick` (@58–97). Se houver cast ativo, esse handler chama `cancelCast` (@14–23). No Iron’s, o caminho do servidor sincroniza o cancelamento e chama `castComplete`. Se a magia continuar associada ao cast, esse método pode invocar `onServerCastComplete(..., false)`. A FamiliarsLib condiciona `hurt`, `isImmobile`, `canAttack`, `travel`, `canBeAffected`, `isPickable` e `canBeSeenAsEnemy` ao estado, diretamente ou por seus helpers.
3. **Expiração.** O servidor decrementa o contador positivo por tick processado. Ao chegar a zero, `handleStunTick` chama `setStunned(false, 0)` e solicita `heal(getMaxHealth())` (@27–61). Configurações extremas podem estourar as multiplicações de 32 bits. Um contador inicial não positivo fica fora da recuperação automática desse método.
4. **Persistência.** `addAdditionalSaveData` grava `IsStunned` (booleano) e `StunTimer` (inteiro) no NBT (@320–338). `readAdditionalSaveData` chama `setStunned` se ambas as chaves existirem (@541–575). O save guarda os ticks restantes, sem usar um prazo absoluto do mundo.

## Autoridade e integração com perks

O Alshanex decide a elegibilidade e a duração. A FamiliarsLib mantém vínculo, contagem, movimento, persistência e recuperação. O Iron’s fornece `OwnerHelper.getAndCacheOwner` e o ciclo de cancelamento do cast. O ID do invocador identifica o dono do familiar. A autoria do golpe pertence à cadeia de dano que disparou o evento.

O handler de ressurreição da FamiliarsLib declara prioridade `HIGH`, abaixo do `HIGHEST` do Alshanex. Ele contém rotas próprias para o avanço de necromancia com débito de **80 mana** e para um totem vinculado. O guia do Alshanex lista necromancia, totem e bônus da armadura nessa ordem em `guide.alshanex_familiars.health.1` no `en_us.json`.

O NeoForge 21.1.248 do build do Black Arcana usa EventBus 8.0.5. Nesse dispatcher, `HIGHEST` roda antes de `HIGH` e a opção `receiveCanceled` tem valor padrão `false`. As duas anotações omitem essa opção. Nesse par de listeners, o cancelamento feito pelo Alshanex impede a execução do handler da FamiliarsLib se o evento chegar a `HIGH` ainda cancelado. A entrega com os demais listeners do modpack deve ser conferida em jogo. [POM do NeoForge](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.248/neoforge-21.1.248.pom) · [Fonte do EventBus 8.0.5](https://maven.neoforged.net/releases/net/neoforged/bus/8.0.5/bus-8.0.5-sources.jar)

`AbstractSpellCastingPet.die` chama `onDeathHelper` no servidor e notifica `FamiliarDeathStorageHandler` quando a flag de casa está ativa e `housePosition` existe. As duas chamadas antecedem `super.die` (@11–37). O helper pode enviar mensagem ao jogador dono se a gamerule permitir. Se a posição resolver um bloco da classe de armazenamento de familiares, `handleFamiliarDeath` tenta remover o UUID dos conjuntos `outsideFamiliars` e `storedFamiliars`. Uma remoção pode limpar a entrada de alojamento em `FamiliarSavedData` e dispara sincronização (@19–68).

Para Black Arcana, Enshrouded e RPG Skill Tree, a aplicação e a expiração do atordoamento representam transições de estado do familiar. Mensagens e mudanças no alojamento podem começar antes do cancelamento da morte. Crédito de kill e Mastery exigem evidência própria do resultado final. O contrato do conjunto cobre o bônus de sobrevivência. Os outros bônus do Familiologist e os efeitos próprios do Curio exigem fichas específicas.

## Evidência e QA

O selo verifica tamanho, SHA-1 e SHA-256 dos publishers de Alshanex 5.1, FamiliarsLib 2.1 e Iron’s Spells 3.16.4. A sonda confere classes, instruções compiladas, anotações dos handlers e recursos de equipamento. A identidade do perfil instalado e a execução em jogo seguem pendentes. `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`. [Selo binário](../../../../../docs/qa/alshanex_51_familiar_stun.json) · [Sonda de reprodução](../../../../../docs/qa/alshanex_51_familiar_stun.py) · [Alshanex 5.1](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347) · [FamiliarsLib 2.1](https://www.curseforge.com/minecraft/mc-mods/familiarslib/files/9681334) · [Iron’s 3.16.4](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219)

- Medir a contagem durante um golpe fatal com 0, 1 ou 2 familiares presentes. Cobrir roster divergente, armadura incompleta, dois donos e familiares em dimensões distintas.
- Verificar cancelamento e retomada de cast, cura e persistência após descarregar o chunk e reiniciar o servidor. Conferir se a retomada preserva os ticks salvos.
- Testar os requisitos simultâneos de armadura, totem e necromancia. Correlacionar cancelamento, mensagem, armazenamento, drops e crédito de kill/Mastery antes de usar o evento para perks.
