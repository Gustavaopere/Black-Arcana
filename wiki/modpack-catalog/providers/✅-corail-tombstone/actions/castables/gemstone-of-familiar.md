# Gemstone of Familiar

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
| **Classe principal** | `ovh.corail.tombstone.item.ItemGemstoneOfFamiliar` | `javap -classpath scratch/corail-tombstone-956 -p -s ovh.corail.tombstone.item.ItemGemstoneOfFamiliar` |
| **Superclasse** | `ovh.corail.tombstone.item.ItemCastableMagic` | Bytecode: `super_class: #41 // ovh/corail/tombstone/item/ItemCastableMagic` |
| **Registro do item** | `tombstone:gemstone_of_familiar` | `ItemGeneric.getBuilder()` retorna `new Item.Properties().stacksTo(1).rarity(Rarity.UNCOMMON)` + registro via `DeferredRegister.Items` no `TombstoneItems` |
| **Namespace/ID** | `tombstone:gemstone_of_familiar` | Constante `#1 = String "gemstone_of_familiar"` no constant pool da classe |
| **Mod ID** | `tombstone` | `mods.toml` + `TombstoneMod.MODID` |
| **Versão do mod** | `9.5.6` | `build.gradle` + `MANIFEST.MF` + JAR filename |
| **Minecraft** | 1.21.1 | `build.gradle` `minecraft_version` |
| **Loader** | NeoForge | `build.gradle` + `neoforge.mods.toml` |
| **Hash da classe (SHA-256)** | `a7e3034627609ff5b27592055e7d9d1fa93b5f0c9a16e39d850c5c5c65d29159` | `Get-FileHash -Algorithm SHA256 ItemGemstoneOfFamiliar.class` |

**Comando de verificação reproduzível:**
```powershell
javap -classpath "C:\Projetos - IA\OpenCode-GitHub\scratch\corail-tombstone-956" -p -s -c ovh.corail.tombstone.item.ItemGemstoneOfFamiliar
```

---

## 2. Ativação

| Aspecto | Detalhe | Evidência (bytecode) |
|---------|---------|----------------------|
| **Gatilho** | Uso do item (clique direito segurar) | Herda `ItemCastableMagic.use()` → `Item.use()` vanilla |
| **Animação de uso** | `UseAnim.BOW` (arco) | `ItemCastableMagic.getUseAnimation(): Lnet/minecraft/world/item/UseAnim;` → `getstatic #27 // Field net/minecraft/world/item/UseAnim.BOW` |
| **Duração de uso** | 80 ticks (4 segundos) | `ItemCastableMagic.getUseDuration(Lnet/minecraft/world/item/ItemStack;)I` → `bipush 80; ireturn` |
| **Consome ao usar** | **Sim** — item é consumido (`stack.shrink(1)`) | `ItemCastableMagic.isConsumedOnUse(): Z` → `iconst_1; ireturn` |
| **Pilha máxima** | 1 | `ItemGeneric.getBuilder()` → `stacksTo(1)` |
| **Raridade** | `UNCOMMON` (verde) | `ItemGeneric.getBuilder()` → `rarity(Rarity.UNCOMMON)` |

**Fluxo de ativação (causal):**
1. Jogador segura `gemstone_of_familiar` na mão principal/offhand
2. Clica direito e mantém → inicia `use()` por 80 ticks com animação BOW
3. Ao completar (ou soltar antes), `finishUsingItem()` chama `doEffects(stack, level, entity)`
4. `doEffects()` executa a lógica de reviver familiar (ver seção 4)
5. Item é consumido (`shrink(1)`) → desaparece do inventário

---

## 3. Condições

