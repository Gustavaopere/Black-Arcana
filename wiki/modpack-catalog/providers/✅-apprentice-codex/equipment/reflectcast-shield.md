# Reflectcast Shield

**Equipamento mágico** · `apprenticecodex:reflectcast_shield`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

Nome oficial de `item.apprenticecodex.reflectcast_shield` em `assets/apprenticecodex/lang/en_us.json`. **Leitura técnica em português.** Solicita uma magia própria em resposta a um bloqueio. O ataque recebido fornece o gatilho e uma referência para o efeito visual.

## Ativação e consumidores

`AbstractImbueShieldItem.initializeSpellContainer` mantém um espaço de magia imbuída (`ISpellContainer`, índice 0). `getPrimarySpellData` exige contagem ativa e conteúdo. O item ainda recebe três ajustes via `CalibrationAdjustmentStorage` em `CUSTOM_DATA` → `ApprenticeCodexCalibrationAdjustments.Slots`. Cada entrada guarda posição e pilha. `ImbueShieldBlockCastEvent` separa as rotas em `LivingShieldBlockEvent`. O ramo dedicado exige ServerPlayer usando o item, lado servidor e dano bloqueado positivo. O genérico exclui este item.

`onReflectcastShieldBlock` em LOWEST chama `ReflectcastShieldRuntime.tryTriggerSpell` (72) antes de zerar o desgaste do evento (79). Sem adiantamento da defesa. Recusa com canalização própria ativa, supressão de disparo por UUID, magia vazia ou incompatível, `MagicData` ausente ou ocupado. `wisdom_shard` único troca magia imbuída e fonte SWORD por seleção de `SpellSelectionManager` e sua fonte. Sem seleção válida nesse caso retorna sem cast.

`canImbueSpell` aceita INSTANT, LONG e CONTINUOUS. Para `canUseConfiguredSpell` os dois últimos exigem Silver Ring de Iron’s em ajuste único. Ambos rejeitam magia nula, vazia ou recast positivo e falha na consulta `getRecastCount(nível, null)`. A verificação usa o nível armazenado antes de `getLevelFor`. A tentativa seguinte usa o nível efetivo.

## Parâmetros e custos

`attemptInitiateCast` precisa aceitar a pilha e a fonte. INSTANT chama `castSpell(..., true)` e `onServerCastComplete(..., false)`. LONG recebe `TriggeredSpellCastHelper.applyLongCastDurationOverride` com zero. O helper mantém o tipo LONG, chama `castSpell` imediatamente, um `onServerCastTick` e o término. O tempo restante de defesa anterior é restaurado ao retomar o uso. Em `tryStartTriggeredCast` os offsets são 54 e 86. Para LONG, `onSpellCooldownAdded(SpellCooldownAddedEvent.Pre)` com pilha de conjuração deste tipo e anel adiciona `max(0, getEffectiveCastTime(nível, jogador))` ticks à recarga corrente. Usa nível 1 quando o nível de cast não é positivo.

O ciclo de `CONTINUOUS` exige `MagicData` livre, nível resolvido por `getLevelFor`, `canBeCastedBy`, `checkPreCastConditions` e `SpellPreCastEvent` aceito. Após `initiateCast` com a mão usada e `onServerPreCast`, `castPulse` revalida `canBeCastedBy` e solicita `castSpell(..., false)` (43) imediatamente e a cada 10 ticks positivos desde o início. `onServerCastTick` é chamado nos ticks válidos. `ContinuousCastDurationSimulation` usa `D = max(1, getCastTime(nível))` e restante `D − clamp(elapsed, 0, Integer.MAX_VALUE)`. Restante negativo é possível. Não há término obrigatório em D. `MagicManagerMixin` evita avanço duplicado em `lambda$tick$0` enquanto a simulação corresponder ao ID ativo.

Soltar ou falhar um pulso encerra o ciclo, solicita cooldown da fonte por `SpellCooldownHelper` (exceto criativo com cooldown desabilitado), chama `onServerCastComplete(..., true)` e limpa a simulação. Na falha preserva o uso do escudo. Perda dos dados, ID divergente ou fim do estado de cast na sincronização descarta a referência ativa no tick.

Durabilidade 1.561 e encantabilidade 22. `applyReflectcastShieldDurability` solicita zero se o dano bloqueado original D < 3 e `1 + floor(D)` nos demais casos, independentemente do disparo. `hurtAndBreak` com perda efetiva ou quebra em t permite nova cobrança a partir de t + 11. A tentativa aceita em t libera outro disparo em t + 10, ainda sujeita à recarga da magia. O primeiro pulso precisa passar na canalização para iniciar essa supressão.

Em Iron’s Spells 3.16.4, `AbstractSpell.castSpell` publica `SpellOnCastEvent` (55) em cada chamada. Para fonte que cobra mana e sem recast, respeitada a configuração de criativo, desconta o custo do evento com piso zero no saldo e sincroniza. `onCast` recebe o nível do evento (142–150). O item mantém `supportsManaBypass = false`. Dano, alvo espacial, potência e área próprios são N/A. Dependem da magia escolhida, com o jogador como conjurador.

## Autoria e ciclo de vida

Os mapas do runtime usam o UUID do jogador e o tempo de jogo. Logout termina o uso e limpa os mapas do jogador. Morte e clone descartam os dados e parada do servidor limpa os mapas. Sem gravação de pulsos ou reinicialização específica por dimensão nesses handlers. A persistência de magia, ajustes e desgaste pertence à pilha. O efeito azul de guarda usa argumento 16 e ponto médio entre os centros das caixas do jogador e da fonte direta, recorrendo ao responsável e por fim ao centro do jogador. O alvo mágico não é selecionado pelo ponto visual. O início de canalização envia `SyncReflectcastShieldEffectPacket` ao usuário apenas com ID coincidente no espaço imbuído.

## Contrato de integração

As APIs de bloqueio e recarga coexistem com temporizadores internos distintos. Uma perk de cadência deve distinguir aceitação, desgaste e cast efetivo. Mastery por sessão confirmada evita somar bloqueio, pacote visual e pulsos. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ReflectcastShield](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/shield/ReflectcastShield.java) · `7cb5972a181fbb23` · [ReflectcastShieldRuntime](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/shield/ReflectcastShieldRuntime.java) · `4f107a9bc51ae020` · [TriggeredSpellCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/TriggeredSpellCastHelper.java) · `13d32ed0891a53db` · [SpellRecastCompatibility](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellRecastCompatibility.java) · `97300aca6f31f9e4` · [AbstractImbueShieldItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/shield/AbstractImbueShieldItem.java) · `47c3c9bb0715565c` · [CalibrationAdjustmentStorage](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/CalibrationAdjustmentStorage.java) · `9616ffffd43f941f` · [ImbueShieldBlockCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/shield/ImbueShieldBlockCastEvent.java) · `2b8eecc26379a908` · [ContinuousCastDurationSimulation](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/continuouscast/ContinuousCastDurationSimulation.java) · `98da72488e31c54f` · [MagicManagerMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/MagicManagerMixin.java) · `eebd6a6e100608b4` · [SpellCooldownHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellCooldownHelper.java) · `b52f68e106f4a23e`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.shield.ReflectcastShield`

**NÃO VERIFICADO em jogo.** Comparar bloqueios em t + 9, 10 e 11 com pouca mana, LONG com anel, canalização interrompida e seleção diferente da magia imbuída.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
