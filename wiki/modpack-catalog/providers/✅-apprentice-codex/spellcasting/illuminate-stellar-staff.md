# Illuminate Stellar Staff

**Cajado mágico · `ItemRegistry.<clinit>` @2721** · `apprenticecodex:illuminate_stellar_staff`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** O cajado vem preparado para o leque de estrelas de Illuminate Stellar e melhora o alcance de interação e os atributos mágicos da mão principal.

## Ativação e consumidores

No [fluxo de ataque compartilhado](copper-swingcast-staff.md#entrada-compartilhada-e-epic-fight), o servidor resolve a mão e a stack do jogador. `AttackcastRingAttackTrigger.tryTriggerAttack` exige `MagicData` fora de conjuração e `getAttackStrengthScale(0.5) > 0.9` salvo dispensa de carga. A tentativa do item precede os anéis equipados. `AbstractSwingMagicItem.tryTriggerImbuedSpellOnSwing` confere o item, inicializa o contêiner ausente, valida a magia do índice 0 e rejeita cooldown ativo. `getLevelFor` aplica o nível efetivo do jogador. `tryCastSpell` chama `attemptInitiateCast` (@28, `SWORD`, mão correspondente) e só após sucesso passa pelo ajuste de duração (@94). O uso secundário em `AbstractRightClickMagicWeaponItem.use` só segue na mão principal sem prioridade da outra mão. Tenta a seleção de `SpellSelectionManager` com a origem dela, independentemente da ação de ataque. `InitialSpellContainerHelper` tenta gravar `apprenticecodex:illuminate_stellar` I travada no slot 0 se registrada e habilitada. A verificação herdada de embutimento aceita `INSTANT` e `LONG`, exclui `none` e `CONTINUOUS`. Para LONG o override zero pede conclusão imediata no servidor. Este item não é `AbstractSwingcastStaffItem` e não recebe a regra de cooldown da prata.

## Parâmetros e custos

Raro, `UniqueItem`, pilha 1, encantabilidade 14. Modificadores de dano +5, velocidade −2,4, `ENTITY_INTERACTION_RANGE` +0,25 bloco (`ADD_VALUE`), `SPELL_POWER` +5% e `HOLY_SPELL_POWER` +10% da base, em mão principal. O alcance é de interação com entidade. A [magia original](../holy/illuminate-stellar.md), com seleção de alvos e entidades descritas na ficha própria, é Holy, `INSTANT`, máximo I, cast 0 e cooldown padrão 0 s. `IlluminateStellar.<init>` fixa mana base e incremento ambos em 80. Em Iron’s 3.16.4, `CastSource.SWORD.consumesMana()` depende de `swordsConsumeMana` (padrão verdadeiro). Para o custo padrão, `AbstractSpell.getManaCost(L)` trunca `(base + incremento × (L − 1)) × MANA_MULTIPLIER`. O débito em `castSpell` considera `SpellOnCastEvent.getManaCost()`, recast e configuração criativa, com piso zero. Alvo, alcance, área, dano, duração do efeito e projéteis são da magia aceita. N/A como parâmetros fixos adicionais do cajado.

## Autoria e ciclo de vida

`ISpellContainer` da stack guarda um slot. A normalização preserva a substituição válida via `PresetSpellContainerStateHelper`. O contexto de ataque `SwingcastStaffCastContext` empilha por thread UUID, cópia do item e ID da magia e fecha em `finally`. `SpellCooldownAddedEvent.Pre` só casa o topo com mesmo UUID, magia e tipo de item, sem exigir igualdade de todos os componentes. A magia é do jogador. Recriar a stack ou alterar a inscrição pode mudar o spell consultado. Não há entidade adicional criada pelo item.

## Contrato de integração

Uma perk de alcance deve separar `ENTITY_INTERACTION_RANGE` das rotinas de mira em `IlluminateStellar.onCast`. Para Mastery observar o cast confirmado uma vez, mesmo com múltiplas entidades e callbacks. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[IlluminateStellarStaff](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/IlluminateStellarStaff.java) · `02486e5af344112f` · [IlluminateStellar](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/illuminatestellar/IlluminateStellar.java) · `db12d4683a70e4fb` · [InitialSpellContainerHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/InitialSpellContainerHelper.java) · `2e85b297dffe9efe` · [AbstractSwingMagicItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractSwingMagicItem.java) · `9eaa202dedcd64d4` · [AbstractImbuedMagicWeaponItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractImbuedMagicWeaponItem.java) · `ee9f8efabbf74e58` · [AbstractRightClickMagicWeaponItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractRightClickMagicWeaponItem.java) · `31565f4ef54157d1` · [SwingcastStaffCastContext](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffCastContext.java) · `9701ae8d9467ec87` · [SwingcastStaffCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffCastEvent.java) · `a6d28d046b609a97` · [TriggeredSpellCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/TriggeredSpellCastHelper.java) · `13d32ed0891a53db`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.IlluminateStellarStaff`

**NÃO VERIFICADO em jogo.** Comparar o preset habilitado e indisponível, duas mãos, alcance de interação versus trajetória mágica, autoria e custo com multiplicadores de mana.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
