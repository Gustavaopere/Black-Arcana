# Catalystbook of Chargecast

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:chargecast_catalystbook` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.chargecast_catalystbook`. **Interpretação funcional** — Converte uma magia instantânea em conjuração com tempo de preparo e bônus temporário de potência.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

Em `use`, se já conjura, o servidor cancela e consome a interação. Usa a seleção de Iron's se houver Wisdom Shard, senão o pergaminho selecionado. Ausência passa. Recusa tipos diferentes de INSTANT, `IChargecastStaffbowIncompatibleSpell` e IDs de `spellDenylist` (vazia por padrão). Cliente sinaliza intenção. Servidor pede `attemptInitiateCast` com nível de `getLevelFor`, SWORD, true e slot da mão. Se aceito, reinicializa o mesmo cast com nova duração, guarda o item e envia `UpdateCastingStatePacket`. `MagicManagerMixin` suprime `onServerCastTick` durante a carga gerenciada e encaminha a conclusão para `ChargecastCatalystbookCastEvents.castWithPowerBonus`.

`LivingIncomingDamageEvent` cancela com tempo restante positivo, salvo tag LONG_CAST_IGNORE, marca de veneno retirada por `popMarkedPoison` ou Concentration Amulet. `PlayerRecastsMixin.tick` compensa a passagem do tempo do recast ativo da mesma magia somando o intervalo real nos ticks de processamento até INT_MAX.

## Efeitos, custos e parâmetros

Se x é CAST_TIME_REDUCTION, `Utils.softCapFormula` de Iron's (BCI 0–25) dá S = x até 1,5 e `2 − 0,25/(x−1)` acima disso. Em `ChargecastCatalystbookServerConfig`, B = castTimeTicks 30 (1–72000), M = spellPowerMultiplier 1,2 (1–100), F = silverRingCastTimeBonusFactor 0,2 (0–100). Sem Silver Ring, duração `max(1, round(float(B × (2 − S))))` ticks e multiplicador M. Com anel, B ticks e `M × (1 + (max(1,S) − 1) × F)`. Se o atributo existe, modifica SPELL_POWER por ADD_MULTIPLIED_TOTAL com valor multiplicador − 1 só ao redor de `castSpell`, retirando-o em finally. `SchoolRuneSpellPowerTuning` usa ADD_MULTIPLIED_BASE de +10% em SPELL_POWER, ou +5% geral e +15% no atributo da escola quando a runa resolve um atributo. Encantamentos de atributo são mesclados separadamente.

Três ajustes. Melhorias da tag `scrollcaster_gauntlet_slot_upgrades` (+1 por unidade, padrão lesser_spell_slot_upgrade) expandem 1 posição até 4. Runa, fragmento, anel e Silver Spell Amplifier são opções únicas. O amplificador transfere os modificadores à mão secundária. O pergaminho permanece armazenado.

Em Iron's Spells 3.16.4, `AbstractSpell.attemptInitiateCast` (BCI 39–164) submete a solicitação no servidor a `canBeCastedBy`, condições da magia e `SpellPreCastEvent`. O êxito inicia a conjuração. Em `castSpell` (55–225), `SpellOnCastEvent` fornece custo e nível. Com fonte que consome mana, fora de recast e respeitada a opção de criativo, o saldo vira `max(0, saldo − custo)` antes de `onCast`. A recarga depende da flag de execução, recast e opção de criativo. Alvo, dano, área e duração finais pertencem à magia executada.

## Autoria, estado e sincronização

`CUSTOM_DATA/ChargecastCalibration` guarda Scrolls com Slot/Item, SelectedScrollIndex e SchoolPowerSchool. O tick servidor descarta contêiner legado e escolhe o primeiro pergaminho instantâneo válido se necessário. Seleção agachada habilitada acima de um slot. `ChargecastCatalystbookConfigSyncEvents` replica os parâmetros. `StoredScrollCastingEvents.onSelection` publica a magia interna válida na posição 0 da mão sem contêiner legado. `onCastStarted` registra mão, referência e cópia por UUID. `validateCast` no servidor, antes e depois do tick e na troca de equipamento, cancela ao trocar a referência, índice interno, magia ou nível. Diferenças de stack geram `EquipmentChangedPacket`. Os mapas em memória são limpos no logout. Transcendence positivo adiciona 1 ao nível lido do pergaminho sem regravá-lo.

## Interoperabilidade

Uma perk sobre `resolveFinalSpellPowerMultiplier` precisa respeitar a janela do atributo transitório. Mastery conta o cast concluído uma vez, sem acumular os dois inícios. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/chargecastcatalystbook/ChargecastCatalystbook.java) · `registry.ItemRegistry.<clinit>` BCI 2296–2307 para `CHARGECAST_CATALYSTBOOK`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.chargecastcatalystbook.ChargecastCatalystbook` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `ChargecastCatalystbook` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–505
- `ChargecastCatalystbook` · `int resolveCastDurationTicks(Player, ItemStack)` · BCI 0–8
- `ChargecastCatalystbook` · `double resolveFinalSpellPowerMultiplier(Player, ItemStack)` · BCI 0–8
- `ChargecastCatalystbookCastEvents` · `void castWithPowerBonus(AbstractSpell, Level, int, ServerPlayer, CastSource, boolean)` · BCI 0–149

Referência em `gametest/equipment/catalystbook`. Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar tempo reduzido com e sem anel, dano interruptivo, recast, troca de mão e restauração do atributo.
