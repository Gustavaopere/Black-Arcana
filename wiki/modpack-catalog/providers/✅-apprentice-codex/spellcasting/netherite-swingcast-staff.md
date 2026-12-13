# Netherite Swingcast Staff

**Cajado mágico · `ItemRegistry.<clinit>` @2636** · `apprenticecodex:netherite_swingcast_staff`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Reduz o cooldown por contato e interfere na consulta de interrupção enquanto equipado.

## Ativação e consumidores

No [fluxo de ataque compartilhado](copper-swingcast-staff.md#entrada-compartilhada-e-epic-fight), o servidor resolve a mão e a stack do jogador. `AttackcastRingAttackTrigger.tryTriggerAttack` exige `MagicData` fora de conjuração e `getAttackStrengthScale(0.5) > 0.9` salvo dispensa de carga. A tentativa do item precede os anéis equipados.

`AbstractSwingMagicItem.tryTriggerImbuedSpellOnSwing` confere o item, inicializa o contêiner ausente, valida a magia do índice 0 e rejeita cooldown ativo. `getLevelFor` aplica o nível efetivo do jogador. `tryCastSpell` chama `attemptInitiateCast` (@28, `SWORD`, mão correspondente) e só após sucesso passa pelo ajuste de duração (@94). A magia tem de ser `INSTANT`. `IMBUED_ONLY` preserva o cooldown efetivo em ticks, sem teto de inscrição. Sem restrição adicional de recast. `SwingcastStaffSpellSelectionEvents.onSpellSelection` expõe a magia válida da mão principal como opção de índice 0. O uso secundário em `AbstractRightClickMagicWeaponItem.use` só segue na mão principal sem prioridade da outra mão. Tenta a seleção de `SpellSelectionManager` com a origem dela, independentemente da ação de ataque.

## Parâmetros e custos

`NetheriteSwingcastStaff.TIER` · `RARE` · pilha 1 · encantabilidade 15. Dano e velocidade exibidos 7 e 1,6. `SwingcastStaffTier` usa modificadores de mão principal iguais aos valores exibidos menos 1 e menos 4, respectivamente. `SPELL_POWER` +10% por `ADD_MULTIPLIED_BASE`. Aceita diretamente Alacrity, Reflux, Reservoir e Tense.

`NetheriteSwingcastStaff.cooldownReductionTicks` tem padrão 10 e faixa 0–72000 ticks. Zero desativa a redução. `HighTierSwingcastStaffAttackEvent.onLivingDamage` escuta `LivingDamageEvent.Post` em `LOWEST`. Exige servidor, dano novo positivo, atacante direto `ServerPlayer`, tipo `PLAYER_ATTACK` ou mensagem `player`, carga acima de 0,9 na amostra 0,5 e magia embutida na mão principal. Essa carga é verificada mesmo quando a rota de conjuração dispensou a checagem. Guarda a primeira redução positiva por mundo, UUID e tick. Em `LevelTickEvent.Post` busca o jogador naquele mundo e o cooldown pelo ID capturado, decrementa, remove se expirado, sincroniza e elimina a pendência mesmo se faltou jogador, estado ou cooldown. Não verifica de novo o item.

`AbstractSpellMixin.apprentice_codex$protectNetheriteSwingcastStaffCast` injeta no retorno de `canBeInterrupted` e força falso para jogador com esta stack na mão principal. `LockOnRay.canBeInterrupted` faz teste próprio. A condição independe do slot embutido e só alcança os caminhos que consultam essa regra. Nada ali impede cancelamento manual ou toda interrupção externa.

Em Iron’s 3.16.4, `CastSource.SWORD.consumesMana()` depende de `swordsConsumeMana` (padrão verdadeiro). Para o custo padrão, `AbstractSpell.getManaCost(L)` trunca `(base + incremento × (L − 1)) × MANA_MULTIPLIER`. O débito em `castSpell` considera `SpellOnCastEvent.getManaCost()`, recast e configuração criativa, com piso zero. Alvo, alcance, área, dano, duração do efeito e projéteis são da magia aceita. N/A como parâmetros fixos adicionais do cajado.

## Autoria e ciclo de vida

`ISpellContainer` da stack guarda um slot. A normalização preserva a substituição válida via `PresetSpellContainerStateHelper`. O contexto de ataque `SwingcastStaffCastContext` empilha por thread UUID, cópia do item e ID da magia e fecha em `finally`. `SpellCooldownAddedEvent.Pre` só casa o topo com mesmo UUID, magia e tipo de item, sem exigir igualdade de todos os componentes. O jogador é o caster. Este tier inicia sem magia configurada.

## Contrato de integração

Uma perk de estabilidade deve separar a consulta de interrupção da redução de cooldown. A presença do mixin demonstra um consumidor nativo, sem homologar uma nova injeção. Para Mastery, correlacionar a ação aceita do jogador sem somar ataque, pacote e callbacks como lançamentos distintos. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[NetheriteSwingcastStaff](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/NetheriteSwingcastStaff.java) · `80c6673c543b9dd4` · [AbstractSwingcastStaffItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/AbstractSwingcastStaffItem.java) · `bc202e47351e5e69` · [SwingcastStaffTier](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffTier.java) · `65b88f310401bf5c` · [SwingcastStaffSpellSelectionEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffSpellSelectionEvents.java) · `fdf2252ef978df67` · [AbstractSwingMagicItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractSwingMagicItem.java) · `9eaa202dedcd64d4` · [AbstractImbuedMagicWeaponItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractImbuedMagicWeaponItem.java) · `ee9f8efabbf74e58` · [AbstractRightClickMagicWeaponItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractRightClickMagicWeaponItem.java) · `31565f4ef54157d1` · [SwingcastStaffCastContext](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffCastContext.java) · `9701ae8d9467ec87` · [SwingcastStaffCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SwingcastStaffCastEvent.java) · `a6d28d046b609a97` · [TriggeredSpellCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/TriggeredSpellCastHelper.java) · `13d32ed0891a53db` · [HighTierSwingcastStaffAttackEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/HighTierSwingcastStaffAttackEvent.java) · `716445c0d03f4467` · [HighTierSwingcastStaffServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/HighTierSwingcastStaffServerConfig.java) · `9c6114078a4d4156` · [AbstractSpellMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/AbstractSpellMixin.java) · `5f0e55b9508a9180` · [LockOnRay](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/lockonray/LockOnRay.java) · `f901731223b8051e`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.swingstaff.NetheriteSwingcastStaff`

**NÃO VERIFICADO em jogo.** Validar ataque em área, redução zero e interrupção sob dano com Lock On Ray selecionada pela roda, trocando de mão durante o cast.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
