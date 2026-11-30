# Ars Controle 1.6.16 — seis sistemas de infraestrutura, contratos bytecode exatos

**Estado:** ✅ 6/6 contratos técnicos estáticos SHA-exatos convertidos. ⛔ hooks mutadores não verificados; ⚠️ QA físico não testado; **universo integral do provider não fechado**. Nenhuma homologação de perk, runtime ou implementação na main.

## 1. JAR exato, metodologia e limites

- JAR físico auditado: `ars_controle-1.21.1-1.6.16.jar`, **313828 bytes**, SHA-1 `795567371450debec83fe634fd0114c295f7da5a`, SHA-256 `595990B532B7E8CF23A5897C39EDCDD9ADD52F208BE9517FF7304E3B35361441`. `META-INF/MANIFEST.toml`/`neoforge.mods.toml`: versão `1.21.1-1.6.16` (Minecraft 1.21.1 / NeoForge / Java 21). 258 entradas ZIP / 97 classes Java.
- A versão `1.6.15` e o checkpoint de fonte `Vonr/Ars-Controle@ecbb83ba512bc9ca7a025556fb9c62dbd32b6430` são **proveniência histórica** das fichas originais; a divergência de versão já foi resolvida. Toda afirmação material abaixo foi revalidada diretamente nos bytes do JAR `1.6.16`.
- Comando de reprodução (somente leitura, JAR nunca modificado):
  - `Get-FileHash -LiteralPath <jar> -Algorithm SHA1` e `-Algorithm SHA256`;
  - `jar tf <jar>` (inventário de entradas);
  - `javap -classpath <jar> -p -s -c -constants <classe>` para cada classe listada em §2–§7;
  - leitura seletiva de `data/ars_controle/recipe/*.json` diretamente do ZIP com Python `zipfile.read(...)`.
- Dumps completos e índice de classes: `scratch/ars-controle-1616-evidence/` (fora do repositório, não versionado). Offsets citados são **offsets de bytecode** dentro de cada método, precedidos do número de linha do dump quando útil.
- **Escopo causal nível 2:** contrato estático de identidade, ativação, condições, efeitos, parâmetros/fórmulas, produtores/consumidores, autoria/estado e interoperabilidade. A cadeia para na fronteira funcional comprovada (callbacks/efeitos de propriedade do Ars Nouveau). Não se persegue networking de renderização, IA ou persistência além do necessário ao contrato.
- Convention de prova: constantes **declaradas** (default de config) são separadas de valores **consumidos** em runtime; tentativa de efeito não é efeito aceito; histórico de fonte não é bytecode atual. `NÃO VERIFICADO` marca ausência de prova; `N/A` marca não aplicabilidade justificada.

## 2. Âncoras comuns (identidade, config, receitas)

### 2.1 Identidades (`ACNames`, `ACRegistry`)

`ACNames` declara literais exatos: `warping_spell_prism`, `scryers_linkage`, `scroll_holder`, `temporal_stability_sensor`, `remote`, `portable_brazier_relay`. `ACRegistry$Tiles.register` registra **apenas três** BlockEntityTypes — `warping_spell_prism`, `scryers_linkage`, `scroll_holder`. Não há BlockEntityType para `temporal_stability_sensor`, `remote` ou `portable_brazier_relay` (estes dois últimos são itens). `ACRegistry$Attachments` registra `relay_uuid`, `association`, `block_target` (portador `GLOBAL_POS_TARGET`) e `entity_target` (portador `ENTITY_TARGET`), todos com codec UUID ou `GlobalPos.CODEC` (offsets de registro @110, @115, @120, @125). `ACRegistry$Components` registra os data components `remote_data` (@3) e `portable_brazier` (@19), ambos `builder().persistent(CODEC).networkSynchronized(STREAM_CODEC).build()` — persistência e sincronização provider-owned.

### 2.2 Defaults de config (`ACServerConfig`, `ACStartupConfig`)

Construtor `ACServerConfig(ModConfigSpec$Builder)`, chamadas `make`/`makeBounded`/`bool` (offsets do bytecode):

