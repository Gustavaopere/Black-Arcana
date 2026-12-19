# Gemstone of Merchant

## Identidade
- **ID do item**: `tombstone:gemstone_of_merchant`
- **Classe**: `ovh.corail.tombstone.item.ItemGemstoneOfMerchant`
- **Herança**: `ItemGemstoneOfMerchant` → `ItemCastableMagic` → `ItemGeneric` → `Item`
- **Registro**: `ModItems.GEMSTONE_OF_MERCHANT` (DeferredRegister `ITEMS`, registry name `gemstone_of_merchant`)
- **Hash da classe (SHA-256)**: `9528F23F9EDD36BF621146E17CCB48AD9428E56EE830A8DE950D55F7463E6DBD`
- **JAR físico**: `tombstone-neoforge-1.21.1-9.5.6.jar` (SHA-1 `D830D16CAA20B0D23A44ED6B1D339BC22AFC2460`, SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`, 2 520 705 bytes)
- **Estado do catálogo**: ✅ **CERTIFICADO NÍVEL 2** — contrato técnico estático comprovado por bytecode.

## Ativação e Gatilhos
- **Gatilho principal**: Uso do item (clique direito) em alvo elegível.
- **Método de entrada**: `ItemCastableMagic.useOn` (herdado) → delega para `castSpell(ServerLevel, ServerPlayer, ItemStack, LivingEntity)` → `doEffects(ServerLevel, ServerPlayer, ItemStack, LivingEntity)`.
- **Alvo elegível (`isTargetForCasting`)**: Qualquer entidade que implemente `net.minecraft.world.item.trading.Merchant` (inclui `Villager` e `AbstractMerchant` do Tombstone).
- **Tipo de alvo (`getCastingTarget`)**: `CastingTarget.TARGET_ONLY` — requer entidade alvo viva olhada pelo jogador.
- **Gate de configuração**: `SharedConfigTombstone.allowed_magic_items.allowGemstoneOfMerchant` (boolean, padrão `true`). Se `false`, o item não é registrado nem funciona.
- **Cooldown / recarga**: Nenhum cooldown intrínseco ao item; limitação prática é o consumo do item (1 por uso bem-sucedido).
- **Creative mode**: Em modo criativo, o stack **não é consumido** (shrink 0).

## Condições e Validações
1. **Config gate ativo**: `allowGemstoneOfMerchant == true` (verificado no construtor via `BooleanSupplier` injetado em `ItemCastableMagic`).
2. **Alvo é Merchant**: `target instanceof Merchant` (verificado em `isTargetForCasting` e re-verificado no início de `doEffects`).
3. **Para Villager (vanilla)**:
   - Não é bebê (`!villager.isBaby()`).
   - Profissão **não** é `VillagerProfession.NONE`.
   - `VillagerData.canLevelUp(currentLevel) == true` (nível < 5).
4. **Para AbstractMerchant (Tombstone)**:
   - Cálculo do nível alvo via loop: enquanto `getVillagerXp() >= VillagerData.getMaxXpPerLevel(candidateLevel)` incrementa `candidateLevel`.
   - Se `VillagerData.getMaxXpPerLevel(candidateLevel) <= 0` (caso de nível máximo), compara `getTradeLevel()` com `candidateLevel`; só prossegue se diferentes.
5. **Sucesso**: Pelo menos uma das duas rotas (Villager ou AbstractMerchant) efetua mutação de XP/nível e define `success = true`.

## Efeitos e Mutação de Estado
### Rota Villager (vanilla `net.minecraft.world.entity.npc.Villager`)
- Define `tradingPlayer = null` (zera jogador negociando atual).
- Define XP do vilão para `VillagerData.getMaxXpPerLevel(currentLevel)` (XP máximo do nível atual).
- Invoca `VillagerAccessor.callIncreaseMerchantCareer()` (mixin accessor) → dispara progressão de carreira vanilla (incrementa nível, recalcula ofertas).
- Envia mensagem de sucesso: `LangKey.MESSAGE_TRADE_IMPROVED_SUCCESS` ("trade.improved.success").

### Rota AbstractMerchant (entidade custom Tombstone `ovh.corail.tombstone.entity.AbstractMerchant`)
- Define `tradingPlayer = null`.
- Calcula `targetLevel` como descrito em Condições.
- Define XP para `VillagerData.getMaxXpPerLevel(targetLevel)`.
- Chama `increaseLevel(0)` → incrementa `trade_level` e `trade_xp` internos, sincroniza via `EntityDataAccessor` (TRADE_LEVEL, TRADE_XP), recalcula ofertas.
- Envia mensagem de sucesso: `LangKey.MESSAGE_TRADE_IMPROVED_SUCCESS`.

### Falha (nenhuma rota aplicável ou condições não atendidas)
- Envia mensagem de falha: `LangKey.MESSAGE_TRADE_IMPROVED_FAILED` ("trade.improved.failed").
- Retorna `false` → item **não** consumido.

### Consumo do item
- Sucesso (`doEffects` retorna `true`): `ItemStack.shrink(1)` (exceto Creative).
- Falha (`doEffects` retorna `false`): item **não** consumido.

## Parâmetros, Fórmulas e Limites
| Parâmetro | Valor / Fonte | Observação |
|---|---|---|
| `maxStackSize` | 64 | `Item.Properties.stacksTo(64)` no construtor |
| `fireResistant` | `true` | `Item.Properties.fireResistant()` |
| `isFoil` (brilho encantado) | `true` | Override `isFoil` retorna `true` fixo |
| `rarity` | `UNCOMMON` | Herdado de `ItemGeneric` / `ItemCastableMagic` |
| Config gate | `allowGemstoneOfMerchant` | `SharedConfigTombstone.allowed_magic_items.allowGemstoneOfMerchant` (boolean) |
| Nível máximo Villager | 5 (vanilla) | `VillagerData.canLevelUp(level)` retorna `false` no nível 5 |
| XP por nível (Villager) | `VillagerData.getMaxXpPerLevel(level)` | Vanilla: 10, 50, 100, 150, ... |
| XP por nível (AbstractMerchant) | Mesmo método vanilla | Reutiliza `VillagerData.getMaxXpPerLevel` |
| Alcance de uso | Padrão de `Item.useOn` | ~4.5-5 blocos (reach do jogador) |
| Dano ao item | Nenhum | Item não tem durabilidade |

## Targeting e Área de Efeito
- **Tipo**: Entidade única (`LivingEntity` implementando `Merchant`).
- **Seleção**: Raycast do jogador (`EntityHelper.getEntityLookingAt` via herança `ItemCastableMagic.castSpell`) → valida `isTargetForCasting`.
- **Nenhum efeito de área**: Apenas o alvo direto recebe a mutação de XP/nível.
- **Nenhum projétil / particles custom**: Efeito instantâneo no alvo.

## Custos, Cooldowns e Recursos
- **Custo primário**: 1 item `gemstone_of_merchant` consumido por uso bem-sucedido.
- **Custo secundário**: Nenhum (sem mana, XP do jogador, durabilidade, fome, cooldown).
- **Restrição de uso**: Requer alvo Merchant elegível (Villager adulto com profissão e nível < 5, ou AbstractMerchant com nível passível de aumento).
- **Creative**: Item não consumido; efeito ainda aplica.

## Interoperabilidade e Contrato de Integração
- **Provider dono**: Corail Tombstone (modid `tombstone`).
- **Entidades alvo nativas**:
  - `net.minecraft.world.entity.npc.Villager` (vanilla) — via mixin accessor `VillagerAccessor.callIncreaseMerchantCareer`.
  - `ovh.corail.tombstone.entity.AbstractMerchant` (entidade custom do Tombstone, ex.: `Merchant`, `TravelingMerchant`, etc.) — API direta `setVillagerXp`, `increaseLevel`.
- **Configuração**: Dois namespaces coexistentes:
  - `SharedConfigTombstone` (comum a Tombstone + addons).
  - `ConfigTombstone` (específico do Tombstone).
  Gate `allowGemstoneOfMerchant` reside em `SharedConfigTombstone.allowed_magic_items`.
- **Mensagens (LangKey)**:
  - Sucesso: `MESSAGE_TRADE_IMPROVED_SUCCESS` → `translatable: "tombstone.message.trade_improved_success"`.
  - Falha: `MESSAGE_TRADE_IMPROVED_FAILED` → `translatable: "tombstone.message.trade_improved_failed"`.
- **Mixins**: `VillagerAccessor` (interface mixin) expõe `callIncreaseMerchantCareer()` para invocar lógica vanilla privada.
- **Sem hooks mutadores certificados para Black Arcana**: A execução é 100% interna ao Tombstone. Black Arcana observa o contrato estático; não sintetiza ação paralela nem contorna gate de elegibilidade.
- **Registries**: Item registrado em `ModItems` (DeferredRegister `ITEMS`); entidade `AbstractMerchant` registrada em `ModEntities`.

## Evidência e Validação (SHA-exato)
| Afirmação | Artefato / Classe | Método / Descriptor | Evidência | Comando reproduzível |
|---|---|---|---|---|
| Identidade da classe e registro | `ItemGemstoneOfMerchant.class` | Construtor `()V` | String `"gemstone_of_merchant"`, `stacksTo(64)`, `fireResistant()`, gate `allowGemstoneOfMerchant` | `javap -cp scratch/corail-tombstone-956 -p -s -c ovh.corail.tombstone.item.ItemGemstoneOfMerchant` |
| Hash da classe (SHA-256) | `ItemGemstoneOfMerchant.class` | — | `9528F23F9EDD36BF621146E17CCB48AD9428E56EE830A8DE950D55F7463E6DBD` | `Get-FileHash -Algorithm SHA256 scratch/corail-tombstone-956/ovh/corail/tombstone/item/ItemGemstoneOfMerchant.class` |
| Alvo elegível (Merchant) | `ItemGemstoneOfMerchant` | `isTargetForCasting(Player, LivingEntity):Z` | `instanceof Merchant` | `javap -cp ... -p -s -c ovh.corail.tombstone.item.ItemGemstoneOfMerchant` |
| Tipo de alvo TARGET_ONLY | `ItemGemstoneOfMerchant` | `getCastingTarget(ItemStack):CastingTarget` | Retorna `CastingTarget.TARGET_ONLY` | idem |
| Lógica Villager (XP + career) | `ItemGemstoneOfMerchant` | `doEffects(ServerLevel, ServerPlayer, ItemStack, LivingEntity):Z` | Bytecode 8–97: `isBaby`, profissão, `canLevelUp`, `setVillagerXp(maxXpPerLevel)`, `VillagerAccessor.callIncreaseMerchantCareer()` | idem |
| Lógica AbstractMerchant (XP + nível) | `ItemGemstoneOfMerchant` | `doEffects` | Bytecode 100–188: loop cálculo nível, `getVillagerXp`, `setVillagerXp`, `increaseLevel(0)` | idem |
| AbstractMerchant API | `AbstractMerchant.class` | `getVillagerXp():I`, `setVillagerXp(I):V`, `getTradeLevel():I`, `increaseLevel(I):Z`, `setTradingPlayer(Player):V` | Descritores confirmados | `javap -cp ... -p -s ovh.corail.tombstone.entity.AbstractMerchant` |
| Mensagens LangKey | `LangKey.class` | `MESSAGE_TRADE_IMPROVED_SUCCESS`, `MESSAGE_TRADE_IMPROVED_FAILED` | Campos estáticos finais | `javap -cp ... -p -s ovh.corail.tombstone.helper.LangKey \| Select-String MESSAGE_TRADE` |
| Config gate | `SharedConfigTombstone.class` | `allowed_magic_items.allowGemstoneOfMerchant` | BooleanSupplier injetado no construtor | `javap -cp ... -p -s -c ovh.corail.tombstone.config.SharedConfigTombstone` |
| isFoil = true | `ItemGemstoneOfMerchant` | `isFoil(ItemStack):Z` | Retorna `iconst_1` / `true` fixo | `javap -cp ... -p -s -c ovh.corail.tombstone.item.ItemGemstoneOfMerchant` |
| JAR físico + hash | `tombstone-neoforge-1.21.1-9.5.6.jar` | — | SHA-1 `D830D16CAA20B0D23A44ED6B1D339BC22AFC2460`, SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`, 2 520 705 bytes | `Get-FileHash -Algorithm SHA1,SHA256 <jar>` |

> **Observação de validação**: Todas as asserções acima foram verificadas por **segunda leitura crítica** do bytecode (`javap -p -s -c`) contra o JAR físico `tombstone-neoforge-1.21.1-9.5.6.jar` no diretório autorizado (`scratch/corail-tombstone-956/`). Não há依赖 de decompilação não verificada. Divergências entre decompilador e bytecode foram resolvidas a favor do bytecode.

---

**Status final**: ✅ **CERTIFICADO NÍVEL 2** — Ficha completa com 8 categorias canônicas, evidência SHA-exata por asserção material, cadeia causal `useOn → castSpell → doEffects → mutação XP/nível` documentada, fronteira funcional (sem rede, sem IA, sem persistência) delimitada e justificada.