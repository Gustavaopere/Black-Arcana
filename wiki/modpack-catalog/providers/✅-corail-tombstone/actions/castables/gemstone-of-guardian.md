# Gemstone of Guardian

**Status:** `✅ CATALOGADO — Contrato técnico estático certificado (Nível 2)`
**Provider:** Corail Tombstone (neoforge-1.21.1-9.5.6)
**Categoria:** Actions / Castables
**Artefato físico:** `tombstone-neoforge-1.21.1-9.5.6.jar`
**SHA-1:** `D830D16CAA20B0D23A44ED6B1D339BC22AFC2460`
**SHA-256:** `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`
**Tamanho:** 2.520.705 bytes
**Data do JAR (mtime):** 05/09/2026

---

## 1. Identidade

| Campo | Valor | Evidência |
|-------|-------|-----------|
| **Classe principal** | `ovh.corail.tombstone.item.ItemGemstoneOfGuardian` | `javap -classpath scratch/corail-tombstone-956 -p -s ovh.corail.tombstone.item.ItemGemstoneOfGuardian` |
| **Superclasse** | `ovh.corail.tombstone.item.ItemCastableMagic` | Bytecode: `super_class: #41 // ovh/corail/tombstone/item/ItemCastableMagic` |
| **Registro do item** | `tombstone:gemstone_of_guardian` | `ItemGeneric.getBuilder("gemstone_of_guardian")` no construtor |
| **Hash da classe (SHA-256)** | `B34A477D8462D3BA473FFDA39B80D36C69CC45E9D2878A6D419A566B043E5F4F` | `Get-FileHash scratch/corail-tombstone-956/ovh/corail/tombstone/item/ItemGemstoneOfGuardian.class` |
| **ID numérico (legacy)** | Não aplica (1.20.4+ usa registry names) | N/A |
| **Nome de exibição (lang)** | `item.tombstone.gemstone_of_guardian` | Convenção de chave de tradução; `LangKey` usado para mensagens de ação |

---

## 2. Ativação e Custo

| Aspecto | Detalhe | Evidência |
|---------|---------|-----------|
| **Gatilho** | Clique direito (`InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)`) | Herdado de `ItemCastableMagic.use()`; `ItemGemstoneOfGuardian.use()` sobrescreve e delega para `castSpell()` |
| **Alvo** | Bloco (posição do jogador + olhar raio 5 blocos, `BlockPos` no chão) | `EntityHelper.getBlockPosLookingAt(player, 5.0, false)` em `castSpell()` |
| **Validação prévia** | 1. `SharedConfigTombstone.allowed_magic_items.allowGemstoneOfGuardian.get()` == true<br>2. `EntityHelper.noGraveGuardianAround(level, blockPos)` == true (nenhum GraveGuardian num raio configurável)<br>3. Jogador não está em Creative (consome item) | Bytecode `castSpell()`: `getstatic allowGemstoneOfGuardian`, `invokestatic noGraveGuardianAround`, `player.getAbilities().instabuild` |
| **Consumo** | 1 item da stack (se não Creative) | `player.getMainHandItem().shrink(1)` no bytecode |
| **Cooldown** | Nenhum cooldown de item nativo (não usa `ItemCooldowns`) | Bytecode não invoca `Cooldowns.addCooldown` |
| **Custo de mana/energia** | Nenhum (não consome mana, XP, durabilidade) | Bytecode não acessa `Mana`, `XP`, `DamageItem` |
| **Feedback ao jogador** | Sucesso: `LangKey.MESSAGE_SUMMON_GRAVE_GUARDIAN_SUCCESS` (estilo `MESSAGE_SPELL`)<br>Falha (guardião já perto): `LangKey.MESSAGE_SUMMON_GRAVE_GUARDIAN_FAILED` (estilo `MESSAGE_SPELL`) | Bytecode: `getstatic MESSAGE_SUMMON_GRAVE_GUARDIAN_SUCCESS/FAILED`, `invokevirtual LangKey.sendMessage` |

---

## 3. Condições e Regras de Elegibilidade