| Campo | Path | Default (declared) | Bytecode |
|---|---|---|---|
| `WARPING_SPELL_PRISM_MAX_SOURCE_COST` | `warping_spell_prism.max_cost` | `-1` (sem teto configurado) | `iconst_m1` @32 |
| `WARPING_SPELL_PRISM_COST_MIN_DISTANCE` | `warping_spell_prism.cost_min_distance` | `1024` | `sipush 1024` @55 |
| `WARPING_SPELL_PRISM_COST_PER_BLOCK` | `warping_spell_prism.cost_per_block` | `0.03125` | `ldc2_w 0.03125d` @80 |
| `WARPING_SPELL_PRISM_COST_DIMENSION` | `warping_spell_prism.dimension_cost` | `2000` | `sipush 2000` @105 |
| `WARPING_SPELL_PRISM_LOAD_TIME` | `warping_spell_prism.load_time` | `600` ticks | `sipush 600` @130 |
| `WARPING_SPELL_PRISM_ALLOW_LINKING_OTHER_PLAYERS` | `warping_spell_prism.allow_linking_other_players` | `false` | `bool(..., iconst_0)` @155 |
| `SCROLL_HOLDER_SOURCE_COST` | `scroll_holder.cost` | `1000` (limites `[0, 2147483647]`) | `sipush 1000` @203; `iconst_0` @209; `int 2147483647` @213 |
| `SCRYERS_LINKAGE_LOAD_TIME` | `scryers_linkage.load_time` | `600` ticks | `sipush 600` @270 |

`ACStartupConfig` declara `SCRYERS_LINKAGE_BLACKLISTED_CAPABILITIES` (`List<String>` de paths de classe) e `SCRYERS_LINKAGE_BLACKLISTED_CLASSES` (`List<Class<?>>`). `DEFAULT_CLASS_BLACKLIST` contém `com.hollingsworth.arsnouveau.common.block.tile.LecternInvWrapper` e `appeng.api.networking.IInWorldGridNodeHost` (este último resolvido condicionalmente; mensagem `Could not find blacklisted capability class: {}` @107).

### 2.3 Receitas (JSON lidos do ZIP, SHA-1 `7955673`)

| Objeto | Tipo | Reagente | Pedestais / chaves | `sourceCost` |
|---|---|---|---|---|
| `warping_spell_prism` | `ars_nouveau:enchanting_apparatus` | `ars_nouveau:spell_prism` | 4× tag `c:ender_pearls`, 4× `minecraft:popped_chorus_fruit` | `0` |
| `scroll_holder` | `minecraft:crafting_shaped` | N/A | padrão `sss/s s/sss`, `s`=`ars_nouveau:sourcestone_slab` | N/A |
| `scryers_linkage` | `ars_nouveau:enchanting_apparatus` | `ars_nouveau:scryers_crystal` | 4× `c:ender_pearls`, 4× `popped_chorus_fruit` | `0` |
| `temporal_stability_sensor` | `ars_nouveau:enchanting_apparatus` | `minecraft:clock` | `minecraft:ender_eye`, `ars_nouveau:source_gem_block` | `0` |
| `remote` | `ars_nouveau:enchanting_apparatus` | `ars_nouveau:dominion_wand` | 4× `c:ender_pearls`, 4× `popped_chorus_fruit` | `0` |
| `portable_brazier_relay` | `ars_nouveau:enchanting_apparatus` | `ars_nouveau:brazier_relay` | 2× `c:ender_pearls`, 2× `popped_chorus_fruit`, 2× `ars_nouveau:manipulation_essence`, `minecraft:nether_star`, `ars_nouveau:wilden_tribute` | `0` |

`sourceCost: 0` é custo de **aquisição**, não garantia de custo zero no uso.

## 3. Warping Spell Prism

**Classes:** `dev.qther.ars_controle.block.WarpingSpellPrismBlock`, `...block.tile.WarpingSpellPrismTile`, config `ACServerConfig`, periférico opcional `...cc.WarpingSpellPrismPeripheral`.

