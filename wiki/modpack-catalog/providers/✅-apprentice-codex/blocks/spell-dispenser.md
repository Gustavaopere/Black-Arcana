# Spell Dispenser

**`apprenticecodex:spell_dispenser`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.spell_dispenser`). Interpretação funcional em português — projeta a magia de um pergaminho por automação com recursos do bloco e perfil de conjurador configurável. A variante criativa usa o mesmo fluxo.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/spell_dispenser.json` produz 1 por operação. Padrão `WWW/WBW/ARA` com A = `irons_spellbooks:arcane_ingot`, B = `minecraft:bow`, R = `minecraft:redstone`, W = `#minecraft:planks`.

### Acionamento e condições

`SpellDispenser.setPlacedBy` grava o perfil do jogador que colocou a variante normal. A face é oposta à direção de colocação. `useWithoutItem` abre o menu no servidor. `SpellDispenserMenu.stillValid` verifica bloco e distância ao quadrado de até 64 ao centro na operação estacionária. Em modo montado esse método retorna verdadeiro. Os nove slots permitem uma unidade cada. A posição 0 aceita um `Scroll` e as posições 1–8 recebem insumos de mana. A permissão de inserir não garante que o feitiço seja executável.

No servidor, `neighborChanged` chama `SpellDispenserBlockEntity.tryActivate` na subida do sinal e marca `TRIGGERED` se o bloco continua presente, inclusive após tentativa sem êxito. A descida limpa a exigência de reinício e o indicador. Energia estável não repete o cast instantâneo quando a recarga expira. A máquina não despende uma unidade do pergaminho por cast. O servidor trabalha com uma cópia e verifica o original durante canalização.

`SpellDispenserSpellValidator.validate` exige `ISpellContainer`, exatamente uma magia ativa não vazia com ID, `SpellDispenser.enable` verdadeiro (padrão), permissão na lista do servidor quando habilitada, tipo `INSTANT`, `LONG` ou `CONTINUOUS`, `SpellRecastCompatibility.hasNoRecastWithoutCaster` e perfil conhecido. `enableSpellAllowlist` começa falso. Ativá-lo sem preencher `spellAllowlist` recusa todas. `tryActivate` também verifica recarga, fonte, proprietário obrigatório e ausência de canalização concorrente. Um aviso ou som não certifica execução.

### Proprietário, variante e projeção

O recurso `data/apprenticecodex/spell_dispenser_spell_profiles/profiles.json` tem 108 IDs distintos. `SpellDispenserSpellProfileManager.apply` ordena por ID textual de recurso e substitui a entrada por ID de magia ao mesclar. No JAR, nove definições sem objeto de perfil recebem `DEFAULT`, que exige proprietário, usa modos automáticos e deslocamentos zero. As outras 99 dispensam o dono obrigatório. Destas, 56 pedem `neutral_living`, 34 apenas tornam o proprietário opcional, cinco especificam `tracked_anchor`, três sobem 0,5 bloco e uma desloca −1 na direção frontal. São condições de execução de magias internas e externas, sem novo registro de spells.

`SpellDispenserVariant.CREATIVE` corresponde ao bloco e item `apprenticecodex:creative_spell_dispenser`. O menu exige criativo ou permissão 2. A variante restringe notificações de falha, não guarda o dono nem solta os itens armazenados na rota de remoção. Consequentemente um perfil obrigatório sem proprietário impede a execução mesmo com mana isenta. No fluxo normal a remoção interrompe o cast e pode soltar o conteúdo.

`SpellDispenserCastHelper.resolveCasterProfile` usa UUID e nome válidos, ou o perfil sintético `[SpellDispenser]` quando permitido e sem dono. `AUTO` resolve para jogador simulado, `NEUTRAL_LIVING` usa outro executor. `CastSource.COMMAND` e `SpellSelectionManager.MAINHAND` são os argumentos padrão. A sessão pode substituir o executor por uma âncora rastreada explícita em casts contínuos. No modo automático `bindTrackedAnchorIfNeeded` considera `EntityCastData` de `AbstractConeProjectile`. Não atribuir automaticamente dano ou XP ao instalador.