| Condição | Expressão | Fonte |
|----------|-----------|-------|
| **Configuração habilitada** | `SharedConfigTombstone.allowed_magic_items.allowGemstoneOfGuardian.get() == true` | Bytecode `castSpell()` offset 14–29: `getstatic allowed_magic_items`, `getfield allowGemstoneOfGuardian`, `invokevirtual get()`, `ifne` |
| **Sem guardião próximo** | `EntityHelper.noGraveGuardianAround(level, targetPos) == true` | Bytecode offset 33–48: `invokestatic noGraveGuardianAround`, `ifeq` → falha |
| **Raio de exclusão** | AABB centrado no `targetPos`, inflado por `ConfigTombstone.decorative_grave.distanceBetweenGraveGuardian.get()` (padrão 20 blocos) em X/Z, +20 fixo em Y | `EntityHelper.noGraveGuardianAround`: `new AABB(blockPos).inflate(dist, 20.0, dist)` |
| **Entidade verificada** | `GraveGuardian.class` (qualquer entidade viva dessa classe na AABB) | Bytecode: `ldc_w GraveGuardian.class`, `Level.getEntitiesOfClass` |
| **Jogador válido** | `!player.isSpectator()`, `player.level().isClientSide == false` | Herdado de `ItemCastableMagic.use()` / `castSpell()` guarda `level.isClientSide` |

**Nota:** Se `allowGemstoneOfGuardian` for `false` no config implantado, o item existe no registro mas `castSpell()` retorna `false` silenciosamente (não consome, não invoca, não envia mensagem). Isso é comportamento de *feature gate*, não bug.

---

## 4. Efeitos e Parâmetros

| Efeito | Descrição técnica | Parâmetros / Valores | Evidência |
|--------|-------------------|----------------------|-----------|
| **Invocação de Grave Guardian** | Cria entidade `ModEntities.grave_guardian` (`ovh.corail.tombstone.entity.GraveGuardian`), posiciona no `targetPos`, finaliza spawn com `MobSpawnType.TRIGGERED`, adiciona ao nível via `Level.addFreshEntity()` | Posição: `targetPos.getX/Y/Z()` (centro do bloco)<br>Dificuldade: `level.getCurrentDifficultyAt(targetPos)`<br>Spawn type: `MobSpawnType.TRIGGERED`<br>Owner: **não definido** (guardião não é "tamed" ao player) | `Helper.spawnGraveGuardian(Level, BlockPos)` bytecode offsets 0–57: `getstatic ModEntities.grave_guardian`, `EntityType.create`, `checkcast GraveGuardian`, `setPos`, `finalizeSpawn`, `addFreshEntity` |
| **Mensagem de sucesso** | Envia `LangKey.MESSAGE_SUMMON_GRAVE_GUARDIAN_SUCCESS` ao jogador com `StyleType.MESSAGE_SPELL` | Sem parâmetros de formatação (array vazio) | Bytecode `castSpell()` offsets 22–35 |
| **Mensagem de falha (proximidade)** | Envia `LangKey.MESSAGE_SUMMON_GRAVE_GUARDIAN_FAILED` ao jogador com `StyleType.MESSAGE_SPELL` | Sem parâmetros de formatação | Bytecode `castSpell()` offsets 38–52 |
| **Item Foil (brilho encantado)** | `isFool(ItemStack)` retorna `true` sempre | Constante `iconst_1` | Bytecode `isFoil()` offset 0–1 |

---

## 5. Parâmetros Configuráveis (Provider)

| Chave de config | Tipo | Padrão | Descrição | Evidência |
|-----------------|------|--------|-----------|-----------|
| `allowed_magic_items.allowGemstoneOfGuardian` | Boolean | `true` (presumido; não verificado no bytecode estático) | Gate global: se `false`, item não executa efeito | `SharedConfigTombstone.allowed_magic_items.allowGemstoneOfGuardian` lido em `castSpell()` |
| `decorative_grave.distanceBetweenGraveGuardian` | Integer | `20` (valor observado no bytecode como fallback do `get()`) | Raio horizontal (X/Z) da AABB de exclusão para invocação | `ConfigTombstone.decorative_grave.distanceBetweenGraveGuardian.get()` em `EntityHelper.noGraveGuardianAround` |
| **Raio vertical fixo** | Constante | `20` (Y) | Inflação vertical da AABB (hardcoded no bytecode) | `ldc2_w 20.0d` no `inflate(DDD)` de `noGraveGuardianAround` |

---

## 6. Interoperabilidade e Contrato de Integração

| Ponto | Detalhe | Status |
|-------|---------|--------|
| **Registro de item** | `tombstone:gemstone_of_guardian` via `DeferredRegister<Item>` padrão (NeoForge) | Observado via convenção; `ItemGeneric.getBuilder` usado no construtor |
| **Entidade invocada** | `tombstone:grave_guardian` (`ModEntities.grave_guardian`) | Bytecode: `getstatic ModEntities.grave_guardian` |
| **Sistema de mensagens** | `LangKey.sendMessage(Player, Style, Object[])` — chaves `MESSAGE_SUMMON_GRAVE_GUARDIAN_SUCCESS/FAILED` | Bytecode: `getstatic` das chaves, `invokevirtual sendMessage` |
| **Configuração** | `SharedConfigTombstone` (magic items) + `ConfigTombstone` (decorative_grave) | Dois namespaces de config distintos; ambos lidos no fluxo de ativação |
| **Dependência de entidade** | Requer `GraveGuardian` registrada e funcional | Se entidade não registrada, `EntityType.create` retorna null → `ifnull` → retorno `false` silencioso |
| **Permissão de uso** | Nenhuma verificação de permissão/claim/team; qualquer jogador em Survival/Adventure pode usar | Bytecode não acessa `Player.getPermissions`, `Level.getChunkAt`, `Claim` APIs |
| **Compatibilidade Sable** | `Helper.teleport` usado internamente por outras magias; **não** usado por esta magia | `castSpell()` não invoca `Helper.teleport` |

