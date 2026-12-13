# Copper Swingcast Staff

**Cajado mágico · `ItemRegistry.<clinit>` @2500** · `apprenticecodex:copper_swingcast_staff`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** O cajado favorece a escola da magia embutida e pode vir com Ball Lightning.

## Ativação e consumidores

### Entrada compartilhada e Epic Fight

`ClientSwingMagicAttackTrigger.trySend` verifica tela fechada, jogador não espectador, elegibilidade, `getAttackStrengthScale(0.5) > 0.9` e um envio por mão e tick. Não exige dano em entidade. `ClientSwingMagicAttackPacket.handle` agenda a execução para o remetente servidor não espectador. A mensagem contém mão, dispensa de carga, atraso para avaliar falha e até 64 alvos de bloco dos anéis. A dispensa é uma entrada da rota. A autoridade do servidor sobre o lançamento permanece necessária. Better Combat, quando ativo, solicita dispensa. Crystal Bladed segue [avaliação própria](crystal-bladed-staff.md).

`AttackcastRingAttackTrigger.tryTriggerAttack` testa a carga salvo dispensa, exige `MagicData` e jogador fora de conjuração. Tenta primeiro o item elegível na mão resolvida. O sucesso interrompe a busca. Se falhar, pode tentar os [Attackcast Rings](../accessories/attackcast-ring.md) equipados. Alvos temporários desses anéis não representam a mira do cajado.

Com Epic Fight, `SwingMagicEpicFightEvents` instala ouvintes e processa a fila em `PlayerTickEvent.Post` no servidor. `EpicFightSwingMagicCompat.onAttackPhaseEnd` normalmente chama o ataque por fase com dispensa de carga. Em `BEGIN`, se houver agenda no datapack para o ID ou localização da animação, o servidor troca a fila e suprime a rota de fase para aquela animação. Cada atraso é `max(1, round(segundos × 20 / velocidade))` ticks, com velocidade 1 para animação sem velocidade de ataque positiva. Os dois arquivos publicados definem os seguintes instantes.

| Animação sob `epicfight:biped/skill/` | Instantes em segundos e mãos preferidas | Ticks com velocidade 1 |
|---|---|---|
| `dancing_edge` | 0,25 principal · 0,40 secundária · 0,60 principal | 5, 8, 12 |
| `heartpiercer` | 0,3333 · 0,5333 · 0,75, todas principais | 7, 11, 15 |

`processTimedTriggers` resolve a mão disponível no vencimento, com alternativa da outra mão e compatibilidade da Scrollcaster Gauntlet. `triggerSwingMagic` elimina repetições no mesmo tick por UUID, mão, origem, animação e índice. `END` retira pendências da animação correspondente. Logout e clonagem limpam o estado do jogador. Cada instante é uma oportunidade sujeita às guardas de conjuração, nunca uma garantia de três magias.

### Conjuração do cobre

`AbstractSwingMagicItem.tryTriggerImbuedSpellOnSwing` confere o item, inicializa o contêiner ausente, valida a magia do índice 0 e rejeita cooldown ativo. `getLevelFor` aplica o nível efetivo do jogador. `tryCastSpell` chama `attemptInitiateCast` (@28, `SWORD`, mão correspondente) e só após sucesso passa pelo ajuste de duração (@94). A magia tem de ser `INSTANT`. `IMBUED_ONLY` preserva o cooldown efetivo em ticks, sem teto de inscrição. `SpellRecastCompatibility.hasNoRecastWithoutCaster` exige `getRecastCount(nível, null) ≤ 0` e rejeita falha de consulta. `SwingcastStaffSpellSelectionEvents.onSpellSelection` expõe a magia válida da mão principal como opção de índice 0. O uso secundário em `AbstractRightClickMagicWeaponItem.use` só segue na mão principal sem prioridade da outra mão. Tenta a seleção de `SpellSelectionManager` com a origem dela, independentemente da ação de ataque.

## Parâmetros e custos

`CopperSwingcastStaff.TIER` · `COMMON` · pilha 1 · encantabilidade 14. Dano e velocidade exibidos 3 e 1,6. `SwingcastStaffTier` usa modificadores de mão principal iguais aos valores exibidos menos 1 e menos 4, respectivamente. `SPELL_POWER` +5% por `ADD_MULTIPLIED_BASE`. Aceita diretamente Alacrity, Reflux, Reservoir e Tense.

