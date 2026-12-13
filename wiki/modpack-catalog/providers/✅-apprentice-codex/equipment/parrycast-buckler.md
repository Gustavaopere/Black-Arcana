# Parrycast Buckler

**Equipamento mágico** · `apprenticecodex:parrycast_buckler`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

Nome oficial de `item.apprenticecodex.parrycast_buckler` em `assets/apprenticecodex/lang/en_us.json`. **Leitura técnica em português.** Uma defesa perfeita concede uma tentativa de magia ou redução de recarga e uma tolerância ao soltar o item.

## Ativação e consumidores

`AbstractImbueShieldItem.initializeSpellContainer` mantém um espaço de magia imbuída (`ISpellContainer`, índice 0). `getPrimarySpellData` exige contagem ativa e conteúdo. O item ainda recebe três ajustes via `CalibrationAdjustmentStorage` em `CUSTOM_DATA` → `ApprenticeCodexCalibrationAdjustments.Slots`. Cada entrada guarda posição e pilha. `ImbueShieldBlockCastEvent` separa as rotas em `LivingShieldBlockEvent`. O ramo dedicado exige ServerPlayer usando o item, lado servidor e dano bloqueado positivo. O genérico exclui este item.

`ParrycastBuckler.use` herda `primeImmediateShieldBlock` que adianta o uso em 5 ticks quando a pilha em uso corresponde e sua duração supera 5. Na ação aceita registra tempo inicial e limpa a trava da sessão no jogador. `onParrycastBucklerBlock` em HIGH chama `handlePerfectGuard`, zera o desgaste do evento (91) e calcula desgaste próprio. `isPerfectGuard` exige marca inicial e `agora − início ≤ perfectGuardTicks`. Não verifica limite inferior. Cada defesa perfeita repõe a tolerância. Apenas a primeira marca a sessão e chama `tryCastOrReduceCooldown`, antes de saber se a magia funcionará.

`canImbueSpell` admite INSTANT ou LONG sem recast. `canUseConfiguredSpell` habilita LONG apenas com o ajuste único Silver Ring de Iron’s. `SpellRecastCompatibility` exige `getRecastCount(nível, null) ≤ 0` e rejeita exceção. Com `wisdom_shard` único consulta a seleção e sua fonte. Se a seleção for nula recorre à magia imbuída e SWORD. Dados vazios impedem a tentativa. O nível efetivo é `getLevelFor`. Incompatibilidade exibe aviso.

## Parâmetros e custos

- Se o mapa de cooldown contém a magia, nenhuma conjuração é tentada. `reduceCooldown` decrementa `max(1, ceil(0,1 × máximo))` ticks se máximo positivo, senão `max(1, ceil(0,2 × max(0, restante)))`. Sincroniza após cada decremento. Com Wisdom Shard percorre todas as entradas, ainda condicionado à presença da magia escolhida no mapa.
- Sem essa entrada, adiciona temporariamente `max(0, getManaCost(nível) − saldo)` (203). `attemptInitiateCast` precisa aceitar a pilha e a fonte. INSTANT chama `castSpell(..., true)` e `onServerCastComplete(..., false)`. LONG recebe `TriggeredSpellCastHelper.applyLongCastDurationOverride` com zero. O helper mantém o tipo LONG, chama `castSpell` imediatamente, um `onServerCastTick` e o término. O tempo restante de defesa anterior é restaurado ao retomar o uso. Os offsets 345 e 379 distinguem os caminhos. Se a tentativa falha devolve o empréstimo com piso zero. Se aceita, reserva por UUID. `ItemManaBypassCastEvent.onSpellCast` zera o custo quando `supportsManaBypass` aceita a magia (INSTANT ou LONG, sem recast **no nível 1**) e retira o empréstimo. Também libera a reserva em caso incompatível, no tick sem cast e ao sair. A diferença entre nível 1 e efetivo merece teste. Retoma a defesa somente com a mesma pilha não vazia.
- `Items.ParrycastBuckler` em `ParrycastBucklerServerConfig` tem `perfectGuardTicks = 10`, `releaseCooldownTicks = 40` e `perfectGuardReleaseCooldownGraceTicks = 40`, cada um entre 0 e 72.000 ticks. `perfectGuardReleaseCooldownGraceUses = 1`, faixa 0…1.000.000. Reposição exige tempo e usos positivos. Em `releaseUsing` gasta um uso para dispensar cooldown se o tempo decorrido estiver em [0, tolerância]. Invalidez ou esgotamento limpa os dados. Fora da tolerância aplica a recarga do item se positiva e ainda ausente. Defesa imperfeita em `finishFailedGuard` aplica a recarga e interrompe o uso se a pilha permanece em uso. `ParrycastBucklerAttackEvent` em `LivingDamageEvent.Pre` com dano novo positivo também para o uso, sem chamar diretamente o método de recarga.
- Durabilidade 1.561, encantabilidade 22. OFFHAND recebe modificadores e admite Alacrity e Tense diretamente. Dano original bloqueado D < 3 custa zero. Caso contrário pede 1 se perfeita ou `1 + floor(D)` se imperfeita. Suprime até a diferença de ticks do último desgaste confirmado na pilha superar `perfectGuardTicks`. Alvo e dano próprios de cast são N/A. São definidos pela magia.

## Autoria e ciclo de vida

O jogador é o conjurador. `getPersistentData` do jogador leva as marcas `ApprenticeCodexParrycastBucklerUseStart` e `…Triggered`. A pilha guarda em `CUSTOM_DATA` os sufixos `DurabilityTick`, `GraceTick` e `GraceUses` sob o mesmo prefixo. `LocalPlayerParrycastBucklerMixin` restaura entrada lateral e frontal no cliente durante uso. A animação de saída de 10 ticks não controla a janela do servidor.

## Contrato de integração

O evento e a consulta de cooldown são pontos observáveis. Uma perk de tolerância precisa respeitar o uso por sessão, os temporizadores da pilha e o empréstimo transitório. Mastery por defesa confirmada deve evitar recompensar cada cooldown reduzido. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ParrycastBuckler](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/shield/ParrycastBuckler.java) · `d6e109575bfe9f17` · [ParrycastBucklerServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ParrycastBucklerServerConfig.java) · `b80900c6d87d6686` · [ParrycastBucklerAttackEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/shield/ParrycastBucklerAttackEvent.java) · `d09434240006ced8` · [LocalPlayerParrycastBucklerMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/LocalPlayerParrycastBucklerMixin.java) · `f81466c45b77b8cd` · [ItemManaBypassCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/ItemManaBypassCastEvent.java) · `d4600a461a630120` · [TriggeredSpellCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/TriggeredSpellCastHelper.java) · `13d32ed0891a53db` · [SpellRecastCompatibility](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellRecastCompatibility.java) · `97300aca6f31f9e4` · [AbstractImbueShieldItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/shield/AbstractImbueShieldItem.java) · `47c3c9bb0715565c` · [CalibrationAdjustmentStorage](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/CalibrationAdjustmentStorage.java) · `9616ffffd43f941f` · [ImbueShieldBlockCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/shield/ImbueShieldBlockCastEvent.java) · `2b8eecc26379a908`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.shield.ParrycastBuckler`

**NÃO VERIFICADO em jogo.** Comparar t = 10 e 11, segunda defesa na mesma sessão, troca de pilha, cooldown global com Wisdom Shard e nível com recast divergente.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
