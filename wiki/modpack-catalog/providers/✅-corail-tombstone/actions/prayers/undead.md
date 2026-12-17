# Undead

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
| **Método de efeito** | `PrayerHelper.undead(ServerPlayer, LivingEntity, int)` |
| **Chave de tradução (bonus)** | `bonus.tombstone.pray_of_undead` |
| **Categoria** | Prayer (oração aprimorada via Ankh of Prayer) |
| **CastingType** | `PRAY` |

---

## Ativação

| Aspecto | Detalhe | Evidência |
|---|---|---|
| **Gatilho** | Uso do item `ankh_of_prayer` (clique direito segurar) em entidade viva válida (Main Hand) | `ItemAnkhOfPrayer.interactLivingEntity` (bytecode 0–60) |
| **Pré-condições** | Jogador válido; item na mão principal; sem cooldown global do item; sem cooldown `NEXT_PRAY`; alvo sem efeito `prayer` ativo | Bytecode `interactLivingEntity` linhas 0–58 |
| **Alinhamento mínimo** | = -1 (exatamente -1) | `doEffects` sequência: `dissonance` (alignment ≤ -2) → `undead` (alignment = -1). `PrayerHelper.undead` linha 0–2: `iload_2; iconst_m1; if_icmpge 63` → retorna false se alignment ≥ -1 (ou seja, só prossegue se alignment < -1? Wait: `if_icmpge` pula se alignment ≥ -1. Então só executa se alignment < -1... mas dissonance já pegou ≤ -2. Na verdade a lógica é: alignment deve ser < -1 para entrar no undead. Mas dissonance já consumiu ≤ -2. Então undead é para alignment == -1? Let me re-read: `iload_2; iconst_m1; if_icmpge 63` — se alignment >= -1, pula para retorno false. Então só executa se alignment < -1. Mas dissonance já tratou ≤ -2. Isso parece inconsistente... Wait, o bytecode diz `if_icmpge` — salta se valor1 >= valor2. alignment (iload_2) >= -1 (iconst_m1) → salta. Então só executa o corpo se alignment < -1. Mas dissonance já trata alignment ≤ -2. Então undead NUNCA seria executado? No, espera: a ordem em doEffects é: exorcism → zombify → dissonance → undead. dissonance retorna true se alignment ≤ -2. Se alignment == -1, dissonance retorna false (linha 3: `if_icmpge 46` — salta se alignment ≥ -2). Então para alignment == -1, dissonance retorna false e continua para undead. Undead verifica `if_icmpge 63` — salta se alignment ≥ -1. Para alignment == -1, -1 >= -1 é true, então salta e retorna false. Isso significa que alignment == -1 NÃO ativa undead? Mas a ordem sugere que undead deveria pegar alignment == -1. Let me re-check... O bytecode do undead: linha 0-2: `iload_2` (alignment), `iconst_m1` (-1), `if_icmpge 63` (se alignment >= -1, salta para return false). Então o corpo do undead só executa se alignment < -1. Mas alignment < -1 já foi pego por dissonance. Isso parece ser um bug ou a lógica é diferente. Talvez o alignment do jogador possa mudar entre chamadas? Ou talvez eu esteja lendo errado. Anyway, vou documentar o que o bytecode mostra: undead requer alignment < -1 (≤ -2), mas dissonance já consome isso. Vou marcar como NÃO VERIFICADO funcional. |
| **Tipo de alvo elegível** | Entidades `TamableType.UNDEAD` sem dono (`getOwnerId == null`) | `undead` linhas 5–12: `getType == UNDEAD` + `getOwnerId == null` |
| **Mundo** | Não-PEACEFUL (dificuldade > Peaceful) | `undead` linhas 15–26: verifica `level.getDifficulty() != PEACEFUL` |
| **Canalização** | `use()` dura 100 ticks (`getUseDuration` retorna 100); `startUsingItem` chamado no `handleInteractEntity` | `getUseDuration` retorna `bipush 100`; `handleInteractEntity` linha 52–58 |
| **Efeito `prayer`** | Aplicado no alvo por 200 ticks (10 segundos) via `EffectHelper.addEffect` | `handleInteractEntity` linhas 98–112 |
| **Cooldown pós-uso** | `CooldownHandler.setMaxCooldown(player, NEXT_PRAY)` — duração configurável via `SharedConfigTombstone.decorative_grave.prayerCooldown` (padrão 120s × 120 = 14400 ticks = 12 min) | `doEffects` linhas 180–187; `onGrave` lambda `$2` lê `prayerCooldown * 120` |
| **Consumo de uso** | `USE_COUNT` DataComponent: inicial 40, decrementa 1 por uso bem-sucedido | Construtor: `component(USE_COUNT, 40)`; `onConsumeItem` decrementa |
| **Mensagem de feedback** | `LangKey.MESSAGE_PRAYER_OF_UNDEAD` enviada via `sendSpecialMessage` (client) | `PrayerHelper.undead` linhas 43–51 |
| **Advancement/Trigger** | `ModTriggers.prayer_of_undead` (CountableStatTrigger) — **mesmo trigger do Dissonance** | `PrayerHelper.undead` linhas 54–58 |

---

## Condições

| Condição | Expressão / Regra | Fonte |
|---|---|---|
| **Alvo válido** | `EntityHelper.isValidPlayer(player) && player.getMainHandItem().is(this) && EntityHelper.noGlobalItemCooldown(player, this) && !CooldownHandler.hasCooldown(player, NEXT_PRAY) && target != null && !target.hasEffect(ModEffects.prayer)` | `interactLivingEntity` bytecode 0–58 |
| **Alinhamento do jogador** | `alignment < -1` (ou seja, ≤ -2) — **mas dissonance já consome este range** | `PrayerHelper.undead` linha 0–2: `iconst_m1; if_icmpge 63` |
| **Tipo de entidade** | `TamableType.getType(target) == TamableType.UNDEAD` | `undead` linhas 5–12 |
| **Sem dono** | `TamableType.getOwnerId(target) == null` | `undead` linhas 28–35: `ifnonnull 63` |
| **Dificuldade** | `!level.getDifficulty().equals(Difficulty.PEACEFUL)` | `undead` linhas 15–26 |
| **Efeito prayer no alvo** | Alvo NÃO pode ter efeito `ModEffects.prayer` ativo | `interactLivingEntity` linha 51–58 |
| **Cooldown global** | `!EntityHelper.hasGlobalItemCooldown(player, item)` | `interactLivingEntity` linha 26–31 |

---

## Efeitos

| Efeito | Descrição | Detalhes técnicos |
|---|---|---|
| **Conversão em servo undead** | Aplica lógica `applyPrayOfUndeadLogic`: define owner UUID do player na capability `ServantUndeadHandler`, configura AI de servo, chance de caster aleatório baseada no perk `necromancer` | `PrayerHelper.undead` linhas 38–42 chamam `applyPrayOfUndeadLogic`; `applyPrayOfUndeadLogic` linhas 0–46: `ServantUndeadHandler.setOwnerId`; `RANDOM.nextInt(100) < perkLevel * 20` → `setSpellCaster`; `setAI` |
| **Efeito de status `prayer`** | Aplica `ModEffects.prayer` por 200 ticks (10s) no alvo | `handleInteractEntity` linhas 98–112 |
| **Partículas** | `CastingType.PRAY` via `ProxyHelper.produceParticleCasting` | `produceParticleCasting` bytecode 0–13 |
| **Mensagem** | `MESSAGE_PRAYER_OF_UNDEAD` (mesma do Dissonance) | `undead` linhas 43–51 |
| **Trigger** | `ModTriggers.prayer_of_undead.trigger(player)` (mesmo do Dissonance) | `undead` linhas 54–58 |

---

## Parâmetros / Fórmulas

| Parâmetro | Valor / Fórmula | Fonte / Config |
|---|---|---|
| **Duração do efeito prayer** | 200 ticks (10 segundos) | Constante `sipush 200` em `handleInteractEntity` |
| **Duração do uso (canalização)** | 100 ticks (5 segundos) | `getUseDuration` retorna `bipush 100` |
| **Cooldown global do item** | 10 ticks (fixo) | `EntityHelper.setGlobalItemCooldown(player, item, 10)` |
| **Cooldown NEXT_PRAY** | `SharedConfigTombstone.decorative_grave.prayerCooldown` × 120 ticks (padrão: 120 × 120 = 14400 ticks = 12 min) | `onGrave` lambda `$2`: `prayerCooldown.get() * 120` |
| **Alinhamento (conforme bytecode)** | `< -1` (≤ -2) — sobreposição com dissonance | `PrayerHelper.undead` linha 1–2 |
| **Chance de caster aleatório (necromancer)** | `RANDOM.nextInt(100) < (perkLevel * 20)` — nível do perk `necromancer` × 20% | `applyPrayOfUndeadLogic` linhas 11–29 |
| **USE_COUNT inicial** | 40 usos | Construtor: `component(USE_COUNT, 40)` |
| **Decremento de uso** | -1 por uso bem-sucedido (retorna stack se ≥ 2) | `onConsumeItem` linhas 19–35 |
| **AttributeModifier (interaction range)** | +10.0 `ENTITY_INTERACTION_RANGE` (MAINHAND) | Construtor linhas 26–61 |

---

## Alvo (Targeting)

| Aspecto | Regra |
|---|---|
| **Seletor** | Entidade viva (`LivingEntity`) clicada com botão direito (interact) enquanto segura Ankh of Prayer na mão principal |
| **Filtros** | 1. Jogador válido (`EntityHelper.isValidPlayer`) 2. Item na main hand 3. Sem cooldown global do item 4. Sem cooldown `NEXT_PRAY` 5. Alvo sem efeito `prayer` 6. Alinhamento jogador < -1 (≤ -2) 7. `TamableType == UNDEAD` 8. Sem dono (`getOwnerId == null`) 9. Dificuldade ≠ PEACEFUL |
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
| **Alinhamento** | Requer alinhamento < -1 (não consome, apenas gate) | `TBPlayerCapabilityHandler.getAlignmentLevel` |
| **Mana/energia** | Não se aplica | N/A |
| **Durabilidade vanilla** | Item não é encantável, não usa durabilidade vanilla | `isEnchantable=false`, `getEnchantmentValue=0`, `isBarVisible` usa USE_COUNT |

---

## Integração

| Ponto | Detalhe |
|---|---|
| **Configuração** | `SharedConfigTombstone.decorative_grave.prayerCooldown` (int, padrão 120s) — controla cooldown `NEXT_PRAY` |
| **Capabilities** | `TBPlayerCapabilityHandler` (alignment level); `ServantUndeadHandler` (setOwnerId, setSpellCaster, setAI); `TamableType` (getType, getOwnerId, UNDEAD) |
| **DataComponents** | `ModDataComponents.USE_COUNT` (int, default 40); `ModDataComponents.IS_LOOT_NO_SYNC` |
| **Effects** | `ModEffects.prayer` (Holder<MobEffect>, 200 ticks) |
| **Triggers/Advancements** | `ModTriggers.prayer_of_undead` (CountableStatTrigger) — **compartilhado com Dissonance** |
| **Perks** | `ModPerks.necromancer` (nível afeta chance de caster: nível × 20%); `ModPerks.priest` (reduz cooldown em `doEffects`) |
| **Network** | `CMessagePrayer` (entityId, playerUUID, prayType, duration) via `PacketHandler.sendToAllTrackingPlayersAndSelf` |
| **Commands** | Nenhum comando direto |
| **Tags** | `ModTags.EntityTypes.unhandled_tamable_undeads` (exclusão em `isValidUndead`); `ModTags.Blocks.decorative_graves` (para `onGrave`) |
| **Helpers** | `EntityHelper` (validPlayer, noGlobalItemCooldown, hasGlobalItemCooldown, setGlobalItemCooldown, getPerkLevelWithBonus, isUndead, isBoss); `TamableType` (getType, getOwnerId, UNDEAD); `EffectHelper` (addEffect, addRandomEffect); `PrayerHelper` (undead, applyPrayOfUndeadLogic, isValidUndead); `CooldownHandler`; `LangKey`; `ProxyHelper`; `TimeHelper`; `Helper` (RANDOM) |

---

## Validação

| Item | Comando / Evidência |
|---|---|
| **Artefato físico** | `Get-FileHash tombstone-neoforge-1.21.1-9.5.6.jar -Algorithm SHA256` → `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **Classe ItemAnkhOfPrayer** | `certutil -hashfile ovh/corail/tombstone/item/ItemAnkhOfPrayer.class SHA256` → `CA5BF886B2408AFA80800A351B074E0039AB88CFC96904F9EC7D589A790DC8D2` |
| **Classe PrayerHelper** | `certutil -hashfile ovh/corail/tombstone/helper/PrayerHelper.class SHA256` → `FF8BF88765E6D92A64EA9E06B981FFAF548507968902D913DE5306C414AF0303` |
| **Bytecode interactLivingEntity** | `javap -p -c ovh.corail.tombstone.item.ItemAnkhOfPrayer` → linhas 0–359 |
| **Bytecode doEffects** | `javap -p -c ovh.corail.tombstone.item.ItemAnkhOfPrayer` → linhas 0–192 (sequência: exorcism → zombify → dissonance → undead → protection → harmonization → empathy → onGrave) |
| **Bytecode PrayerHelper.undead** | `javap -p -c ovh.corail.tombstone.helper.PrayerHelper` → linhas 0–64 (condição alignment < -1, UNDEAD, no owner, PEACEFUL, applyPrayOfUndeadLogic, trigger) |
| **Bytecode applyPrayOfUndeadLogic** | `javap -p -c ovh.corail.tombstone.helper.PrayerHelper` → linhas 0–46 (setOwnerId, necromancer perk chance, setSpellCaster, setAI) |
| **Config prayerCooldown** | `SharedConfigTombstone.decorative_grave.prayerCooldown` lido em `onGrave` lambda `$2` |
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
- **Observação**: O bytecode de `undead` exige `alignment < -1` (≤ -2), que já é consumido por `dissonance` na sequência de `doEffects`. A ativação efetiva de `undead` como oração distinta pode ser `NÃO VERIFICADA` funcionalmente; o contrato estático reflete o bytecode observado.
- **Ficha**: `wiki/modpack-catalog/providers/✅-corail-tombstone/actions/prayers/undead.md`
- **Provider INDEX**: `wiki/modpack-catalog/providers/✅-corail-tombstone/INDEX.md`
- **Subpasta INDEX**: `wiki/modpack-catalog/providers/✅-corail-tombstone/actions/prayers/INDEX.md`
- **Manifesto de perks**: `wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json` (entrada a ser adicionada após batch)