**Alvo:** `WarpingSpellPrismTile` guarda um alvo por vez — attachment `block_target` (`GlobalPos`) ou `entity_target` (UUID); §2.1 prova os attachments. `onLastConnection(GlobalPos, Direction, LivingEntity, Player)` descriptor `(Lnet/minecraft/core/GlobalPos;Lnet/minecraft/core/Direction;Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/player/Player;)L...IWandable$Result;`: guarda de other-player @67–116 — `Player.isCreative()` @75, leitura de `ALLOW_LINKING_OTHER_PLAYERS` @84, `UUID.equals` @108–116 → falha `ars_controle.target.set.fail.other_player`; vínculo a si mesmo permitido (default `false` aplica-se apenas a **outro** jogador).

**Fórmula de Source (`getSourceRequired(HitResult)`, descriptor `(Lnet/minecraft/world/phys/HitResult;)I`):**

- `null` → `0` @0–5.
- `BlockHitResult`: `D2 = BlockPos.getCenter().distanceToSqr(this.getBlockPos().getCenter())` @18–42; `EntityHitResult`: `D2 = EntityHitResult.getLocation().distanceToSqr(this.getBlockPos().getCenter())` @74–102. Ambos os ramos contemplados pelo helper.
- `Cdim = COST_DIMENSION` (2000) se `getTargetLevel() != level`, senão `0` @43–71 e @103–129.
- `M = COST_MIN_DISTANCE` (1024); `M2 = M*M` (`imul` @155); `P = COST_PER_BLOCK` (0.03125) @158–170.
- Se `D2 <= M2` @172–177 → `return max(0, Cdim)` @236–242.
- Se `D2 > M2`: `maxCost = MAX_SOURCE_COST`; `< 0` → `2147483647` @180–204; retorno `max(0, (int) min((double) maxCost, Cdim + sqrt(D2 − M2) * P))` @206–235 (`Math.sqrt` @218, `Math.min` @228, `d2i` @231, `Math.max` @232).
- A fórmula é `sqrt(D2 − 1024²)`, **não** `distância − 1024`. `max_cost=-1` é convertido em teto `Integer.MAX_VALUE` no uso.

**Roteamento de projétil (`WarpingSpellPrismBlock`) — divergência de custo confirmada:**

- Ramo **entidade**: `SpellResolver.onResolveEffect(level, EntityHitResult)` @551, `remove(DISCARDED)` @556–559, **`return` @562** — antes do bloco de dedução de Source. Portanto, no bytecode `1.6.16`, o ramo de entidade **não paga** o Source calculado; `getSourceRequired` o suporta, mas `onHit` não o invoca nesse ramo.
- Ramo **bloco**: continua até `getSourceRequired(hitResult)` @609, e `SourceUtil.takeSourceMultipleWithParticles(pos, level, 19, source)` @619–626 (raio literal `19`, custo `source`); falha de saque emite partículas `WITCH` @632+. Esses são os únicos pontos onde a taxa é cobrada.
- `changeSpellLevel(ServerLevel, EntityProjectileSpell)` descriptor `(Lnet/minecraft/server/level/ServerLevel;L...EntityProjectileSpell;)L...EntityProjectileSpell;`: cria novo projétil via `EntityType.create` @4–8, copia `restoreFrom` @16–21, `resolver` @22–26, `prismRedirect` @29–34, `age` @37–42, `pierceLeft` @45–50, `numSensitive` @53–58, `deltaMovement` @61–66, `addDuringTeleport` @69–71 e remove o original com `RemovalReason.CHANGED_DIMENSION` @74–78. É o **mesmo** resolver causal, não um novo cast.

**Ticket de chunk:** se `load_time > 0`, `TicketType.create("warping_spell_prism", comparator, load_time)` @233–246 e `ServerChunkCache.addRegionTicket(ticket, chunkPos, 3, chunkPos, true)` @249–255 (nível/raio `3`). Se `load_time <= 0`, destino não carregado → descarta projétil (`isLoaded` @265, partículas `ANGRY_VILLAGER`). O force-load é do provider; não é herdado pelo Black Arcana.

**Superfície CC:** `ArsControle.onRegisterCapabilities` só chama `ACPeripherals.register` se `ModList.isLoaded("computercraft")` @21–33. `WarpingSpellPrismPeripheral` expõe `setTarget`, `setTargetWithLevel`, `target()` e `sourceNeeded()`. CC:Tweaked não é JAR de topo na modlist física atual → superfície `OPCIONAL / AUSENTE`.

