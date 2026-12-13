# Quickcast Scroll Cartridge

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Disponibiliza o pergaminho escolhido e uma carga compartilhada para conjurar durante o cooldown da magia.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `QUICKCAST_SCROLL_CARTRIDGE` → `apprenticecodex:quickcast_scroll_cartridge`. Encaixe declarado em `data/curios/tags/item/back.json` e `data/curios/tags/item/belt.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Restringe a um cartucho equipado. Cada um dos três ajustes com `SCROLLWOVEN_PARCHMENT` abre uma posição além da inicial, máximo quatro. Usa seleção válida ou primeira válida e resolve `TranscendenceHelper`. `SpellSelectionEvent` LOW oferece a opção `apprenticecodex_quickcast_cartridge` índice 0. Os dois caminhos de iniciação em `Utils` são redirecionados nesse slot. O pacote dedicado exige jogador vivo, não espectador, equipado e ID esperado igual à seleção real. A pista de alvo do pacote só existe até o `finally` da tentativa.

`initiate` interrompe recarga manual e reavalia o estado no servidor. Rejeita morte, espectador, bloqueio de Mirage Avoidance e seleção ausente. Outra conjuração da mesma magia é cancelada sem reinício. Com outra magia, tenta cancelar e só prossegue se liberou. Usa `attemptInitiateCast` com `getLevelFor`, `SPELLBOOK` e o slot do cartucho.

## Efeitos e parâmetros

Se a magia está em cooldown, salvo criativo isento, exige carga pronta. O desvio da consulta `PlayerCooldowns.isOnCooldown` em `canBeCastedBy` é local à tentativa, ao jogador e à magia. Pré-reserva a carga e só gasta uma vez em `beforeEffect`, antes de `onCast`, com fonte, IDs e slot correspondentes. Iniciação falha libera a reserva. Um pulso contínuo adicional não cobra nova carga. Mana, alvo, área, duração e efeito continuam vinculados à magia selecionada. Sem consumo de pergaminho por este fluxo. Chegar ao ponto de gasto não comprova efeito aceito.

Espera automática em ticks = `max(mínimo, ceil(max(0, cooldown efetivo SPELLBOOK) × multiplicador))` com saturação em `Long.MAX_VALUE`. Mínimo 60 [1, 2147483647] e multiplicador 1 [`Double.MIN_NORMAL`, `Double.MAX_VALUE`]. Sem carga, uma tentativa avisa e a segunda em tick distinto até 20 ticks depois, sem reserva nem cast remanescente, interrompe uso do item e inicia recarga manual de 60 ticks [1, 2147483647]. Vence o primeiro prazo. Dano positivo pós-evento, ataque, interação, uso de item, seleção, troca do equipamento ou início de cast podem interromper a manual. `interruptReload` processa a conclusão já devida antes de limpar o prazo.

## Autoria, estado e rede

A pilha guarda `QuickcastCartridgeCalibration` com `Scrolls` e `SelectedScrollIndex`. No jogador, NBT `recoveryUntil` e `recoveryDuration` usam tempo do Overworld, corrigido após carregamento em caso de recuo. Reserva em memória por UUID, confirmação e recarga manual transitórias. `PlayerTickEvent.Pre` compara identidade e componentes do cartucho e pode cancelar o cast se mudar. Morte, logout e mudança de dimensão descartam estado transitório. `SyncQuickcastCartridgePacket` espelha prazos, disponibilidade e reserva ao dono.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [QuickcastScrollCartridge](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/quickcastscrollcartridge/QuickcastScrollCartridge.java) — `getEnabledCalibrationScrollSlotCount(ItemStack)` @0–43, `getSelectedScrollIndex(ItemStack)` @0–68, `getResolvedSelectedSpellData(ItemStack)` @0–8.
- [QuickcastCartridgeEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/quickcastscrollcartridge/QuickcastCartridgeEvents.java) — `onSelection(SpellSelectionManager$SpellSelectionEvent)` @0–36, `onTick(PlayerTickEvent$Pre)` @0–25, `onDamage(LivingDamageEvent$Post)` @0–30.
- [QuickcastCartridgeUtilsMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/QuickcastCartridgeUtilsMixin.java) — `cartridgeCast(AbstractSpell, ItemStack, int, Level, Player, CastSource, boolean, String)` @0–46.
- [ClientQuickcastCartridgePacket](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/network/packet/ClientQuickcastCartridgePacket.java) — `handleOnServer(ClientQuickcastCartridgePacket, ServerPlayer)` @0–92.
- [QuickcastCartridgeCasting](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/quickcastscrollcartridge/QuickcastCartridgeCasting.java) — `initiate(ServerPlayer)` @0–453, `beforeEffect(ServerPlayer, AbstractSpell, CastSource, MagicData)` @0–126, `validate(ServerPlayer)` @0–103.
- [AbstractSpellMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/AbstractSpellMixin.java) — `apprentice_codex$checkCastingCooldown(PlayerCooldowns, AbstractSpell, int, CastSource, MagicData, Player)` @0–31.
- [QuickcastCartridgeCharge](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/quickcastscrollcartridge/QuickcastCartridgeCharge.java) — `requestReload(ServerPlayer)` @0–154, `tick(ServerPlayer)` @0–263, `interruptReload(ServerPlayer)` @0–42.
- [QuickcastCartridgeChargeState](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/capability/codexspelldata/spellstates/QuickcastCartridgeChargeState.java) — `recoveryTicks(int, double, int)` @0–36, `consume(long, long)` @0–21, `repairAfterLoad(long)` @0–43.
- [QuickcastCartridgeServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/QuickcastCartridgeServerConfig.java) — `define(ModConfigSpec$Builder)` @0–8.

## Interoperabilidade e validação

Eventos de seleção e alteração de Curios são reais. A reserva e a chamada anterior ao efeito são pontos de observação distintos. Uma perk de recuperação deve preservar o relógio persistente e a unicidade do gasto. Para Mastery, correlacionar cast e efeito sem contar o pedido ou o aviso. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, comparar cancelamento antes do efeito, canalização, confirmação aos 20 e 21 ticks, troca no último tick e reconexão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