Na criação, `InitialSpellContainerHelper` tenta `irons_spellbooks:ball_lightning` I travada se registrada e habilitada. Em Iron’s 3.16.4, `BallLightningSpell.<init>` fixa 20 de mana base, +4 por nível acima de I, cast 0, 1 s de cooldown padrão e nível máximo 10. `addStackDependentModifiers` pede +15% da base do poder da escola embutida se `MagicTools.resolveSchoolPowerAttribute` resolver o atributo. Não há um bônus incondicional para Lightning.

Em Iron’s 3.16.4, `CastSource.SWORD.consumesMana()` depende de `swordsConsumeMana` (padrão verdadeiro). Para o custo padrão, `AbstractSpell.getManaCost(L)` trunca `(base + incremento × (L − 1)) × MANA_MULTIPLIER`. O débito em `castSpell` considera `SpellOnCastEvent.getManaCost()`, recast e configuração criativa, com piso zero. Alvo, alcance, área, dano, duração do efeito e projéteis são da magia aceita. N/A como parâmetros fixos adicionais do cajado.

## Autoria e ciclo de vida

`ISpellContainer` da stack guarda um slot. A normalização preserva a substituição válida via `PresetSpellContainerStateHelper`. O contexto de ataque `SwingcastStaffCastContext` empilha por thread UUID, cópia do item e ID da magia e fecha em `finally`. `SpellCooldownAddedEvent.Pre` só casa o topo com mesmo UUID, magia e tipo de item, sem exigir igualdade de todos os componentes. O jogador é o caster. O preset é condicional.

## Contrato de integração

Uma perk de escola dependeria de `addImbuedSchoolSpellPowerModifier` e da magia após substituição. Aplicar os 15% também ao dano final duplicaria a bonificação. Para Mastery, correlacionar a ação aceita do jogador sem somar ataque, pacote e callbacks como lançamentos distintos. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[CopperSwingcastStaff](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/CopperSwingcastStaff.java) · `eed0a79fd0dddb4d` · [AbstractSwingcastStaffItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/AbstractSwingcastStaffItem.java) · `bc202e47351e5e69` · [SwingcastStaffTier](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffTier.java) · `65b88f310401bf5c` · [SwingcastStaffSpellSelectionEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffSpellSelectionEvents.java) · `fdf2252ef978df67` · [AbstractSwingMagicItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractSwingMagicItem.java) · `9eaa202dedcd64d4` · [AbstractImbuedMagicWeaponItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractImbuedMagicWeaponItem.java) · `ee9f8efabbf74e58` · [AbstractRightClickMagicWeaponItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractRightClickMagicWeaponItem.java) · `31565f4ef54157d1` · [SwingcastStaffCastContext](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffCastContext.java) · `9701ae8d9467ec87` · [SwingcastStaffCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffCastEvent.java) · `a6d28d046b609a97` · [TriggeredSpellCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/TriggeredSpellCastHelper.java) · `13d32ed0891a53db` · [InitialSpellContainerHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/InitialSpellContainerHelper.java) · `2e85b297dffe9efe` · [MagicTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/MagicTools.java) · `223d382eaaa44b73` · [SpellRecastCompatibility](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellRecastCompatibility.java) · `97300aca6f31f9e4` · [ClientSwingMagicAttackTrigger](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/client/ClientSwingMagicAttackTrigger.java) · `e4b9b83423f6364d` · [ClientSwingMagicAttackPacket](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/network/packet/ClientSwingMagicAttackPacket.java) · `5b1c71a7fbd5331f` · [AttackcastRingAttackTrigger](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/attackcastring/AttackcastRingAttackTrigger.java) · `55863317cd0daa00` · [EpicFightSwingMagicCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightSwingMagicCompat.java) · `030ff97039daec64` · [EpicFightSwingMagicScheduleManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightSwingMagicScheduleManager.java) · `071345dd795d730d` · [SwingMagicEpicFightEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/SwingMagicEpicFightEvents.java) · `fe30a7963158805d`

- `data/apprenticecodex/epicfight_swing_magic_schedules/dancing_edge.json` · SHA-256 `abb33a904f553cc606f1db0d1a824acf21880bc64a945b616be11a3dc56a6e3c`
- `data/apprenticecodex/epicfight_swing_magic_schedules/heartpiercer.json` · SHA-256 `22670dd463e09cd5d698d0c4edf728648081458d78b53338463c6df1a99710e1`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.swingstaff.CopperSwingcastStaff`

**NÃO VERIFICADO em jogo.** Comparar magia inicial habilitada e desabilitada, troca de escola e os dois agendamentos do Epic Fight interrompidos antes do último instante.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