**Fronteira:** Ars Nouveau detém spell/resolver/projétil/Source; Ars Controle detém alvos, redirecionamento, ticket e regra extra de Source. Um Black Arcana não deve replayar o spell no destino, duplicar cooldown/Mastery/Danger ou herdar force-load.

## 4. Warp Scroll Holder

**Classes:** `...block.ScrollHolderBlock`, `...block.tile.ScrollHolderTile`, periférico `...cc.ScrollHolderPeripheral` (condicional CC, §3).

**Item aceito:** `ScrollHolderTile.canHoldStack` descriptor `(Lnet/minecraft/world/item/ItemStack;)Z` exige o componente `DataComponentRegistry.WARP_SCROLL` @1 e validade do dado; o slot é exposto como `IItemHandler` (`getItemHandler`). O formato de destino continua sendo o Warp Scroll do Ars Nouveau — sem formato paralelo.

**Construção de portal (`update()`):** guarda `ServerConfig.ENABLE_WARP_PORTALS` @68 (desligado → não cria portal). Varredura de moldura com limites literais: `bipush 22` @395 e pares `iconst_2`/`bipush 22` @600–641; preenchimento via `BlockPos.betweenClosed` @825 e @1065; células internas vazias recebem `PortalBlock` com estado `AXIS` @1199–1212. Existing `PortalBlock` @459/635 são preservados; remoção do scroll limpa o interior.

**Source:** `SCROLL_HOLDER_SOURCE_COST` @1133 (default 1000, §2.2) e `SourceUtil.takeSourceMultipleWithParticles` @1164 — uma tentativa de saque quando se forma interior novo; células já existentes suprimem a cobrança naquela atualização. É custo do provider, não se duplica.

**Fronteira:** Ars Nouveau detém Warp Scroll e PortalBlock/PortalTile; Ars Controle detém moldura/holder e a carga. Black Arcana Stage 07.04 mantém contracts próprios de destino seguro, consentimento e no-force-load; presença de portal Ars não autoriza bypass de `WorldEffectPolicy`.

## 5. Scryer's Linkage

**Classes:** `...block.ScryersLinkageBlock`, `...block.tile.ScryersLinkageTile`, `...mixin.ComparatorBlockMixin`, registro em `ArsControle.onRegisterCapabilities`.

**Alvo:** attachment `block_target` (`GlobalPos`); tag `ars_controle:scryers_linkage_blacklist` rejeitada; `getTargetInfo()` devolve `Pair<ServerLevel, BlockPos>` ou `null`. É uma referência, não cópia de estado.

**Delegação genérica:** `onRegisterCapabilities` itera `BlockCapability.getAll()` @36 e, para cada capability, verifica as classes em `SCRYERS_LINKAGE_BLACKLISTED_CLASSES` via `Class.isAssignableFrom(typeClass)` @99–108; classes permitidas são registradas no BlockEntityType `SCRYERS_LINKAGE` @117–126. `getCapability(BlockCapability, C)` descriptor `(Lnet/neoforged/neoforge/capabilities/BlockCapability;Ljava/lang/Object;)Ljava/lang/Object;`: `getTargetInfo()` @0–4, `null` → `null` @5–10, monta `Query(cap, ctx)` @14–24 e consulta `CAPABILITY_CACHES` @26+ (cache Guava) que cria um `BlockCapabilityCache` para o alvo remoto. Rejeição ocorre quando tipo ou implementação casa com a blacklist.

**Recursão:** tratamento de `StackOverflowError` na tabela de exceções de `ArsControle` @192 — linkagem circular é logada, alvo removido e nenhuma capability devolvida (fail-closed). `notifyChange`/`setBlock` chamam `Cache.invalidateAll()` @148–149, @189–190; o ticker compara identidade do BlockEntity remoto e chama `invalidateCapabilities()` @217 e `updateNeighborsAt` @230. `ComparatorBlockMixin` injeta sinal analógico contextual.

**`load_time`:** `scryers_linkage.load_time = 600` está **declarado** (§2.2), mas os paths auditados de `ScryersLinkageBlock`/`Tile` e de registro de capability **não contêm** `addRegionTicket` nem referência ao campo. Não se afirma force-load de 600 ticks; comportamento efetivo de chunk-load permanece `NÃO VERIFICADO`.

