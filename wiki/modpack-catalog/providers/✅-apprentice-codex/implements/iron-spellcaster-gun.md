# Iron Quickcast Spellgun

**Item de conjuração embutida** · `apprenticecodex:iron_spellcaster_gun`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Dispara a magia instantânea armazenada sob uma política de baixa recarga. O preset depende de Magic Missile estar habilitada.

## Ativação e consumidores

O ataque principal é capturado por `ClientSpellgunInputEvent`. `SpellgunAttackEvents` cancela `AttackEntityEvent` e `PlayerInteractEvent.LeftClickBlock` com o item na mão principal. `ClientSpellgunCastPacket.handle` enfileira no servidor, rejeita espectador e relê a mão principal. No ramo Epic Fight, `queueMainhandCast` pode guardar o alvo por UUID até `gameTime + 4` inclusive. `onComboAttack` retira a entrada, rejeita combo cancelado, expirado ou não básico e revalida o item. Sem enfileiramento segue o caminho direto. O `use` da mão secundária consulta `canUseOffhandSpellgun` (sem patch, modo vanilla ou secundária válida) e não envia alvo explícito.

`AbstractSpellGunItem.tryTriggerImbuedSpell(ServerPlayer, InteractionHand, BlockTargetData)` exige a própria stack, lê o primeiro de um slot `ISpellContainer`, rejeita vazio e repete `canImbueSpell`. `SpellGunSpellListManager.apply` reúne as listas `spell_gun_spell_lists/**/denylist` a cada reload. A lista do JAR é vazia e `long_allowlist` obsoleta é ignorada. O tipo `CONTINUOUS` não tem correspondência em `SpellGunCastType`.

`initializeSpellContainer` tenta incluir `SpellRegistry.MAGIC_MISSILE_SPELL` no nível 1, slot 0 travado, se habilitada. `repairPresetSpellContainerStateIfNeeded` e a detecção de recipiente já presente precedem a criação. O filtro exige `INSTANT` com recarga até 100 ticks por padrão e `getRecastCount(nível,null) ≤ 0`. `SpellRecastCompatibility` rejeita também exceção de execução nessa consulta. O nível bruto é avaliado antes de `getLevelFor`. O teto compara `getSpellCooldown()` nativo, em `passesImbueConditions @13`.

## Parâmetros e custos

Encantabilidade 14. Consome `rapid_spellcaster_round`, qualquer raridade. A base substituta vale 4 ticks. `SpellGunCastEvent.onSpellCooldownAdded` em `@103/106` define no evento `SpellCooldownAddedEvent.Pre` o inteiro truncado de `base × (2 − f(x))` para `x=COOLDOWN_REDUCTION`. Iron’s 3.16.4, `io.redspace.ironsspellbooks.api.util.Utils.softCapFormula(D)D @0–25`, usa `f(x)=x` até 1,5 e `2 − 0,25/(x−1)` acima. Configurações de tempo de `SpellgunServerConfig` aceitam 0…72.000 ticks. Zero desliga o limite de entrada e, no campo de substituição, força recarga zero.

Em `tryCastSpellWithoutMana`, `MagicData` já em cast barra a tentativa. No primeiro cast normal, `ignoreMaxMana=false` por padrão. O custo base no nível efetivo deve caber em `MAX_MANA`. A falta de mana atual pode ser suprida temporariamente por `max(0, custo − saldo)`. A diferença efetivamente emprestada é revertida se a tentativa falhar ou reservada para retirada se aceita. Com `ignoreMaxMana=true` a referência visível sobe ao menos até o custo no teste de Iron’s, sem empréstimo.

Criativo ou `MagicData` ausente seguem diretamente à tentativa. No modo normal `hasAmmo @166` verifica a [reserva de itens](spellcaster-rounds.md) antes da tentativa, exceto em recast. Em `SpellOnCastEvent` compatível, `ItemManaBypassCastEvent.onSpellCast @95` solicita custo zero e `SpellGunCastEvent.onSpellCast @120` consulta conservação antes do débito de uma unidade, exceto criativo ou recast.

## Autoria e ciclo de vida

O jogador é o caster. `getLevelFor` em `tryTriggerImbuedSpell @142` ajusta o nível após os filtros. `BlockTargetingHelper` guarda o alvo de bloco opcional durante a tentativa e o limpa em `finally`. `attemptInitiateCast @26` delega a Iron’s com `CastSource.SWORD` e slot da mão. Aceitação inicial não garante aplicação. Alcance, seleção final, geometria e quantidade de projéteis, dano, status e duração do efeito são N/A como propriedades fixas do item. Ver a ficha da magia do slot.

O recipiente de magia fica na stack. `SpellgunCastContext` associa UUID e magia em pilha temporária por thread. `ItemManaBypassCastEvent` remove a reserva da memória por UUID no evento, no tick após encerrar a conjuração ou no logout. A calibração de um slot aceita `silver_spell_amplifier` e desloca os modificadores para a mão secundária. A exceção `malum:spirit_plunder` em `supportsEnchantment` exige a tag `#malum:soul_shatter_capable_weapon`.

## Contrato de integração

O evento de recarga e o de cast permitem observar a decisão nativa. `canImbueSpell` e `getAmmoItem` são métodos internos. Uma perk relacionada à regra específica deste item deve distinguir seleção, início, efeito e recast, evitando XP por pacote, consumo ou cada alvo secundário. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[IronSpellcasterGun](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/IronSpellcasterGun.java) · `ad90866bf864a11c` · [AbstractSpellGunItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/AbstractSpellGunItem.java) · `002468da5fde076d` · [SpellGunCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellGunCastEvent.java) · `e06ea1be5cd04647` · [SpellgunServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/SpellgunServerConfig.java) · `3217301d9729fb20` · [SpellGunSpellListManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellGunSpellListManager.java) · `3fbb578bfb5b860a` · [SpellgunAttackEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellgunAttackEvents.java) · `da97d385f078173d` · [ClientSpellgunInputEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/client/ClientSpellgunInputEvent.java) · `024f88f3a1c540cb` · [ClientSpellgunCastPacket](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/network/packet/ClientSpellgunCastPacket.java) · `77c01de8660cf918` · [EpicFightSpellgunCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightSpellgunCompat.java) · `8dd3626212510af1` · [SpellgunCastContext](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellgunCastContext.java) · `d17754176afe0ac4` · [ItemManaBypassCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/ItemManaBypassCastEvent.java) · `d4600a461a630120` · [AbstractSpellManaBypassMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/AbstractSpellManaBypassMixin.java) · `2b0f11cc02785487` · [WeaponImbueCooldownHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/WeaponImbueCooldownHelper.java) · `f3aad252a6b05437` · [InitialSpellContainerHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/InitialSpellContainerHelper.java) · `2e85b297dffe9efe` · [SpellRecastCompatibility](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellRecastCompatibility.java) · `97300aca6f31f9e4`

- `data/apprenticecodex/spell_gun_spell_lists/denylist.json` · SHA-256 `b83114c23eeec820ce7eca52011f13013fb6c64002254be7aebe1e4b36244d48`
- `data/apprenticecodex/capabilities/weapons/iron_spellcaster_gun.json` · SHA-256 `91423ddaa43502e6d1787d9b05a939ba267af37449d638557850085b2497e51c`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.spellgun.IronSpellcasterGun`

**NÃO VERIFICADO em jogo.** `SpellgunCooldownRulesGameTests` da fonte é referência de cenários sem execução aqui. Comparar preset desabilitado, recast positivo, 100/101 ticks e substituição zero. Conferir overrides de servidor e datapacks ativos.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
