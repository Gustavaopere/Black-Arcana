# Scrollcaster Gauntlet

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:scrollcaster_gauntlet` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.scrollcaster_gauntlet`. **Interpretação funcional** — Manopla que alterna entre a roda e os pergaminhos inseridos na bancada de calibração.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`use` em mão principal cede a itens prioritários na outra mão. Em mão secundária cede ao item principal de magia de clique direito ou outra manopla. `resolveUseSpell` usa por padrão a seleção da roda e sua fonte. Em modo GAUNTLET, lê o pergaminho interno selecionado, fonte SWORD. Sem magia válida passa. `attemptInitiateCast` usa `getLevelFor`, slot da mão e recarga habilitada. Transcendence positivo acrescenta 1 ao nível lido internamente, sem consumir pergaminho.

`tryTriggerSpellOnSwing` é outra via. No servidor exige a melhoria Mithril Freecast Staff e força `getAttackStrengthScale(0,5) > 0,9` salvo bypass explícito. Lê a seleção interna mesmo em modo de roda. Somente INSTANT e LONG, fora de recarga, com fonte SWORD. Se aceitar, `TriggeredSpellCastHelper` solicita reduzir LONG a 0 ticks. Em Iron's Spells 3.16.4, `AbstractSpell.attemptInitiateCast` (BCI 39–164) submete a solicitação no servidor a `canBeCastedBy`, condições da magia e `SpellPreCastEvent`. O êxito inicia a conjuração. Em `castSpell` (55–225), `SpellOnCastEvent` fornece custo e nível. Com fonte que consome mana, fora de recast e respeitada a opção de criativo, o saldo vira `max(0, saldo − custo)` antes de `onCast`. A recarga depende da flag de execução, recast e opção de criativo. Alvo, dano, área e duração finais pertencem à magia executada.

## Efeitos, custos e parâmetros

Três ajustes na bancada. `#apprenticecodex:scrollcaster_gauntlet_slot_upgrades` repetível acrescenta dois lugares aos quatro iniciais até 10. Os ajustes de cajado e runa de escola são únicos. MAINHAND com Epic Fight carregado dá +2 de ataque e 0 de velocidade, na ausência +5 e −2,2. Encantabilidade 22. ADD_MULTIPLIED_BASE em SPELL_POWER de +0,10 sem escola. Com escola e atributo válidos, +0,05 geral e +0,15 à escola.

Em `SpellCooldownAddedEvent.Pre` do swing correspondente, `WeaponImbueCooldownHelper` escolhe B, a menor recarga positiva entre a base e as reduzidas por Craftsmans Delight ou botas Magi Agent, mantendo 0 se a base for 0. Se x = COOLDOWN_REDUCTION, S = x até 1,5 e `2 − 0,25/(x−1)` acima. Define `int(B × (2−S) × SWORDS_CD_MULTIPLIER)` e soma tempo efetivo de cast para LONG. Alvo, dano da magia, área e alcance são os do feitiço selecionado.

## Autoria, estado e sincronização

O stack guarda `SpellCalibration` com Scrolls (Slot e Item), SchoolPowerSchool, SelectedScrollIndex e UseGauntletSelection. O tick do servidor remove contêiner legado e normaliza índice para o primeiro válido, ou −1 sem opção. Os contextos de swing e freecast delimitam o pedido do jogador. Animação disparada pelo servidor confirma o início apenas.

## Interoperabilidade

Uma perk de recarga no evento deve distinguir a fonte real da roda e o contexto de swing. Mastery por conjuração aceita uma vez, inclusive com ponte de animação do Epic Fight. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/scrollcastergauntlet/ScrollcasterGauntlet.java) · `registry.ItemRegistry.<clinit>` BCI 2279–2290 para `SCROLLCASTER_GAUNTLET`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.scrollcastergauntlet.ScrollcasterGauntlet` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `ScrollcasterGauntlet` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–188
- `ScrollcasterGauntlet` · `ScrollcasterGauntlet$ResolvedUseSpell resolveUseSpell(Player, ItemStack)` · BCI 0–112
- `ScrollcasterGauntlet` · `boolean tryTriggerSpellOnSwing(Player, InteractionHand, boolean)` · BCI 0–408
- `ScrollcasterGauntlet` · `int resolveFreecastSwingCooldownTicks(Player, ItemStack, AbstractSpell, int)` · BCI 0–32
- `ScrollcasterGauntletCastEvent` · `void onSpellCooldownAdded(SpellCooldownAddedEvent$Pre)` · BCI 0–118

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar modo roda com swing, desativação do slot selecionado, LONG e disputa entre mãos.