**Proteção:** interação posta `BlockEvent.BreakEvent` na posição do Linkage; a capability obtida pertence ao provider remoto. Black Arcana não deve inferir autorização de `GlobalPos`, duplicar transferências nem herdar force-load.

## 6. Temporal Stability Sensor

**Classe:** `...block.TemporalStabilitySensorBlock`. **Sem BlockEntityType** (§2.1) — comportamento inteiramente no bloco.

**Sinal (`getAnalogOutputSignal(BlockState, Level, BlockPos)` descriptor `(L...BlockState;L...Level;L...BlockPos;)I`):** exige `ServerLevel` @0–4; `getAverageTickTimeNanos()` @15–18; `l2d`; `* 15.0d` @22–25; `/ 50.0d` @26–29; `/ NANOSECONDS_PER_MILLISECOND` @30–35; `Math.round` @35–38; `l2i`/`ireturn` @39. Ou seja `round(avgMs * 15 / 50)`. **Sem clamp explícito a 0–15** neste método; saturação downstream não é inferida sem QA. Fora de servidor → `0` @40–41.

**Agendamento (`tick`):** `scheduleTick(pos, block, 10, TickPriority.EXTREMELY_HIGH)` @18–23 em `tick`, e @76–78 (offsets 14–19) em `setPlacedBy` no assentamento inicial. Custo de many-sensor é concern de performance, não de magia temporal.

**Disposição:** apesar do nome, é observador de performance do servidor; não inspeciona tempo de mundo, magia temporal, Arcane Danger ou cooldowns. `PROVIDER-OWNED PERFORMANCE OBSERVABILITY / DO NOT RECAST AS TIME MAGIC`. Nenhuma autoridade de domínio temporal é criada.

## 7. Portable Brazier Relay

**Classes:** `...item.PortableBrazierRelayItem`, `...PortableBrazierRelayData`, mixins `RitualBrazierTileMixin`, `AbstractRitualMixin`, `AbstractRitualInvoker`, `RitualEventQueueMixin`.

**Estado:** `PortableBrazierRelayData` guarda `Optional<GlobalPos> pos`, `Optional<UUID> uuid`, `String ritualName` com `CODEC`/`STREAM_CODEC` (persistente e sincronizado). attachments `relay_uuid`/`association` no brazier (§2.1).

**Elegibilidade (`canRelay(AbstractRitual)` descriptor `(L...AbstractRitual;)Z`):** `instanceof ConjureBiomeRitual` @1–4, `StructureRitual` @8–11, `FeaturePlacementRitual` @15–18 → `false` @21–22; `RitualRegistry.getRitualItemMap().get(registryName)` nulo → `false` @23–44; `Holder.is(RITUAL_BLACKLIST)` @45–69. Filtro fail-closed do provider.

**Loaded-brazier (`getBrazier(Entity, ItemStack)` descriptor `(Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)L...RitualBrazierTile;`):** `pos`/`uuid` vazios → `null` @5–25; `Cached.getLevelByKey(dim)` nulo → erro `invalid_dimension` e remove componente @57–81; **`ServerLevel.isLoaded(pos)` @84–89 → se falso, `null` @92–93 — sem addRegionTicket**. Portanto `NO FORCE LOAD` no caminho auditado. `getBlockEntity` deve ser `RitualBrazierTile` @103–121; `relay_uuid` deve casar @155–183; `canRelay` @196–204; falhas removem attachments e componente e enviam `PacketSyncAssociation`.

**Mesmo ritual, contexto movido:** `RitualBrazierTileMixin.tryTick(AbstractRitual, RitualBrazierTile, Operation<Void>)` intercepta o tick normal; `AbstractRitualMixin` fornece `getWorld()`/`getPos()` do jogador associado; `RitualEventQueueMixin` exclui o brazier físico e reinsere o ritual via mapa de relay; o `inventoryTick` do item invoca `AbstractRitualInvoker.invokeTick()` @391 quando carregado. É o **mesmo objeto** de ritual recontextualizado, não um segundo ritual.

