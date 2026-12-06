# Horn Merchant — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classes/recursos: `HornMerchantEntity`, `HornMerchantSpawner`, `ModGameRules`, `ModCommonSetup`, `HornMerchantModel`/`Renderer`, `assets/acolyte/geo/entity/horn_merchant.geo.json`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Registry **`acolyte:horn_merchant`**, `HornMerchantEntity extends AbstractVillager implements GeoEntity`; categoria CREATURE, dimensão 0,6 × 1,95, tracking range configurado 64. `ModEntityRegistry.<clinit>` PCs 107–120 e `lambda$static$6` PCs 0–36 provam ID/tipo/dimensões/tracking. Não é `IMagicEntity`, não registra spell nem objetivo de cast: **+0 spells Acolyte**. Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`; conflito ARR/MIT registrado sem inferir licença de redistribuição. Nenhum código, disassembly ou asset é reproduzido aqui.

## 2. Ativação, causalidade e condições

`prepareAttributes` PCs 0–30: vida máxima 20, movement speed 0,5, follow range 48. `registerGoals` PCs 0–304: Float prioridade 0; TradeWithPlayer, LookAtTradingPlayer, Panic (speed 0,5) e AvoidEntity prioridade 1 — evita Zombie/Vindicator/Vex à distância 8, Evoker/Illusioner 12, Pillager 15, Zoglin 10, com speeds de fuga 0,5/0,5; WaterAvoidingRandomStroll speed 0,35 prioridade 3; LookAtPlayer alcance 8 prioridade 4; RandomLookAround prioridade 5. Não há alvo de ataque nem provider de spell pool local. A regra global `ModCommonSetup.onLivingChangeTarget` PCs 0–35 impede AbstractVillager de tomar HumanEntity como alvo; não é imunidade universal a dano.

`mobInteract(Player,Hand)` PCs 0–53 abre negociação somente no servidor, vivo, sem trading player atual e não-baby; define o jogador, abre UI com nível 1 e retorna SUCCESS; caso contrário PASS. Não há vínculo owner/recruit, pagamento de entrada ou cooldown local de interação.

Spawn ativo: `ModCommonSetup.onLevelTick(LevelTickEvent.Post)` PCs 0–53 chama um spawner estático somente em ServerLevel OVERWORLD — primeiro cria `HornMerchantSpawner`, depois `tick(level,true,true)`; o tick não usa os dois booleanos recebidos. `tickDelay` inicial 24000 chamadas; a cada vencimento reinicia para 24000 + `nextInt(12000)`, logo 24000–35999 ticks. Exige gamerule `allowHornMerchantSpawning` (`ALLOW_HORN_MERCHANT_SPAWNING`, default registrado true, categoria SPAWNING; `ModGameRules.<clinit>` PCs 30–42): no sorteio `nextInt(100)` aceita 0…15 inclusive, chance **16%**. Sem jogador aleatório retorna 0. Um único candidato por tentativa: offsets X e Z independentes de magnitude 24…39 com sinal por boolean, altura `MOTION_BLOCKING_NO_LEAVES`, dentro do world border e em ar; sem retry nem busca radial (distância horizontal aproximada 33,94…55,15 blocos). Spawn via `EntityType.spawn(..., EVENT)`; se criado, `setDespawnDelay(48000)` e retorna 1.

## 3. Efeitos primários e secundários