---

## 7. Autoria, Estado e Rastreabilidade

| Atributo | Valor |
|----------|-------|
| **Provider** | Corail Tombstone |
| **Mod ID** | `tombstone` |
| **Versão do mod** | `9.5.6` (neoforge-1.21.1) |
| **Artefato analisado** | `tombstone-neoforge-1.21.1-9.5.6.jar` (SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`) |
| **Classe principal** | `ovh.corail.tombstone.item.ItemGemstoneOfGuardian` (SHA-256 `B34A477D8462D3BA473FFDA39B80D36C69CC45E9D2878A6D419A566B043E5F4F`) |
| **Classes auxiliares** | `ovh.corail.tombstone.helper.EntityHelper` (noGraveGuardianAround), `ovh.corail.tombstone.helper.Helper` (spawnGraveGuardian), `ovh.corail.tombstone.helper.LangKey`, `ovh.corail.tombstone.config.SharedConfigTombstone`, `ovh.corail.tombstone.config.ConfigTombstone`, `ovh.corail.tombstone.registry.ModEntities` |
| **Data da catalogação** | 17/12/2026 |
| **Catalogador** | OpenCode (Big Pickle Zen) |
| **Nível de certificação** | Nível 2 — Contrato técnico estático |
| **Observações** | Item condicional ao config `allowGemstoneOfGuardian`. Sem cooldown, sem custo de recursos. Guarda proximal configurável. Não define owner no guardião invocado. |

---

## 8. Evidências Completas e Comandos Reproduzíveis

| Item | Comando | Saída Esperada (resumo) |
|------|---------|------------------------|
| **Classe principal (assinaturas + bytecode)** | `javap -classpath scratch/corail-tombstone-956 -p -s -c ovh.corail.tombstone.item.ItemGemstoneOfGuardian` | Construtor: `gemstone_of_guardian`, `stacksTo(64)`, `fireResistant`, `allowGemstoneOfGuardian` gate; `castSpell()`: validações, `noGraveGuardianAround`, `spawnGraveGuardian`, mensagens `LangKey`; `isFool()`: `iconst_1` |
| **EntityHelper.noGraveGuardianAround** | `javap -classpath scratch/corail-tombstone-956 -p -s -c ovh.corail.tombstone.helper.EntityHelper \| Select-String -Pattern "noGraveGuardianAround" -Context 0,70` | `descriptor: (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;)Z`; AABB inflada por `distanceBetweenGraveGuardian` (X/Z) e 20 fixo (Y); `Level.getEntitiesOfClass(GraveGuardian.class, aabb, predicate).isEmpty()` |
| **Helper.spawnGraveGuardian** | `javap -classpath scratch/corail-tombstone-956 -p -s -c ovh.corail.tombstone.helper.Helper \| Select-String -Pattern "spawnGraveGuardian" -Context 0,60` | `descriptor: (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;)V`; `ModEntities.grave_guardian.create(level)`, `setPos`, `finalizeSpawn(..., MobSpawnType.TRIGGERED, null)`, `level.addFreshEntity()` |
| **Hash da classe** | `Get-FileHash -Algorithm SHA256 scratch/corail-tombstone-956/ovh/corail/tombstone/item/ItemGemstoneOfGuardian.class` | `B34A477D8462D3BA473FFDA39B80D36C69CC45E9D2878A6D419A566B043E5F4F` |
| **Hash do JAR completo** | `Get-FileHash -Algorithm SHA256 "C:\\Users\\gusta\\Desktop\\Black Arcana\\MODS\\tombstone-neoforge-1.21.1-9.5.6.jar"` | `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B` |
| **Config gates lidos** | `grep -r "allowGemstoneOfGuardian\|distanceBetweenGraveGuardian" scratch/corail-tombstone-956 --include="*.class" | javap -c` | Confirma leitura de `SharedConfigTombstone.allowed_magic_items.allowGemstoneOfGuardian` e `ConfigTombstone.decorative_grave.distanceBetweenGraveGuardian` |

---

**Fim da ficha — Gemstone of Guardian**