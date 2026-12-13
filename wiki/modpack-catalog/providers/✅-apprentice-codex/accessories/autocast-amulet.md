# Amulet of Spell Autocast

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Lê uma fila de pergaminhos calibrados e inicia automaticamente a primeira magia elegível do jogador.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `AUTOCAST_AMULET` → `apprenticecodex:autocast_amulet`. Encaixe declarado em `data/curios/tags/item/necklace.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Em `PlayerTickEvent.Post`, a cada 20 ticks do `ServerPlayer`, exige `MagicData` livre. Percorre amuletos equipados por identificador Curios e índice, depois posições 0–3 em ordem. Avança ao próximo amuleto se o atual está em espera ou sem candidato. Um início ou bloqueio encerra a busca desse tick.

Há quatro posições armazenáveis, com uma habilitada mais uma por melhoria dentre três ajustes. A tag `apprenticecodex:scrollcaster_gauntlet_slot_upgrades` contém `irons_spellbooks:lesser_spell_slot_upgrade` por padrão. Pode armazenar INSTANT e LONG. Só o Silver Ring único habilita executar LONG. A magia deve ser válida, diferente de `none` e com `getRecastCount(nível, null) ≤ 0` (exceção rejeita). Transcendence aplicável positivo acrescenta 1 ao nível lido antes da validação e de `getLevelFor`.

Com Wisdom Shard único, exige perfil presente e todas as condições atendidas. O reload ordena recursos por ID e a última definição de cada magia prevalece. O perfil requer ao menos uma condição. Razão de vida exige máximo positivo e valor ≤ limite [0, 1]. O efeito deve existir no registro e sua duração bruta ser ≤ limite inteiro [0, 2147483647] em ticks. Ausência no jogador vale 0.

Em `data/apprenticecodex/autocast_amulet_spell_profiles/profiles.json`, são 17 entradas e 16 IDs distintos de `irons_spellbooks`. Heal exige vida ≤ 50% e Greater Heal ≤ 20%. Os efeitos de mesmo ID de heartstop, abyssal_shroud, echoing_strikes, evasion, fortify, thunderstorm, gluttony, oakskin e spider_aspect exigem ≤ 0. Para invisibility → true_invisibility o limite é 10. Para planar_sight (duplicado idêntico), angel_wing → angel_wings, haste → hastened e charge → charged, é 20.

## Efeitos e parâmetros

1. Limpa dados adicionais e pula magia não aprendida quando exigida ou em recarga. Fora do criativo, mana abaixo de `getManaCost(nível efetivo)` avisa e bloqueia. Falha de `canBeCastedBy` com mensagem bloqueia, sem mensagem pula. Falha das precondições limpa dados, solicita recarga SWORD e bloqueia. Bloqueio grava espera de 60 ticks e pula essa posição uma vez ao retomar.
2. Cessa o uso de item e publica `SpellPreCastEvent`. Cancelamento devolve a busca à sequência. Reserva custo inteiro ≥ 0 por UUID, inicia SWORD no slot `necklace_índice` com tempo efetivo, registra o stack, chama `onServerPreCast` e sincroniza início. LONG com Silver Ring completa imediatamente em ordem `castSpell`, `onServerCastTick`, `onServerCastComplete`. Alcance, alvos e impacto dependem da magia. Os pergaminhos armazenados não sofrem consumo nesse caminho.
3. `SpellOnCastEvent` LOWEST aplica o custo reservado se o amuleto continua como item de conjuração e o jogador não tem instabuild. Pode substituir descontos anteriores. `SpellCooldownAddedEvent.Pre` LOWEST recalcula sem multiplicador SWORD. Em `WeaponImbueCooldownHelper`, B é o menor candidato positivo entre base da magia em ticks, desconto aplicável de [Craftsman's Delight](craftsmans-delight.md) e botas Magi Agent. Com base zero, B = 0. Para x = `COOLDOWN_REDUCTION`, f(x) = x até 1,5 e `2 − 0,25/(x − 1)` acima (Iron's `Utils.softCapFormula` @0–25). A recarga é `trunc(B × (2 − f(x)))` mais o tempo efetivo de conjuração apenas para LONG com Silver Ring (nível em curso ou 1). Mesmo com `CREATIVE_COOLDOWN` desligado, agenda recarga criativa após terminar, descartando pendência se faltam dados, magia válida, ou se já há recast ou recarga.

## Autoria, estado e rede

O dono é o jogador. `SpellCalibration.Scrolls` e ajustes ficam no stack. `initializeSpellContainer` converte o formato legado. `autocast_retry_sequence_tick` e `autocast_retry_skip_slot` usam dados próprios do stack e referência a `tickCount`, sujeita a mudança ao reconectar. Reserva de mana e recarga criativa são mapas em memória. O servidor sincroniza IDs de perfis, avisos, estado de lançamento e início para observadores, sem delegar elegibilidade ao cliente.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [AutocastAmulet](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/autocastamulet/AutocastAmulet.java) — `canAutoCastSpell(ItemStack, AbstractSpell, int)` @0–41, `getEnabledSpellSlotCount(ItemStack)` @0–45, `scheduleRetrySequence(ItemStack, long, int)` @0–14.
- [AutocastAmuletAutoCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/autocastamulet/AutocastAmuletAutoCastEvent.java) — `tryCastFirstAvailableSpell(ServerPlayer, MagicData, SlotResult, AutocastAmulet, int)` @0–403, `beginAutoCast(ServerPlayer, MagicData, ItemStack, SpellData, int, String, int)` @0–210.
- [AutocastAmuletManaCostOverrideEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/autocastamulet/AutocastAmuletManaCostOverrideEvent.java) — `onSpellCast(SpellOnCastEvent)` @0–109.
- [AutocastAmuletCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/autocastamulet/AutocastAmuletCastEvent.java) — `resolveAutocastCooldownTicks(AbstractSpell, ServerPlayer, CastSource, MagicData, ItemStack)` @0–56, `onPlayerTick(PlayerTickEvent$Post)` @0–179.
- [AutocastAmuletSpellProfileManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/autocastamulet/AutocastAmuletSpellProfileManager.java) — `apply(Map, ResourceManager, ProfilerFiller)` @0–56, `canCastWithWisdomShard(ServerPlayer, SpellData)` @0–49.
- [AutocastAmuletSpellProfile](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/autocastamulet/AutocastAmuletSpellProfile.java) — `matches(LivingEntity)` @0–75.
- [AutocastAmuletMobEffectCondition](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/autocastamulet/AutocastAmuletMobEffectCondition.java) — `matches(LivingEntity)` @0–47.
- [TriggeredSpellCastHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/TriggeredSpellCastHelper.java) — `completeLongCastImmediately(ServerPlayer, int, AbstractSpell, MagicData)` @0–38.

## Interoperabilidade e validação

O perfil por datapack é extensão real. Uma perk de prioridade da fila seria hipótese em `tryCastFirstAvailableSpell`, sujeita a bloqueios e ao custo reservado. Mastery deduplica por jogador, slot, magia e conjuração aceita, excluindo busca, notificação e recarga. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, testar perfil ausente, repetição após reconectar, ajuste LONG, duas filas concorrentes, cancelamento e criativo.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