A superfície é econômica e de spawn, não mágica. `updateTrades()` PCs 0–421 acrescenta ofertas à lista recebida de `getOffers()`, sem limpá-la no início; o ciclo de inicialização é herdado de AbstractVillager e chamá-lo manualmente pode acrescentar ofertas, não sendo refresh idempotente. São **8 ou 9 solicitações de oferta**, antes de remover nulls — não 8/9 produtos garantidos. Scroll pode retornar null via `SpellRegistry.none`, curio por loot vazio/lado cliente; as fábricas selecionadas não são repetidas para preencher vaga perdida. O filtro final é `Objects.isNull` (bootstrap #1). Os quatro shuffles usam `Collections.shuffle(List)` **sem RandomSource**: a geração inteira não é reprodutível apenas pela seed da entidade; escolhas internas e scroll chance usam `entity.random`. Produtos de scroll/curio/ink/foco/poção são Iron's-owned; preço e persistência efetivos no host montado permanecem `NOT_TESTED`.

`notifyTrade(MerchantOffer)` PCs 0–46 incrementa usos, ajusta `ambientSoundTime` e chama `rewardTradeXp` (override local vazio). Se há trading player, chama `ExperienceOrb.award` na posição do jogador com **`offer.getXp()`**; os XP das fichas de fábrica são entregues por esse caminho, sem segunda recompensa. `getVillagerXp()` retorna 0 e `showProgressBar()` false: sem level-up de villager. `notifyTradeUpdated` é vazio; `getBreedOffspring` retorna null. Não há override/provider de timer de restock/refresh nesta classe nem nas fábricas; não supor renovação diária, recarga ao reabrir UI ou reposição ao esgotar.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Atributos | `prepareAttributes` PCs 0–30: MAX_HEALTH 20, MOVEMENT_SPEED 0,5, FOLLOW_RANGE 48. |
| Ofertas | 2 materiais comuns de 20 (shuffle sem reposição); 1 foco de 7 uniformes; 1 poção/elixir de 2 (elixir false/false); 1 tinta uncommon/rare; 1 scroll quality [0;0,25]; 70% de 1 scroll adicional quality [0,3;0,8]; 1 de curio/arma/runa/tinta alta (1/4); 1 Dark Horn de minério/upgrade orb (1/2). |
| Limpeza | filtro `Objects.isNull` (bootstrap #1); `Collections.shuffle(List)` sem RandomSource em quatro listas. |
| Interação | `mobInteract` PCs 0–53; `notifyTrade` PCs 0–46; XP via `offer.getXp()`; sem level-up. |
| Spawn | `tickDelay` 24000 → 24000–35999; gamerule default true; chance 16% (`nextInt(100)` 0…15); offsets 24…39 por eixo; `setDespawnDelay(48000)`; um candidato por tentativa. |
| Despawn | merchant inicia `despawnDelay=0`; `aiStep` PCs 0–18 só decrementa no servidor quando positivo e descarta ao atingir 0, sem pausa por trading player; `maybeDespawn` PCs 0–25. `addAdditionalSaveData` PCs 0–16 / `readAdditionalSaveData` PCs 0–28 gravam/restauram inteiro `DespawnDelay`. Spawn por ovo/comando não passa pelo setter do spawner. |
| Apresentação | model/texture/animation `assets/acolyte/geo/entity/horn_merchant.geo.json`, `assets/acolyte/textures/entity/horn_merchant.png`, `assets/acolyte/animations/horn_merchant.animation.json`; controller movement transição 5 alterna idle/walk; rotação de cabeça interpolada no modelo. Não estabelece fase de combate nem evento de cast. |

Todos os valores são construídos no bytecode ou gravados nos recursos; não são preço efetivo, garantia de spawn ou frequência observada em jogo.

## 5. Grafo técnico e consumidores

Cadeia: `ModCommonSetup.onLevelTick` → `HornMerchantSpawner.tick` → `spawnMerchantNearPlayer` → `EntityType.spawn(EVENT)` → `setDespawnDelay(48000)` → `aiStep`/`maybeDespawn`. Cadeia econômica: `updateTrades` → fábricas de [economy](../economy/INDEX.md) → `notifyTrade` → `ExperienceOrb.award(offer.getXp())`. Consumidor de UI/inventário é vanilla/NeoForge; produtos são Iron's. Sem consumidor Black Arcana na `main`; `ModUtils` contém spawn rules/biome/animation helpers, **nenhum helper de preço/trade/restock**, não sendo intermediário obrigatório desta economia.

## 6. Autoria, estado e persistência

Acolyte detém entidade, AI, geração/preço e despawn; Minecraft/NeoForge detém merchant/inventário/loot-context; Iron's detém os produtos e todas as magias. A lista de ofertas/save do merchant é delegada à superclass. O timer do spawner não tem save próprio no provider; a regra de vida do merchant (`DespawnDelay`) acompanha a entidade salva. Não há owner UUID, timestamp de refresh de trade nem savedata própria local.

## 7. Interoperabilidade e design de perks

| Eixo | Limite observável |
|---|---|
| Efeitos | Superfície econômica/de spawn; produtos de spell pertencem ao Iron's. |
| Mana / custos | Preços e xp vêm das fábricas de economy; nenhum débito de mana local. |
| Cooldown / duração | 24000–35999 ticks de spawn e 48000 ticks de despawn são do spawner/entidade; sem restock. |
| Dano / cura | Sem combate próprio; `onLivingChangeTarget` só impede alvo HumanEntity, não imunidade a dano. |
| Alvo / equipes | AI de villager; nenhum target de ataque local. |
| Ritual | N/A: nenhum registro, altar, custo ou callback de ritual. |
| Perks | Assinaturas (`updateTrades`, `notifyTrade`, spawner) são candidatos de observação `NOT_VERIFIED`, não hooks homologados. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Recursos citados nesta ficha e presentes no JAR SHA-exato: `assets/acolyte/geo/entity/horn_merchant.geo.json`, `assets/acolyte/textures/entity/horn_merchant.png` e `assets/acolyte/animations/horn_merchant.animation.json`, com hashes no [dossiê §6](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md). Evidência reproduzível: `prepareAttributes` PC 0–30; `registerGoals` 0–304; `updateTrades` 0–421 e bootstrap #1 → `Objects.isNull`; `mobInteract` 0–53; `notifyTrade` 0–46; `rewardTradeXp`/`notifyTradeUpdated` PC 0; `getVillagerXp`/`showProgressBar` 0–1; `getBreedOffspring` 0–1; `setDespawnDelay` 0–5; `aiStep` 0–18; `maybeDespawn` 0–25; save/load 0–16/0–28; `HornMerchantSpawner.<init>` 0–11, `tick` 0–74, `spawnMerchantNearPlayer` 0–165; model três métodos de resource 0–5 e `setCustomAnimations` 0–90; renderer `<init>` 0–12. Auditoria: 59 checagens SHA-exatas, 51 recursos, 0 falhas.

`NOT_TESTED`: hash instalado, boot dedicado, gamerule efetiva, RNG/pool de host e datapacks, geração sem produto, débito/entrega/XP exatamente uma vez, usos/repouso/reabertura, save/reload, descarte durante trade, dimension travel, dois jogadores e proteção. Relog não certifica restock nem nova posse.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | ID, classe, tipo e assets no JAR SHA-exato; não é `IMagicEntity`. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Goals, ofertas, interação, spawn e despawn lidos em bytecode; sem cast. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Atributos, pesos de oferta, 16%, 24–39, 24000–35999, 48000 em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Sem spell/alvo de ataque; timers de spawn/despawn não são cooldown de magia. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | Preços/XP das fábricas de economy; nenhuma moeda de mana/Mastery. | Esta ficha, §3 e §7 |
| Integração e autoridade | Acolyte (entidade/economia) → vanilla/NeoForge (UI/inventário) → Iron's (produtos). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e assets SHA-exatos; runtime, restock e QA físico pendentes. | [dossiê](../EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) §5–6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
