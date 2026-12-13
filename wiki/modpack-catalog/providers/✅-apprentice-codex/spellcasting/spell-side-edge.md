# Spell-Sided Edge

**Equipamento mágico de mão principal** · `apprenticecodex:spell_side_edge`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Expõe uma magia pela roda do Iron’s e transfere ao portador parte dos modificadores de um item na mão secundária. São duas regras independentes.

## Ativação e consumidores

`ItemRegistry.SPELL_SIDE_EDGE` @2449 → `SpellSideEdge`. `AbstractSpellSideEdgeItem.initializeSpellContainer(ItemStack)` roda na instância padrão, na criação e no tick de inventário do servidor. Ignora stack nula, vazia ou já configurada. O fornecedor @21 aponta para [Edge Dancer](../evocation/edge-dancer.md). `InitialSpellContainerHelper.setInitialContainer` configura um slot, visível na roda, sem exigir equipamento pelo contêiner. Insere o feitiço habilitado no índice 0, nível 1, bloqueado. Se estiver desabilitado, o contêiner pode ficar vazio. O primeiro cast de Edge Dancer ainda exige este item na mão principal. A exceção de recast pertence à magia.

`SpellSideEdgeOffhandAttributeBridgeEvent.onPlayerTick(PlayerTickEvent.Post)` chama `sync(ServerPlayer)`. `resolveDesiredModifiers` @11 exige jogador vivo e este tipo concreto na principal. Lê o item secundário, inclusive quando for outro equipamento que não o [espelho](spell-side-edge-mirror.md). Compara os modificadores que **essa mesma stack** forneceria para `MAINHAND` e `OFFHAND`, via `forEachModifier`. Exclui `ATTACK_DAMAGE` e `ATTACK_SPEED`.

## Parâmetros e custos

Raridade rara, uma unidade, resistente ao fogo, durabilidade 1.561 e encantabilidade 22. Reparo com `ARCANE_INGOT` do Iron’s. Na principal, `ADD_VALUE` +3 de dano e −1,6 de velocidade (4 e 2,4 com bases de jogador 1 e 4). Permite varredura, Wisdom, Alacrity, Reflux, Reservoir e Tense, além de regras de espada e compatibilidade Malum. `AttributeEnchantmentResolver.addModifiers` e `MagicAttributeModifierHelper.mergeLinearMagicModifiers` participam dos atributos. Epic Fight 21.17.3.1 recebe o perfil `epicfight:dagger` com negação de armadura 10, impacto 0,8 e `max_strikes=1`. Better Combat, ausente na modlist, herdaria `bettercombat:dagger`. Sua política condicional suprime empunhadura dupla quando as mãos estão ocupadas e a secundária não é o espelho.

Para `ADD_VALUE` e `ADD_MULTIPLIED_BASE`, `buildBridgeModifiers` soma por atributo e operação, subtrai o total secundário do principal (`dsub` @469) e aplica apenas diferenças positivas. Exemplo com +20 na principal e +8 na secundária gera +12 transitórios. Para `ADD_MULTIPLIED_TOTAL`, havendo qualquer entrada secundária do mesmo par, não copia as principais. Na ausência dela copia cada fator com ID remapeado.

A ponte é passiva e atua só no portador. Mana, recarga, área e projétil próprios são N/A. Edge Dancer declara 50 de mana, 40 ticks de preparação, cooldown de 30 s e duração `round(1.200 × potência/100)` ticks. O item não cobra de novo esses valores.

## Autoria e ciclo de vida

O contêiner fica na stack. `APPLIED_MODIFIERS` é um mapa de sessão por UUID. A comparação de snapshots agrega fatores totais por `∏(1+x) − 1`, removendo os antigos quando muda o resultado. `applyModifiers` consulta o atributo disponível, remove o identificador repetido e chama `addTransientModifier` @97. A perda da condição esvazia a ponte. Logout e clone limpam o estado anterior. O redirecionamento opcional `MalumReplenishingOffhandMixin` em `triggerReplenishing` pode trocar a stack consultada pela secundária se possuir Replenishing e a principal herdar de `AbstractSpellSideEdgeItem`. A recarga continua no Malum 1.8.2. O redirecionamento tem `require=0`.

## Contrato de integração

Observar no servidor a alteração efetiva por atributo, operação e jogador. Uma futura perk sobre a diferença positiva teria de preservar o empilhamento e o descarte. O tick da ponte e a leitura da roda não concedem Mastery. A execução da magia e a criação do espelho têm uma única raiz. Os eventos e o método de cálculo são referências de leitura, sem mutador homologado. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[SpellSideEdge](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellsideedge/SpellSideEdge.java) · `a58f4040cbc1e99d` · [AbstractSpellSideEdgeItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellsideedge/AbstractSpellSideEdgeItem.java) · `bb456b387d2e296c` · [InitialSpellContainerHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/InitialSpellContainerHelper.java) · `2e85b297dffe9efe` · [SpellSideEdgeOffhandAttributeBridge](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellsideedge/SpellSideEdgeOffhandAttributeBridge.java) · `03ea91beba48bf53` · [SpellSideEdgeOffhandAttributeBridgeEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/SpellSideEdgeOffhandAttributeBridgeEvent.java) · `37866ae0b3d26950` · [BetterCombatDualWieldingPolicyCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/bettercombat/BetterCombatDualWieldingPolicyCompat.java) · `31aa4cadac4d9324` · [MalumReplenishingOffhandMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/MalumReplenishingOffhandMixin.java) · `05b4c3b3a7faffae`

- `data/apprenticecodex/capabilities/weapons/spell_side_edge.json` · SHA-256 `24d550ed7bcf5a0d6bf8f43c2c7c9ac7342542ab484d421e75e5be16bf0adbe8`
- `data/apprenticecodex/weapon_attributes/spell_side_edge.json` · SHA-256 `733c1c21814708f8e7072719190ea5f003e290b5b8aeff1195de0b77209e81a0`
- `data/apprenticecodex/recipe/spell_side_edge.json` · SHA-256 `ee1ee4c080ecf11523fef07c91af7f95c0d289a9c604cf5135c8bf69fc6b41e1`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.spellsideedge.SpellSideEdge`

**NÃO VERIFICADO em jogo.** Comparar mão vazia, outra peça e espelho. Conferir operações iguais e diferentes, troca de mão, login, morte, clone, mana real, restauração e presença dos modificadores em cliente e servidor.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