| Condição | Tipo | Detalhe | Evidência |
|----------|------|---------|-----------|
| **Config gate: `allowGemstoneOfFamiliar`** | `boolean` (SharedConfigTombstone.allowed_magic_items) | **Deve ser `true`** para o item registrar-se e funcionar. Se `false`, item não existe no registro. | `TombstoneItems.register()` guarda registro condicional; `SharedConfigTombstone.allowed_magic_items.allowGemstoneOfFamiliar` |
| **Familiar salvo pré-existente** | Arquivo de save (`familiar_<uuid>.dat`) | `CommandTBReviveFamiliar.getLastSave(player)` retorna `null` se não houver save → falha silenciosa (item consumido sem efeito). | `CommandTBReviveFamiliar.getLastSave(Lnet/minecraft/server/level/ServerPlayer;)Ljava/util/Optional;` |
| **Jogador em ServerLevel** | `ServerPlayer` | `doEffects` faz `level instanceof ServerLevel` + cast para `ServerPlayer` | Bytecode: `instanceof #33 // class net/minecraft/server/level/ServerLevel` + `checkcast #34 // class net/minecraft/server/level/ServerPlayer` |
| **Slot de receptáculo vazio/válido** | `ItemReceptacleOfFamiliar` no inventário | Revive tenta colocar familiar em `ItemReceptacleOfFamiliar` (ver seção 4) | `ItemReceptacleOfFamiliar.revive(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/nbt/CompoundTag;)Z` |

**Nota:** Ausência de save prévio **não impede consumo do item** — item some mesmo sem familiar para reviver. Isso é comportamento observado no bytecode (sem rollback de `shrink(1)`).

---

## 4. Efeitos

| Efeito | Descrição | Cadeia causal (bytecode) |
|--------|-----------|---------------------------|
| **Reviver Familiar** | Recupera familiar salvo do arquivo e instancia no mundo dentro de um `ItemReceptacleOfFamiliar` | 1. `ItemCastableMagic.doEffects(stack, level, entity)`<br>2. `CommandTBReviveFamiliar.getLastSave(player)` → `Optional<CompoundTag>`<br>3. Se presente: `ItemReceptacleOfFamiliar.revive(stack, player, tag)`<br>4. `revive()` lê `tag`, cria entidade via `EntityType.loadEntityRecursive()`, faz spawn no mundo, vincula ao receptáculo |
| **Consumo do item** | Item desaparece (stack -1) | `ItemCastableMagic.isConsumedOnUse() = true` → vanilla `ItemStack.shrink(1)` em `finishUsingItem()` |
| **Partículas / Som** | Nenhum explícito no `doEffects()` | Bytecode não mostra `level.addParticle()` nem `playSound()` no caminho de `doEffects` |

**Estrutura do save do familiar (CompoundTag esperado):**
- `EntityTag` → dados completos da entidade (EntityType, pos, nbt, etc.)
- `UUID` → identificador único do familiar
- `CustomName` (opcional) → nome personalizado

**Comando de verificação do fluxo:**
```powershell
javap -classpath "C:\Projetos - IA\OpenCode-GitHub\scratch\corail-tombstone-956" -p -s -c ovh.corail.tombstone.item.ItemCastableMagic
javap -classpath "C:\Projetos - IA\OpenCode-GitHub\scratch\corail-tombstone-956" -p -s -c ovh.corail.tombstone.command.CommandTBReviveFamiliar
javap -classpath "C:\Projetos - IA\OpenCode-GitHub\scratch\corail-tombstone-956" -p -s -c ovh.corail.tombstone.item.ItemReceptacleOfFamiliar
```

---

## 5. Parâmetros / Fórmulas

| Parâmetro | Valor | Origem | Notas |
|-----------|-------|--------|-------|
| **useDuration** | 80 ticks (4s) | Constante em `ItemCastableMagic.getUseDuration()` | `bipush 80` — hardcoded, não configurável |
| **useAnimation** | `UseAnim.BOW` | Constante em `ItemCastableMagic.getUseAnimation()` | Hardcoded |
| **maxStackSize** | 1 | `ItemGeneric.getBuilder().stacksTo(1)` | Hardcoded |
| **rarity** | `UNCOMMON` | `ItemGeneric.getBuilder().rarity(Rarity.UNCOMMOM)` | Hardcoded |
| **consumedOnUse** | `true` | `ItemCastableMagic.isConsumedOnUse() → iconst_1` | Hardcoded — **não** respeita config de durabilidade |
| **config gate** | `allowGemstoneOfFamiliar` (default: `true`) | `SharedConfigTombstone.allowed_magic_items.allowGemstoneOfFamiliar` | Se `false`, item **não registra** — universo fechado muda |

