# Spellgun Ammo Consumption Chance

**Atributo** · `apprenticecodex:spellgun_ammo_conservation` · `Registries.ATTRIBUTE` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `attribute.name.apprenticecodex.spellgun_ammo_conservation` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Controla a probabilidade de consumir uma unidade de recurso mágico em conjurações elegíveis. Reduzir o valor aumenta a chance de preservá-la.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Registro e domínio

O campo `registry.ApprenticeAttributeRegistry.SPELLGUN_AMMO_CONSERVATION` é um `DeferredHolder<Attribute, Attribute>` registrado por `ATTRIBUTES` no barramento do mod.

## Ativação e autoridade

`ApprenticeAttributeRegistry.lambda$static$0` (0–22) define `PercentageAttribute` sincronizável, base 1, faixa 0…1 e sentimento NEGATIVE. `ModEntityAttributeEvent.onEntityAttributeModification` adiciona o atributo a `EntityType.PLAYER`.

`MagiAgentSuitItem` usa o slot HEAD. `item.spellgun.SpellgunAmmoConsumption.hoodModifier(double)` aplica `−h` em `ADD_MULTIPLIED_TOTAL` sob `apprenticecodex:magi_agent_suit_hood_ammo_conservation`. `MagicArmorServerConfig` declara `Items.MagiAgentSuit.ammoNoConsumeChance`, padrão h = 0,5, intervalo 0…1. Com apenas o capuz, a chance de débito é 1 − h. Uma joia ativa de [Bullet Rune](../jewelry/bullet-rune.md) pode contribuir com `−0,05 × fator` em outra entrada da mesma operação. Com fator 1 e capuz padrão, a probabilidade resultante é `0,5 × 0,95 = 0,475` antes de outros modificadores.

## Cálculo, consumidores e resultado

`SpellgunAmmoConsumption.consumeChance(ServerPlayer)` atualiza o capuz e limita o valor efetivo p a [0, 1] (13). `shouldSkip(ServerPlayer)` devolve verdadeiro para p ≤ 0 e falso para p ≥ 1 sem sorteio. Entre os extremos, preserva quando `player.getRandom().nextDouble() ≥ p` (21). O resultado só decide se a etapa de cobrança será chamada.

Em `onSpellCast(SpellOnCastEvent)`, as três rotas exigem ServerPlayer, MagicData e item apropriado. A consulta ocorre fora do criativo e após excluir recast.

- `SpellGunCastEvent` (120) exige `AbstractSpellGunItem`, magia compatível com `supportsManaBypass` e recurso primário resolvido. Ao preservar, retorna sem alterar o custo de mana nessa chamada.
- `MultipurposeStaffrifleCastEvent` (136) exige contexto ativo para UUID, pilha e magia. A proposta de mana já foi zerada antes do ramo de recast e da consulta.
- `FullautoRapidcastSpellrifleCastEvent` (121, 127) também exige contexto ativo. Ao preservar, propõe `setManaCost(0)` somente com `Items.MagiAgentSuit.skipStaffrifleManaCostWhenAmmoNotConsumed`, padrão verdadeiro. A lógica de eco em LOWEST opera sobre o custo corrente. A dispensa aqui não remove as verificações prévias de conjuração.

Sem dispensa, `SpellGunCastEvent.consumeAmmo` tenta retirar uma unidade em bolsa acessível, inventário e mão secundária, nessa ordem. Só após retirar considera devolver o recipiente vazio correspondente sob a política do item. O sorteio por si só não garante débito. A compatibilidade `MagiAgentSuitArtificeEvents.onCompose` dependeria de `irons_artifice`, ausente da modlist. Para p < 1 e ServerPlayer, proporia `p − 1` em `MULTIPLY_TOTAL` sobre `AMMO_CONSUME_CHANCE`, deixando o sorteio ao mod externo.

## Estado e autoria

O dono é o ServerPlayer do evento. `refreshHoodModifier` ignora atributo ausente, remove o modificador sem capuz ou com chance nula e substitui o valor divergente por um transitório do mesmo ID. Reavalia no login, respawn, mudança de dimensão, `PlayerTickEvent.Post`, atualização de configuração e antes da leitura. O sorteio é feito no servidor e não gera saldo armazenado de usos gratuitos. N/A para dano, trajetória, área e recarga próprios, pois o atributo só altera a etapa de custo.

## Interoperabilidade e Mastery

O atributo registrado e o evento de cast são superfícies existentes. Uma perk de eficiência teria de respeitar a composição multiplicativa e o efeito condicional sobre mana. Para Mastery vincular uma ação aceita ao contexto original e ignorar sincronizações, recasts e devoluções de recipientes. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [ApprenticeAttributeRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ApprenticeAttributeRegistry.java) · [ModEntityAttributeEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/ModEntityAttributeEvent.java) · [MagiAgentSuitItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/MagiAgentSuitItem.java) · [MagicArmorServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagicArmorServerConfig.java) · [SpellgunAmmoConsumption](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellgunAmmoConsumption.java) · [SpellGunCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellgun/SpellGunCastEvent.java) · [MultipurposeStaffrifleCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/multipurposestaffrifle/MultipurposeStaffrifleCastEvent.java) · [FullautoRapidcastSpellrifleCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/fullautorapidcastspellrifle/FullautoRapidcastSpellrifleCastEvent.java) · [MagiAgentSuitArtificeEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/MagiAgentSuitArtificeEvents.java) · [SpellgunAmmoConsumptionGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/spellgun/SpellgunAmmoConsumptionGameTests.java) · [GemsBulletRuneGameTestScenarios](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/integration/gems/GemsBulletRuneGameTestScenarios.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.spellgun.SpellgunAmmoConsumption` · SHA-256 da classe `4fd34bbf5042971699a659179ac25bc4d664d2fff33393e0876f376b2e26f5a9`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, comparar p = 0, 0,5 e 1, mudança de capuz no mesmo tick, joia, recast, falta de saldo e a opção de mana nas duas posições.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
