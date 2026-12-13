# Focus Staffbow

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:focus_staffbow` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.focus_staffbow`. **Interpretação funcional** — Arco que converte o tempo de uso em potência e custo da magia selecionada e permite antecipar mana.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

Em `FocusStaffbowRightClickItemEvent`, o uso na mão principal encaminha a seleção de Iron's ao servidor. A mão secundária é recusada. O cliente verifica recarga, catalisador e, sem instabuild, mana base com margem de 0,001. `FocusStaffbowCastManager.handleResolvedInput` usa nível `getLevelFor`, origem e slot da seleção. Exige magia válida fora de `IChargecastStaffbowIncompatibleSpell` e da lista de proibições. Em `FocusStaffbowServerConfig`, listas começam vazias, `enableSpellAllowlist` é falso, `enableContinuousFocusedCast`, `enableManaLoan` e `enableArrowCatalystRequirement` são verdadeiros. Se ativada, a lista de permissão também exige o ID. Recusa dívida pendente, falta do estado pessoal e conjuração conflitante que não tenha parado. Solicitação ativa idêntica é reutilizada. `validateCastStart` requer `canBeCastedBy`, pré-condições e `SpellPreCastEvent` não cancelado antes do preparo.

`BowCastAmmoResolver` procura um item de `arrowCatalystItems` (padrão minecraft:arrow) em aljava acessível, mão secundária e inventário nessa ordem. Instabuild, Synthesis positivo ou requisito desligado dispensam. O consumo é revalidado na confirmação ou já no início do contínuo. A flecha serve como catalisador. Projétil, alcance, alvo e dano dependem da magia.

## Efeitos, custos e parâmetros

MAINHAND fornece +3 dano de ataque, −3 velocidade de ataque e +10% SPELL_POWER sobre a base. Uso até 72000 ticks. A carga aplica multiplicador M por ADD_MULTIPLIED_TOTAL de M−1 em SPELL_POWER.

- **Pendente** — exige `T=max(0,getEffectiveCastTime)`. Soltar antes de T limpa o preparo, inclusive arma invocada provisória. Usa o maior tempo entre o relógio servidor e a duração puxada. Defina B = máximo de T e `minimumOverchargeBaselineTicks` (20, 0–72000), P = `pendingMaxChargeMultiplier` (3, 1–100). M começa em 1 até B. Nos próximos max(1,2B) ticks interpola linearmente até min(2,P). Se P>2 sobe de 2 até P em mais max(1,3B) ticks. Satura no teto. Exige atributo presente para confirmar. A conclusão chama `castSpell(...,true)` e `onServerCastComplete(...,false)` e remove o bônus em finally.
- **Contínuo** — D = `max(1,getCastTime)`, duração simulada restante D−t. A cada tick válido atualiza M, linear de 1 até (1+C)/2 em 100 ticks e daí até C em outros 150, com C = `continuousMaxChargeMultiplier` (2, 1–100). Pulsa `castSpell(...,false)` para t>0 e `floorMod(D−t+1,10)=0`, mantendo `onServerCastTick`. Sem empréstimos. Mana insuficiente, soltura ou contexto inválido param a sessão, com recarga conforme criativo e conclusão cancelada se a magia segue ativa. `MagicManagerMixin` evita a execução normal concorrente e `PlayerRecastsMixin` preserva recast correspondente durante o uso válido.
- **Mana** — para fonte pagante sem instabuild, custo planejado `floor(max(0, custoBase) × K × M^E)`, K = `chargeManaCostMultiplier` (1, 0–100), E = `chargeManaCostExponent` (2, 0–10). Só reserva custo positivo. `FocusStaffbowManaCostOverrideEvent` consome a reserva por UUID em `SpellOnCastEvent` se o item ainda é o arco. Com zero, o custo nativo pode permanecer. Iron's `AbstractSpell.castSpell` BCI 55–150 aplica o custo do evento antes da magia conforme fonte, recast e criativo.
- **Crédito** — só no pendente, depois das condições iniciais. Se faltar mana para o plano, exige empréstimo habilitado e falta ≤ `max(0, MAX_MANA × pendingMaxLoanManaRatio) + 0,001` (razão 1, 0–100). Adiciona o déficit antes da execução e registra a dívida ao completar, ou retira o adiantamento em caso de falha. A cada PlayerTickEvent.Post após a simulação, amortiza o mínimo entre mana positiva e saldo devedor.

## Autoria, estado e sincronização

`CodexSpellStateTypeRegister` registra focus_staffbow_cast e focus_staffbow_loan por jogador. Uso depende da mão, slot de atalho, dimensão, estado vivo e não espectador e menu do inventário. Logout e troca de dimensão limpam o preparo. A dívida RemainingLoanMana é salva e sincronizada em login, respawn e troca de dimensão. `CapabilityEvents.onPlayerClone` zera ambos na morte. Pacotes SyncFocusStaffbowCastState, Presentation e Loan separam estado pessoal, animação para observadores e débito.

## Interoperabilidade

Uma perk em `computeScaledManaCost` afetaria a verificação de suficiência, a reserva e a dívida. Mastery por sessão que chegou a executar, agrupando os pulsos pelo jogador, início e magia. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/focusstaffbow/FocusStaffbow.java) · `registry.ItemRegistry.<clinit>` BCI 2211–2222 para `FOCUS_STAFFBOW`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.focusstaffbow.FocusStaffbow` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `FocusStaffbow` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–182
- `FocusStaffbowCastManager` · `boolean confirmPendingCast(ServerPlayer, ItemStack, AbstractSpell, FocusStaffbowCastState, CodexSpellData, long, long)` · BCI 0–657
- `FocusStaffbowCastManager` · `void tickContinuousCast(ServerPlayer, FocusStaffbowCastState, AbstractSpell)` · BCI 0–293
- `FocusStaffbowCastManager` · `boolean validatePendingLoan(ServerPlayer, float)` · BCI 0–56
- `FocusStaffbowManaCostOverrideEvent` · `void onSpellCast(SpellOnCastEvent)` · BCI 0–109

Referências em `gametest/equipment/bow/focus`. Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar T−1, B, 3B e 6B, pulsos nos limites 100/250, custo planejado zero, dívida máxima, morte e queda da conexão.