`resolveCastOrigin` parte do centro do bloco. Com vetor frontal unitário F, soma `F × (0,7 + forwardOffset)`, `side × sideOffset` e `upOffset` vertical. O lateral normaliza o produto vetorial de F com Y, usando Z quando `abs(F.y) > 0,9` e X se o comprimento ao quadrado for inferior a `1e−6`. Soma offsets angulares e limita pitch a −90°…90°. `moveCaster` desconta a altura dos olhos para posicionar os pés. Alcance, colisão, dimensões de projétil, área, dano, cura e vítimas dependem da magia e do executor resultante. O deslocamento não define o alcance.

### Consumo e recarga

`SpellManaAccessHelper` limita a reserva do bloco a 0–1000, com 1000 na criação e na ausência da chave inteira salva. Custo por débito `max(0,getManaCost(nível do pergaminho))`, recusado se a reserva for insuficiente. `creativeManaConsumption` começa falso. Nesse caso a variante criativa é isenta e o proxy recebe a mana máxima.

- Em `tryCast`, após preparar os dados e sincronizar a mana do proxy, a rotina verifica `checkPreCastConditions`, chama `onServerPreCast` e tenta debitar. Um `LONG` faz um tick extra de cast antes de `onCast`. Segue `onServerCastComplete`. Falha depois do débito não implica restituição. Exceção em `onCast` ou na conclusão já pode devolver recarga apesar de resultado negativo.
- `tryStartContinuousCast` usa tempo efetivo não negativo do executor, ou duração explícita não negativa quando fornecida. Há um débito inicial depois da pré-conjuração. `tickContinuousCast` reduz o tempo e termina se esgotado. Com `(restante + 1) % 10 == 0` tenta novo débito antes de `onCast`. Insuficiência cancela. Após o pulso, se restam menos de dez ticks, encerra. `onServerCastTick` tem cadência separada. `finishContinuousCast` associa recarga ao fato de ter alcançado `onCast`. A abertura sozinha não assegura pulso.
- `resolveCooldownTicks` calcula B como `max(0,getSpellCooldown())`, somando `max(0,getEffectiveCastTime(nível,proxy))` apenas para `LONG`. Para B positivo, `scaleCooldownTicks` toma `ceil(B × max(0,M))`, zero se escala nula e teto `2147483647`. `SpellDispenserServerConfig` define `cooldownMultiplier` normal 1, mínimo 0,1, e `creativeCooldownMultiplier` 0,1, mínimo 0, ambos até `Double.MAX_VALUE`. Exemplo com B = 41 ticks, 41 na variante normal e 5 na criativa pelos padrões. O contador reduz uma unidade por tick processado.

### Abastecimento e persistência

`serverTick` tenta consumir fluido, avança recarga, processa o contador de reposição e trata a sessão. O tanque de 1000 mB requer fluido de poção compatível e, se ocupado, mesmo fluido e dados. `tryConsumeStoredManaPotionFluid` consome doses inteiras de 250 mB enquanto o ganho positivo couber por completo. A cada 40 ticks `tryRefillMana` escolhe entre os slots 1–8 a maior dose que cabe por inteiro, favorecendo o primeiro empate. Gasta uma dose de [Spellcaster’s Flask](../tools/spellcasters-flask.md) ou substitui uma poção por garrafa. O handler de automação exclui o pergaminho e retira garrafas ou frascos vazios.

`ManaPotionRecoveryHelper.getRecovery` aceita poção comum com efeitos exclusivamente de mana instantânea. Para o primeiro efeito, `L = amplificador + bônus + 1`. Bônus é o nível de [Glow Energy](../enchantments/glow-energy.md) no frasco e zero na poção comum. Com L positivo recupera `trunc(25 × L + 1000 × (L × 0,05f))`, por exemplo 75 para L = 1. Constantes verificáveis com `javap -p -constants -classpath "$IRON" io.redspace.ironsspellbooks.effect.InstantManaEffect` no Iron’s 3.16.4. O comparador indica zero sem mana e `clamp(1 + floor(14 × mana/1000),1,15)` com mana positiva.

`saveAdditional/loadAdditional` persistem `Inventory`, `OwnerUuid` e `OwnerName` quando admitidos, `ContinuousResetRequired`, `CooldownRemaining`, `CurrentMana`, `RefillCheckTicks` e `ManaPotionFluid` quando presente. A sessão ativa é transitória. O servidor cancela por perda do sinal, fonte diferente em quantidade ou componentes, perda do dono necessário, desativação do sistema ou recusa da lista. Atualiza posição e direção durante a canalização. A conclusão com sinal ainda alto marca necessidade de reinício. O bloco envia atualizações ao mundo e o menu recebe estado para exibição.

