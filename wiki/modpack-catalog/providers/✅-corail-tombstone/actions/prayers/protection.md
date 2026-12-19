# Protection

## Identidade

| Campo | Valor |
|---|---|
| **Provider** | Corail Tombstone |
| **Mod ID** | `tombstone` |
| **Versão do mod** | 9.5.6 (NeoForge 1.21.1) |
| **Artefato físico** | `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **SHA-1 do artefato** | `D830D16CAA20B0D23A44ED6B1D339BC22AFC2460` |
| **SHA-256 do artefato** | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **Tamanho do artefato** | 2,520,705 bytes |
| **Item/Registro** | `tombstone:ankh_of_prayer` (Ankh of Prayer) |
| **Classe principal** | `ovh.corail.tombstone.item.ItemAnkhOfPrayer` |
| **SHA-256 da classe** | `CA5BF886B2408AFA80800A351B074E0039AB88CFC96904F9EC7D589A790DC8D2` |
| **Método de efeito** | `PrayerHelper.protection(ServerPlayer, LivingEntity, int)` |
| **Chave de tradução (bonus)** | `bonus.tombstone.pray_of_protection` (implícito via `MESSAGE_PRAY_OF_PROTECTION_SUCCESS`) |
| **Categoria** | Prayer (oração aprimorada via Ankh of Prayer) |
| **CastingType** | `PRAY` |

---

## Ativação

| Aspecto | Detalhe | Evidência |
|---|---|---|
| **Gatilho** | Uso do item `ankh_of_prayer` (clique direito segurar) em entidade viva válida (Main Hand) | `ItemAnkhOfPrayer.interactLivingEntity` (bytecode 0–60) |
| **Pré-condições** | Jogador válido; item na mão principal; sem cooldown global do item; sem cooldown `NEXT_PRAY`; alvo sem efeito `prayer` ativo | Bytecode `interactLivingEntity` linhas 0–58 |
| **Alinhamento mínimo** | > 0 (alinhamento positivo, ≥ 1) | `doEffects` sequência: `protection` é a primeira oração para alignment > 0. `PrayerHelper.protection` linha 0–1: `iload_2; ifle 85` → retorna false se alignment ≤ 0 |
| **Tipo de alvo elegível** | Entidades com capability `ProtectedEntityHandler` que NÃO tenham proteção ativa | `protection` linhas 4–15: `hasCapability` + `isActive` → retorna false se já ativo |
| **Mundo** | Não-PEACEFUL (verificado nas orações anteriores) | `undead`/`zombify` verificam PEACEFUL; protection assume contexto já validado |
| **Canalização** | `use()` dura 100 ticks (`getUseDuration` retorna 100); `startUsingItem` chamado no `handleInteractEntity` | `getUseDuration` retorna `bipush 100`; `handleInteractEntity` linha 52–58 |
| **Efeito `prayer`** | Aplicado no alvo por 200 ticks (10 segundos) via `EffectHelper.addEffect` | `handleInteractEntity` linhas 98–112 |
| **Cooldown pós-uso** | `CooldownHandler.setMaxCooldown(player, NEXT_PRAY)` — duração configurável via `SharedConfigTombstone.decorative_grave.prayerCooldown` (padrão 120s × 120 = 14400 ticks = 12 min) | `doEffects` linhas 180–187; `onGrave` lambda `$2` lê `prayerCooldown * 120` |
| **Consumo de uso** | `USE_COUNT` DataComponent: inicial 40, decrementa 1 por uso bem-sucedido | Construtor: `component(USE_COUNT, 40)`; `onConsumeItem` decrementa |
| **Mensagem de feedback** | `LangKey.MESSAGE_PRAY_OF_PROTECTION_SUCCESS` enviada via `sendSpecialMessage` com nome do alvo | `PrayerHelper.protection` linhas 58–73: array com `target.getName()` |
| **Advancement/Trigger** | `ModTriggers.pray_of_protection` (CountableStatTrigger) disparado no player | `PrayerHelper.protection` linhas 76–80 |

---

## Condições

| Condição | Expressão / Regra | Fonte |
|---|---|---|
| **Alvo válido** | `EntityHelper.isValidPlayer(player) && player.getMainHandItem().is(this) && EntityHelper.noGlobalItemCooldown(player, this) && !CooldownHandler.hasCooldown(player, NEXT_PRAY) && target != null && !target.hasEffect(ModEffects.prayer)` | `interactLivingEntity` bytecode 0–58 |
| **Alinhamento do jogador** | `alignment > 0` (positivo, ≥ 1) | `PrayerHelper.protection` linha 0–1: `ifle 85` |
| **Capability ProtectedEntityHandler** | `ProtectedEntityHandler.hasCapability(target) == true` | `protection` linha 4–8: `if_eq 85` |
| **Proteção não ativa** | `ProtectedEntityHandler.isActive(target) == false` | `protection` linha 11–15: `if_ne 85` |
| **Efeito prayer no alvo** | Alvo NÃO pode ter efeito `ModEffects.prayer` ativo | `interactLivingEntity` linha 51–58 |
| **Cooldown global** | `!EntityHelper.hasGlobalItemCooldown(player, item)` | `interactLivingEntity` linha 26–31 |

---

## Efeitos

| Efeito | Descrição | Detalhes técnicos |
|---|---|---|
| **Aplicar proteção** | `ProtectedEntityHandler.apply(target, true)` — ativa proteção na entidade | `protection` linha 18–20 |
| **Sincronizar capability (se player)** | Se alvo é `ServerPlayer`, chama `EntityHelper.syncProtectedPlayerCapability(player)` | `protection` linhas 23–30: `instanceof ServerPlayer → syncProtectedPlayerCapability` |
| **Recompensa de conhecimento** | `TBPlayerCapabilityHandler.rewardKnowledge(player, 3)` — concede 3 pontos de conhecimento | `protection` linhas 34–38: `iconst_3; rewardKnowledge` |
| **Recompensa de alinhamento** | `TBPlayerCapabilityHandler.rewardAlignment(player, ConfigTombstone.alignment.pointsPrayOfProtection)` — pontos configuráveis | `protection` linhas 39–57: lê `ConfigTombstone.alignment.pointsPrayOfProtection.get()` |
| **Efeito de status `prayer`** | Aplica `ModEffects.prayer` por 200 ticks (10s) no alvo | `handleInteractEntity` linhas 98–112 |
| **Partículas** | `CastingType.PRAY` via `ProxyHelper.produceParticleCasting` | `produceParticleCasting` bytecode 0–13 |
| **Mensagem** | `MESSAGE_PRAY_OF_PROTECTION_SUCCESS` com nome do alvo | `protection` linhas 58–73 |
| **Trigger** | `ModTriggers.pray_of_protection.trigger(player)` | `protection` linhas 76–80 |

---

## Parâmetros / Fórmulas

| Parâmetro | Valor / Fórmula | Fonte / Config |
|---|---|---|
| **Duração do efeito prayer** | 200 ticks (10 segundos) | Constante `sipush 200` em `handleInteractEntity` |
| **Duração do uso (canalização)** | 100 ticks (5 segundos) | `getUseDuration` retorna `bipush 100` |
| **Cooldown global do item** | 10 ticks (fixo) | `EntityHelper.setGlobalItemCooldown(player, item, 10)` |
| **Cooldown NEXT_PRAY** | `SharedConfigTombstone.decorative_grave.prayerCooldown` × 120 ticks (padrão: 120 × 120 = 14400 ticks = 12 min) | `onGrave` lambda `$2`: `prayerCooldown.get() * 120` |
| **Alinhamento mínimo** | > 0 (inteiro, ≥ 1) | `PrayerHelper.protection` linha 1: `ifle 85` |
| **Conhecimento concedido** | 3 pontos fixos | `rewardKnowledge(player, 3)` |
| **Alinhamento concedido** | `ConfigTombstone.alignment.pointsPrayOfProtection.get()` (int configurável) | `ConfigTombstone.alignment.pointsPrayOfProtection` (ModConfigSpec$ConfigValue<Integer>) |
| **USE_COUNT inicial** | 40 usos | Construtor: `component(USE_COUNT, 40)` |
| **Decremento de uso** | -1 por uso bem-sucedido (retorna stack se ≥ 2) | `onConsumeItem` linhas 19–35 |
| **AttributeModifier (interaction range)** | +10.0 `ENTITY_INTERACTION_RANGE` (MAINHAND) | Construtor linhas 26–61 |

---

## Alvo (Targeting)

| Aspecto | Regra |
|---|---|
| **Seletor** | Entidade viva (`LivingEntity`) clicada com botão direito (interact) enquanto segura Ankh of Prayer na mão principal |
| **Filtros** | 1. Jogador válido (`EntityHelper.isValidPlayer`) 2. Item na main hand 3. Sem cooldown global do item 4. Sem cooldown `NEXT_PRAY` 5. Alvo sem efeito `prayer` 6. Alinhamento jogador > 0 7. `ProtectedEntityHandler.hasCapability(target) == true` 8. `ProtectedEntityHandler.isActive(target) == false` |
| **Área/Alcance** | Alcance de interação estendido: +10 blocos via `ENTITY_INTERACTION_RANGE` attribute modifier (MAINHAND) |
| **Projétil** | Não — interação direta (melee/interact) |
| **Entidades afetadas** | Apenas o alvo clicado (single target) |
| **Auto-target** | Não — requer interação explícita do jogador |

---

## Custos

| Recurso | Custo | Mecanismo |
|---|---|---|
| **USE_COUNT (durabilidade lógica)** | 1 por ativação bem-sucedida (de 40 inicial) | `ModDataComponents.USE_COUNT` decrementado em `onConsumeItem` |
| **Cooldown global (item)** | 10 ticks (0.5s) | `EntityHelper.setGlobalItemCooldown(player, item, 10)` |
| **Cooldown NEXT_PRAY (prayer)** | Configurável: `prayerCooldown` × 120 ticks (padrão ~12 min) | `CooldownHandler.setMaxCooldown(player, NEXT_PRAY)` |
| **Alinhamento** | Requer alinhamento > 0 (não consome, apenas gate) | `TBPlayerCapabilityHandler.getAlignmentLevel` |
| **Mana/energia** | Não se aplica | N/A |
| **Durabilidade vanilla** | Item não é encantável, não usa durabilidade vanilla | `isEnchantable=false`, `getEnchantmentValue=0`, `isBarVisible` usa USE_COUNT |

---

## Integração

| Ponto | Detalhe |
|---|---|
| **Configuração** | `SharedConfigTombstone.decorative_grave.prayerCooldown` (int, padrão 120s) — cooldown `NEXT_PRAY`; `ConfigTombstone.alignment.pointsPrayOfProtection` (int) — pontos de alinhamento concedidos |
| **Capabilities** | `TBPlayerCapabilityHandler` (knowledge, alignment rewards); `ProtectedEntityHandler` (hasCapability, isActive, apply, syncProtectedPlayerCapability) |
| **DataComponents** | `ModDataComponents.USE_COUNT` (int, default 40); `ModDataComponents.IS_LOOT_NO_SYNC` |
| **Effects** | `ModEffects.prayer` (Holder<MobEffect>, 200 ticks) |
| **Triggers/Advancements** | `ModTriggers.pray_of_protection` (CountableStatTrigger) |
| **Perks** | `ModPerks.priest` (nível afeta chance de reduzir cooldown: `RANDOM.nextInt(100) < level * 5` em `doEffects` linhas 165–177) |
| **Network** | `CMessagePrayer` (entityId, playerUUID, prayType, duration) via `PacketHandler.sendToAllTrackingPlayersAndSelf`; `syncProtectedPlayerCapability` para ServerPlayer alvo |
| **Commands** | Nenhum comando direto |
| **Tags** | `ModTags.Blocks.decorative_graves` (para `onGrave`) |
| **Helpers** | `EntityHelper` (validPlayer, noGlobalItemCooldown, hasGlobalItemCooldown, setGlobalItemCooldown, getPerkLevelWithBonus, syncProtectedPlayerCapability); `ProtectedEntityHandler`; `TBPlayerCapabilityHandler`; `EffectHelper`; `PrayerHelper` (protection); `CooldownHandler`; `LangKey`; `ProxyHelper`; `TimeHelper`; `ConfigTombstone` |

---

## Validação

| Item | Comando / Evidência |
|---|---|
| **Artefato físico** | `Get-FileHash tombstone-neoforge-1.21.1-9.5.6.jar -Algorithm SHA256` → `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **Classe ItemAnkhOfPrayer** | `certutil -hashfile ovh/corail/tombstone/item/ItemAnkhOfPrayer.class SHA256` → `CA5BF886B2408AFA80800A351B074E0039AB88CFC96904F9EC7D589A790DC8D2` |
| **Classe PrayerHelper** | `certutil -hashfile ovh/corail/tombstone/helper/PrayerHelper.class SHA256` → `FF8BF88765E6D92A64EA9E06B981FFAF548507968902D913DE5306C414AF0303` |
| **Bytecode interactLivingEntity** | `javap -p -c ovh.corail.tombstone.item.ItemAnkhOfPrayer` → linhas 0–359 |
| **Bytecode doEffects** | `javap -p -c ovh.corail.tombstone.item.ItemAnkhOfPrayer` → linhas 0–192 (sequência de orações) |
| **Bytecode PrayerHelper.protection** | `javap -p -c ovh.corail.tombstone.helper.PrayerHelper` → linhas 0–86 (condição alignment > 0, ProtectedEntityHandler, rewardKnowledge, rewardAlignment, trigger) |
| **Config prayerCooldown** | `SharedConfigTombstone.decorative_grave.prayerCooldown` lido em `onGrave` lambda `$2` |
| **Config pointsPrayOfProtection** | `ConfigTombstone.alignment.pointsPrayOfProtection` lido em `protection` linhas 39–57 |
| **Registro do item** | `ModItems.ANKH_OF_PRAYER` → `tombstone:ankh_of_prayer` |
| **CastingType** | `CastingType.PRAY` retornado em `produceParticleCasting` |
| **Efeito prayer** | `ModEffects.prayer` (Holder) aplicado por 200 ticks via `EffectHelper.addEffect` |

---

## Status de Certificação

- **Nível**: 2 (Contrato técnico estático — identidade, ativação, condições, efeitos, parâmetros, targeting, custos, integração, validação SHA-exata)
- **Evidência**: `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY` — JAR físico verificado, bytecode inspecionado via `javap -p -c`, hashes de classe e artefato registrados
- **Escopo**: `STATIC_TECHNICAL_CATALOG_ONLY` — sem hooks mutadores, sem QA físico, `NO_MUTATION` / fail-closed
- **Mutating hook**: `NOT_VERIFIED`
- **Physical QA**: `NOT_TESTED`
- **Ficha**: `wiki/modpack-catalog/providers/✅-corail-tombstone/actions/prayers/protection.md`
- **Provider INDEX**: `wiki/modpack-catalog/providers/✅-corail-tombstone/INDEX.md`
- **Subpasta INDEX**: `wiki/modpack-catalog/providers/✅-corail-tombstone/actions/prayers/INDEX.md`
- **Manifesto de perks**: `wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json` (entrada a ser adicionada após batch)