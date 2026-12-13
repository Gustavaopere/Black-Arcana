# Silver Swingcast Staff

**Cajado mágico · `ItemRegistry.<clinit>` @2585** · `apprenticecodex:silver_swingcast_staff`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Permite terminar imediatamente uma conjuração longa e transfere o tempo efetivo para o cooldown.

## Ativação e consumidores

No [fluxo de ataque compartilhado](copper-swingcast-staff.md#entrada-compartilhada-e-epic-fight), o servidor resolve a mão e a stack do jogador. `AttackcastRingAttackTrigger.tryTriggerAttack` exige `MagicData` fora de conjuração e `getAttackStrengthScale(0.5) > 0.9` salvo dispensa de carga. A tentativa do item precede os anéis equipados.

`AbstractSwingMagicItem.tryTriggerImbuedSpellOnSwing` confere o item, inicializa o contêiner ausente, valida a magia do índice 0 e rejeita cooldown ativo. `getLevelFor` aplica o nível efetivo do jogador. `tryCastSpell` chama `attemptInitiateCast` (@28, `SWORD`, mão correspondente) e só após sucesso passa pelo ajuste de duração (@94). Aceita `INSTANT` e `LONG` sem teste de recast ou teto de cooldown, rejeita `CONTINUOUS`. Para `LONG`, `TriggeredSpellCastHelper` com duração 0, `ServerPlayer` e `MagicData` chama `castSpell`, `onServerCastTick` e `onServerCastComplete(..., false)`. O tipo da magia continua `LONG`. `SwingcastStaffSpellSelectionEvents.onSpellSelection` expõe a magia válida da mão principal como opção de índice 0. O uso secundário em `AbstractRightClickMagicWeaponItem.use` só segue na mão principal sem prioridade da outra mão. Tenta a seleção de `SpellSelectionManager` com a origem dela, independentemente da ação de ataque.

## Parâmetros e custos

`SilverSwingcastStaff.TIER` · `UNCOMMON` · pilha 1 · encantabilidade 18. Dano e velocidade exibidos 3 e 1,6. `SwingcastStaffTier` usa modificadores de mão principal iguais aos valores exibidos menos 1 e menos 4, respectivamente. `SPELL_POWER` +5% por `ADD_MULTIPLIED_BASE`. Aceita diretamente Alacrity, Reflux, Reservoir e Tense.

Também concede +50 `MAX_MANA` por `ADD_VALUE`. `IMBUED_PLUS_LONG_CAST_TIME` pede em `SpellCooldownAddedEvent.Pre` o cooldown efetivo corrente em ticks mais `getEffectiveCastTime(L, jogador)` apenas se `LONG`. `resolveEffectiveSpellLevel` prioriza a magia embutida correspondente, depois o nível de conjuração positivo de mesmo ID e por último `getLevelFor(1, jogador)`. Evento posterior fora do contexto não ganha a parcela por esse listener.

Em Iron’s 3.16.4, `CastSource.SWORD.consumesMana()` depende de `swordsConsumeMana` (padrão verdadeiro). Para o custo padrão, `AbstractSpell.getManaCost(L)` trunca `(base + incremento × (L − 1)) × MANA_MULTIPLIER`. O débito em `castSpell` considera `SpellOnCastEvent.getManaCost()`, recast e configuração criativa, com piso zero. Alvo, alcance, área, dano, duração do efeito e projéteis são da magia aceita. N/A como parâmetros fixos adicionais do cajado.

## Autoria e ciclo de vida

`ISpellContainer` da stack guarda um slot. A normalização preserva a substituição válida via `PresetSpellContainerStateHelper`. O contexto de ataque `SwingcastStaffCastContext` empilha por thread UUID, cópia do item e ID da magia e fecha em `finally`. `SpellCooldownAddedEvent.Pre` só casa o topo com mesmo UUID, magia e tipo de item, sem exigir igualdade de todos os componentes. O jogador é o caster. Este tier inicia sem magia configurada.

## Contrato de integração

Uma perk de pressa afetaria o tempo consultado no cálculo. Somar novamente o tempo de espera no início ou em cada callback duplicaria o custo temporal. Para Mastery, correlacionar a ação aceita do jogador sem somar ataque, pacote e callbacks como lançamentos distintos. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[SilverSwingcastStaff](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SilverSwingcastStaff.java) · `8fa437924dd8de18` · [AbstractSwingcastStaffItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/AbstractSwingcastStaffItem.java) · `bc202e47351e5e69` · [SwingcastStaffTier](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffTier.java) · `65b88f310401bf5c` · [SwingcastStaffSpellSelectionEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffSpellSelectionEvents.java) · `fdf2252ef978df67` · [AbstractSwingMagicItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractSwingMagicItem.java) · `9eaa202dedcd64d4` · [AbstractImbuedMagicWeaponItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractImbuedMagicWeaponItem.java) · `ee9f8efabbf74e58` · [AbstractRightClickMagicWeaponItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractRightClickMagicWeaponItem.java) · `31565f4ef54157d1` · [SwingcastStaffCastContext](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffCastContext.java) · `9701ae8d9467ec87` · [SwingcastStaffCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffCastEvent.java) · `a6d28d046b609a97` · [TriggeredSpellCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/TriggeredSpellCastHelper.java) · `13d32ed0891a53db`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.swingstaff.SilverSwingcastStaff`

**NÃO VERIFICADO em jogo.** Comparar INSTANT com LONG sob modificadores de velocidade e validar a duração final do cooldown inclusive em recast.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