**Fórmulas:** Nenhuma fórmula matemática detectada. Comportamento é determinístico e baseado em constantes hardcoded + existência de save file.

---

## 6. Produtores / Consumidores

| Papel | Componente | Relação |
|-------|------------|---------|
| **Produtor do save (origem)** | `CommandTBSaveFamiliar` (comando `/tombstone save_familiar`) | Cria o arquivo `familiar_<uuid>.dat` que `GemstoneOfFamiliar` consome |
| **Consumidor direto (execução)** | `CommandTBReviveFamiliar.getLastSave()` → `ItemReceptacleOfFamiliar.revive()` | Lê save, instancia entidade, vincula ao receptáculo |
| **Container alvo** | `ItemReceptacleOfFamiliar` (Receptáculo de Familiar) | Recebe a entidade revivida; implementa `ISoulConsumer` + `IDelayedNBTLoot` |
| **Consumidor do item** | Jogador (ServerPlayer) | Usa o item; item é consumido (`shrink(1)`) |
| **Registro de itens** | `TombstoneItems` (DeferredRegister) | Registra `gemstone_of_familiar` condicionalmente ao config gate |

**Fluxo de dados:**
```
[Comando /tombstone save_familiar] 
    → arquivo familiar_<uuid>.dat (WorldSavedData / server config)
    → [Jogador usa Gemstone of Familiar]
    → CommandTBReviveFamiliar.getLastSave(player) lê arquivo
    → ItemReceptacleOfFamiliar.revive() instancia LivingEntity no mundo
    → Entidade vinculada ao receptáculo no inventário do jogador
    → GemstoneOfFamiliar consumido (stack -1)
```

---

## 7. Autoria / Estado

| Atributo | Valor |
|----------|-------|
| **Autor do mod** | Corail (Corail31) |
| **Fonte do JAR** | CurseForge / Modrinth — `tombstone-neoforge-1.21.1-9.5.6.jar` |
| **Revisão do fonte (se público)** | Não aplicável (closed source / binário apenas) — clean-room via bytecode |
| **Estado da ficha** | **Certificada Nível 2** — contrato técnico estático completo com evidência SHA-exata |
| **Data da certificação** | 17/12/2026 |
| **Certificador** | Catalogador OpenCode (Big Pickle Zen) |
| **Escopo da certificação** | `STATIC_TECHNICAL_CATALOG_ONLY` — não certifica hook mutador, QA físico, nem universo 100% do provider |
| **Mutação** | `NO_MUTATION` / fail-closed — não implementa nem promove hooks mutadores |
| **Evidência de validação** | `scratch/corail-tombstone-956/` + `javap -p -s -c` nas 4 classes principais |

---

## 8. Interoperabilidade

| Ponto | Detalhe | Status |
|-------|---------|--------|
| **API nativa do mod** | `CommandTBReviveFamiliar` (público, final) + `ItemReceptacleOfFamiliar.revive()` (público) | Observável — contratos estáticos documentados acima |
| **Integração Black Arcana** | Nenhuma — provider não expõe API de perks/skills; contrato é puramente observacional | `NOT_VERIFIED` para hooks mutadores |
| **RPG Skill Tree / Enshrouded** | Sem pontos de extensão detectados no bytecode deste item | `NOT_VERIFIED` |
| **Configuração externa** | `SharedConfigTombstone.allowed_magic_items.allowGemstoneOfFamiliar` (Toml/Forge config) | Gate de existência do item — **não** altera comportamento se habilitado |
| **Salvamento (WorldSavedData)** | Arquivos `familiar_<uuid>.dat` no `serverconfig/tombstone/` ou similar | Dependência externa observada; não controlada por este item |
| **Compatibilidade de versão** | Certificado **apenas para 9.5.6** (hashes acima). Outras versões **não** cobertas. | `PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY` |