**Cache:** `getRelayedRituals()` atualiza no máximo a cada `LAST_UPDATE + 60` ticks @15–25, varrendo jogadores online e its main inventory; `clearCache()` em server stop.

**Fronteira:** Ars Nouveau detém identidade/Source/efeito de ritual; Ars Controle detém associação, substituição de contexto e supressão de duplo tick. Black Arcana trata o efeito como o mesmo ritual causal, sem Mastery/Danger/proc extra; a substituição de mundo/posição não altera `WorldEffectPolicy` de rituais Black Arcana.

## 8. Remote

**Classes:** `...item.RemoteItem`, `...RemoteItem$RemoteData`, `...LockModeSlot`, `...SelectionModeSlot`, packets `PacketClearRemote`, `PacketSetRemoteLockMode`, `PacketSetRemoteSelectionMode`.

**Estado (`RemoteData`):** `Optional<GlobalPos> block`, `Optional<UUID> entity`, `boolean lockedFirst`, `boolean multiple`, `Optional<GlobalPos> firstCorner`, `Component targetName`, com `CODEC`/`STREAM_CODEC`. `empty()` @52–64: `Optional.empty`, `Optional.empty`, `iconst_1` (lockedFirst=**true**), `iconst_0` (multiple=**false**), `Optional.empty`, `Component.empty`. `cleared()` @221 remove block/entity/firstCorner preservando modos; `withLockingMode`/`withSelectionMode` substituem apenas o enum.

**Configuração:** empty + shift-click store; `useOn` descriptor `(Lnet/minecraft/world/item/context/UseOnContext;)Lnet/minecraft/world/InteractionResult;`: `BlockEvent.BreakEvent` @69–79 (falha se veto); dimensão via `Cached.getLevelByKey`. `interactLivingEntity` @671+. Modo múltiplo itera `BlockPos.betweenClosed(first, second)` @381, @667, @982, @1268. **Não há checagem explícita de volume/range** nesses paths — tamanho de seleção múltipla é `NÃO LIMITADO NO CAMINHO AUDITADO / QA DE SEGURANÇA EM RUNTIME REQUIRED`. Black Arcana não deve copiar esse mecanismo.

**Autoridade de packet:** `ACNetworking` registra três packets client→server. Cada handler obtém `ServerPlayer.getMainHandItem()` e só muta se `ItemStack.getItem() instanceof/==` o Remote (`ACRegistry$Items.REMOTE`); clear não carrega coordenadas; mode packets carregam só enums. Nenhum packet autoriza coordenadas/entidades arbitrárias.

**Highlight:** `inventoryTick` descriptor `(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/Entity;IZ)V`: somente servidor e `getGameTime() % 5L == 0` @23–33; resolve alvo e envia `HighlightAreaPacket(lista, 10)` via `Networking.sendToPlayerClient` para `IDimensionalHighlighter` @163–202 ou `IWandable` @208–248. É feedback de seleção, não autoridade.

**Fronteira:** Ars Controle detém estado e callbacks wandable; Black Arcana mantém targeting derivado do servidor, nunca importa `GlobalPos`/UUID do Remote como alvo válido, nunca duplica callbacks/transferências e nunca copia a iteração de seleção múltipla.

## 9. Fechamento do recorte e pendências

- ✅ **Recorte `systems/` fechado 6/6** com contratos estáticos SHA-exatos: cada ficha aponta a este dossiê e aos dumps com classe/método/descriptor/offsets.
- ⛔ `mutating_hook=NOT_VERIFIED` para os seis; nenhum hook homologado.
- ⚠️ `physical_qa=NOT_TESTED`: liquidação real de Source no prism, persistência pós-restart, force-load efetivo do Linkage, shapes de moldura 2–22, blacklists após datapack reload, unlink/logout/death do relay, seleção múltipla extrema e presença de CC na instância permanecem pendentes.
- `perk_certification=NOT_CERTIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION` (fail-closed), `provider_universe_closed=false`. O recorte observado **não encerra** o universo do provider.
- Autoauditoria: segunda leitura própria das afirmações materiais contra bytecode/JSON no mesmo SHA-1; não é revisão independente. Clean-room: nenhum código/asset proprietário foi copiado; somente documentação própria e evidência mínima permitida.
