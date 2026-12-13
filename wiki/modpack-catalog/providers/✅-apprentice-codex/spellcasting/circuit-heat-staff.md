# Circuit Heat Staff

**Cajado de sobrecarga** · `apprenticecodex:circuit_heat_staff`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Troca a espera restante de uma magia por custo progressivo. A cadeia do jogador e o aquecimento do próprio item têm relógios separados.

## Ativação e consumidores

`CircuitHeatStaffRightClickItemEvent.onRightClickItem` intercepta `PlayerInteractEvent.RightClickItem` em `HIGHEST` e cancela se `use` devolver algo diferente de `PASS`. Seleção vazia passa. O cliente em cast ou aguardando cooldown pode consumir o clique localmente. `useServer` usa mão, nível efetivo e `CastSource` da seleção. `tryInitiateSelectedCast` pede cancelamento de outro spell ativo, prioriza recast antes da trava térmica e, sem cooldown, limpa a cadeia só quando `attemptInitiateCast` aceita.

Em `useBypassingCooldown`, é preciso achar a instância de cooldown e passar pelos limites do servidor. `removeCooldown` @139 → `reserveOverheatCast` @168 → `attemptInitiateCast` @183. Recusa restaura a instância @202 e limpa reserva. Aceite chama `applyAfterBypass` @219. `SpellOnCastEvent` de servidor com ID correspondente e cajado no `MagicData` recebe `setManaCost`. A reserva sobrevive a pulsos contínuos compatíveis. Não há novo débito manual desse custo no próprio cajado.

## Parâmetros e custos

- `StaffTier` usa 3 e −3 nos parâmetros de combate, poder geral +0,10 e fogo e relâmpago +0,05 cada por `ADD_MULTIPLIED_BASE`. N/A para área, alvo, projétil e dano de spell independentes do cajado, todos delegados ao spell escolhido.
- `B = spell.getManaCost(nível)`, `R` ticks restantes não negativos, `n` profundidade ativa +1 ou 1. `getAdditionalManaCost` cobra extra `max(1, ceil(B × (0,10n + 0,10n²) × R/200))` com entradas e multiplicador positivos, senão 0. Reserva `B + extra` e a exibição contínua multiplica por `20 / CONTINUOUS_CAST_TICK_INTERVAL` em divisão inteira. Coeficientes configuráveis 0…100, referência 1…72.000. Lista proibida vazia e teto de `R` 0 (desativado, configurável até 72.000).
- `E` é o cooldown efetivo não negativo em ticks. `WeaponImbueCooldownHelper` escolhe a menor base positiva entre cooldown nativo e descontos elegíveis de Craftsmans Delight e botas Magi Agent, preservando zero. Trunca o produto pela redução `2 − Utils.softCapFormula(COOLDOWN_REDUCTION)` e, só em `SWORD`, `SWORDS_CD_MULTIPLIER`. Aceite com `E > 0` renova a cadeia por `E` ticks.
- Se o custo positivo reservado esgotaria a mana corrente, o evento aquece uma única vez por reserva. A duração é `max(200, ceil((E + R) × 1))` por padrão. Multiplicador 0…100, mínimo 0…72.000, teto 0 desativado, limitado a 2³¹−1. O teste usa saldo no evento, sem garantir o valor líquido após outros handlers.
- `CircuitHeatStaffCoolingHandler.onEntityItemUpdate` mantém o item largado sem expiração. No servidor por padrão a cada 10 ticks retira 200 ticks de aquecimento. Procura fonte de água ou neve fofa na posição e abaixo, depois caldeirão na posição. Exige Y relativo menor que `(6 + 3 × nível)/16` e topo da caixa acima de 0,25 no caldeirão. A cada três operações consecutivas no mesmo alvo consome a fonte ou reduz um nível de água. Neve não é consumida. Consumos e processo são configuráveis separadamente, intervalo e contagem 1…72.000 e redução 0…72.000.

## Autoria e ciclo de vida

`PENDING_OVERHEAT_CASTS` é transitório por UUID. ID ou item incompatível, fim de cast em `PlayerTickEvent.Post` ou logout desfazem a reserva. A cadeia fica em `ApprenticeCodexCircuitHeatStaffOverheat` nos dados persistentes por jogador e spell, com `ChainDepth`, `ExpireGameTime` e `LastAppliedCooldownTicks`, com sincronização ao cliente. `CUSTOM_DATA` guarda `CircuitHeatStaffOverheatExpireGameTime` e `CircuitHeatStaffOverheatDurationTicks` na pilha. O servidor repara prazos inconsistentes e retira os expirados. A entidade de item acompanha `TargetKey` e `ProcessCount`, reiniciando a sequência ao perder o alvo.

## Contrato de integração

`SpellOnCastEvent` é um evento real. `getAdditionalManaCost` e `reduceStaffOverheatTicks` são locais para avaliar hipotéticas perks separadas. Mastery deve considerar o resultado do cast, sem duplicar por clique ou reserva. Preservar proteção de mundo no consumo de água. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[CircuitHeatStaff](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/circuitheatstaff/CircuitHeatStaff.java) · `357974ed7254acce` · [CircuitHeatStaffCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/circuitheatstaff/CircuitHeatStaffCastEvent.java) · `a81d6b559382ae77` · [CircuitHeatStaffOverheatManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/circuitheatstaff/CircuitHeatStaffOverheatManager.java) · `e352ba948bf6fee4` · [CircuitHeatStaffCoolingHandler](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/circuitheatstaff/CircuitHeatStaffCoolingHandler.java) · `3d3215fcf32e5dfd` · [CircuitHeatStaffRightClickItemEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/circuitheatstaff/CircuitHeatStaffRightClickItemEvent.java) · `b0818d8dbd9c18fb` · [CircuitHeatStaffServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/CircuitHeatStaffServerConfig.java) · `9d94fb197643ddaa` · [WeaponImbueCooldownHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/WeaponImbueCooldownHelper.java) · `f3aad252a6b05437` · [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) · `c1ffe791d657174b`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.circuitheatstaff.CircuitHeatStaff`

**NÃO VERIFICADO em jogo.** Conferir recast durante aquecimento, cancelamento após reserva, pulsos com mana no limite, troca de item entre jogadores e consumo de água em área protegida.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