### Integrações de movimento

Em Create 6.0.10, [SpellDispenserMovementBehaviour](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/create/SpellDispenserMovementBehaviour.java) tenta instantâneas e longas em `visitNewPosition` com a normal montada e `MountedManaAccess`. `tick` processa a canalização conforme `!context.disabled`, a transição de energia, o bloqueio de reinício e a recarga. `mustTickWhileDisabled` retorna verdadeiro. `stopMoving` encerra a sessão. Se o projetor [SpellDispenserSableCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/sable/SpellDispenserSableCompat.java) estiver registrado e houver subnível, `projectCastFrame` transforma origem e normal pela pose lógica. A ordem observada em execução com outros mods ainda exige teste.

N/A para nível próprio ou fórmula universal de dano do bloco. Cada spell preserva seus consumidores de potência e impacto.

## Interoperabilidade

Os perfis de dados, a configuração e os handlers existem no provider. Uma perk de redução de custo afetaria a entrada e os pulsos, enquanto mudar a recarga não altera a cadência interna. Deduplicar por dimensão, posição ou plataforma, sessão e magia. Sem vínculo autoritativo ao jogador, não creditar Mastery. Preservar regras de proteção de mundo e filtros nativos. Black Arcana preserva as políticas de mundo, RPG Skill Tree controla a progressão e Mastery e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [SpellDispenser](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spelldispenser/SpellDispenser.java) · `neighborChanged(BlockState, Level, BlockPos, Block, BlockPos, boolean)` · 64 → `tryActivate`.
- [SpellDispenserBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spelldispenser/SpellDispenserBlockEntity.java) · `tryActivate()` · 28 → `validate`, 81 → `validate`, 106 → `validate`, 288 → `tryStartContinuousCast`, 344 → `tryCast`, 355 → `startCooldown`.
- [SpellDispenserSpellValidator](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spelldispenser/SpellDispenserSpellValidator.java) · `validate(ItemStack)` · 96 → `getActiveSpells`, 319 → `hasNoRecastWithoutCaster`, 340 → `getProfile`.
- [SpellDispenserCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spelldispenser/SpellDispenserCastHelper.java) · `tryCast(ServerLevel, Vec3, Vec3, SpellDispenserSpellValidator$ValidationResult, ItemStack, GameProfile, SpellDispenserManaHelper$ManaAccess, CastSource, String)` · 234 → `checkPreCastConditions`, 333 → `onServerPreCast`, 388 → `tryConsumeSpellMana`, 472 → `onServerCastTick`, 608 → `onServerCastComplete`.
- [SpellDispenserCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spelldispenser/SpellDispenserCastHelper.java) · `tryStartContinuousCast(ServerLevel, Vec3, Vec3, SpellDispenserSpellValidator$ValidationResult, ItemStack, GameProfile, SpellDispenserManaHelper$ManaAccess, CastSource, String, Integer)` · 482 → `tryConsumeSpellMana`.
- [SpellDispenserCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spelldispenser/SpellDispenserCastHelper.java) · `tickContinuousCast(ServerLevel, SpellDispenserCastHelper$ContinuousCastSession)` · 66 → `handleCastDuration`, 110 → `tryConsumeSpellMana`, 125 → `markReachedOnCast`, 239 → `onServerCastTick`.
- [SpellDispenserCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spelldispenser/SpellDispenserCastHelper.java) · `scaleCooldownTicks(int, double)` · 14 → `ceil`.
- [SpellDispenserManaHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spelldispenser/SpellDispenserManaHelper.java) · `tryRefillMana(SpellDispenserManaHelper$ManaAccess)` · 56 → `resolveRefillCandidate`, 126 → `setCurrentMana`.

A fonte inclui `SpellDispenserActivationGameTests`, `SpellDispenserContinuousCastGameTests`, `SpellDispenserManaGameTests`, `CreativeSpellDispenserGameTests` e `CreateDispenserCastingGameTests`. A presença das classes não comprova aprovação. Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Comparar bordas durante recarga, variante sem dono, mana para apenas um débito, troca de pergaminho, reload durante canalização, dois observadores e transição entre bloco e plataforma.