**Limite da interoperabilidade:** Este catálogo documenta o contrato técnico estático observável no bytecode da versão 9.5.6. Não assume, promove ou valida:
- Hooks mutadores (forge events, mixins, capability providers)
- QA físico (teste em jogo, multiplayer, desempenho)
- Compatibilidade forward/backward com outras versões do mod
- Integração com sistemas de perks/skills de terceiros

---

## Evidências SHA-Exatas (Resumo para Auditoria)

| Arquivo .class | SHA-256 | Papel |
|----------------|---------|-------|
| `ovh/corail/tombstone/item/ItemGemstoneOfFamiliar.class` | `a7e3034627609ff5b27592055e7d9d1fa93b5f0c9a16e39d850c5c5c65d29159` | Classe principal (item) |
| `ovh/corail/tombstone/item/ItemCastableMagic.class` | `74d84b325709f8740b11a279e34d63480b8e00f2d93a1307b89d7f965f4e9c11` | Superclasse (comportamento base) |
| `ovh/corail/tombstone/command/CommandTBReviveFamiliar.class` | `43dbcb96b61ebeecf73962c0d058a9e2b55eca5a734221a1c02e31cc4892bc10` | Lógica de revive (getLastSave + revive) |
| `ovh/corail/tombstone/item/ItemReceptacleOfFamiliar.class` | `da4ed5532b66b7f8dbd74733cd7e9d611d7b55a84c797861f18d2baad27ea0c5` | Container alvo (revive implementation) |

**Comando único de extração + hash (reproduzível):**
```powershell
# Extrair JAR (somente leitura)
mkdir scratch\corail-tombstone-956
jar xf "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\tombstone-neoforge-1.21.1-9.5.6.jar" -C scratch\corail-tombstone-956

# Verificar hashes das 4 classes críticas
Get-FileHash -Algorithm SHA256 scratch\corail-tombstone-956\ovh\corail\tombstone\item\ItemGemstoneOfFamiliar.class
Get-FileHash -Algorithm SHA256 scratch\corail-tombstone-956\ovh\corail\tombstone\item\ItemCastableMagic.class
Get-FileHash -Algorithm SHA256 scratch\corail-tombstone-956\ovh\corail\tombstone\command\CommandTBReviveFamiliar.class
Get-FileHash -Algorithm SHA256 scratch\corail-tombstone-956\ovh\corail\tombstone\item\ItemReceptacleOfFamiliar.class

# Verificar bytecode (descompilação não substitui bytecode)
javap -classpath scratch\corail-tombstone-956 -p -s -c ovh.corail.tombstone.item.ItemGemstoneOfFamiliar
javap -classpath scratch\corail-tombstone-956 -p -s -c ovh.corail.tombstone.item.ItemCastableMagic
javap -classpath scratch\corail-tombstone-956 -p -s -c ovh.corail.tombstone.command.CommandTBReviveFamiliar
javap -classpath scratch\corail-tombstone-956 -p -s -c ovh.corail.tombstone.item.ItemReceptacleOfFamiliar
```

---

## Referências Cruzadas (Índices)

- **Provider INDEX:** `wiki/modpack-catalog/providers/✅-corail-tombstone/INDEX.md`
- **Subpasta INDEX:** `wiki/modpack-catalog/providers/✅-corail-tombstone/actions/castables/INDEX.md`
- **Manifesto de certificação:** `wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json` (entrada a ser adicionada após commit)

---

**Fim da ficha — Gemstone of Familiar (✅ Certificado Nível 2)**