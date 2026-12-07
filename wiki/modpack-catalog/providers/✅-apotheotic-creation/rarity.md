# Rarity — apotheoticcreation:rarity

Filtro da raridade de um item Apotheosis, disponibilizado ao Attribute Filter do Create. Contrato estático limitado ao predicado/enumeração/serialização do addon.

## 1. Identidade e proveniência

- Provider: Apotheotic Creation; mod ID `apotheoticcreation`; versão 2.0.0; Minecraft 1.21.1, NeoForge 21.1.250 (modlist vigente), Java 21.
- JAR `apotheoticcreation-2.0.0.jar`; SHA-1 físico histórico `6bbb91aea834941b47a6af3318b091f64e4375ab` (dossiê #031). CurseForge [file 8391265](https://www.curseforge.com/minecraft/mc-mods/apotheotic-creation/files/8391265).
- [Fonte oficial fixada](https://github.com/maxpowa/ApotheoticCreation/blob/ed56ccf54e1be132c983c524597300e852098840/src/main/java/us/maxpowa/apc/ApotheoticCreation.java), blob `60513b00c0e24ee2d04af6594c9082ae9cfd4c0b`, reconsultada nesta sessão. Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`: sem prova de equivalência byte a byte ou SHA-256 recalculado.
- Host instalado declarado: Create 6.0.10, Apotheosis 8.8.0. Registro Create `CreateBuiltInRegistries.ITEM_ATTRIBUTE_TYPE`; classe de entrada `us.maxpowa.apc.ApotheoticCreation`. [Proveniência histórica](EVIDENCE-AND-PROVENANCE.md); [fechamento e reprodução](SOURCE-CATALOG-CLOSURE-2.0.0.md).

## 2. Ativação, causalidade e condições

O construtor `ApotheoticCreation(IEventBus)` registra listener `registerHandler(RegisterEvent): void`. Somente quando a chave do evento é a própria chave do registry de ItemAttributeType (comparação de identidade), registra `RARITY_ID` com supplier `RarityAttribute.Type::new`. Create chama `Type.createAttribute(): ItemAttribute` para criar placeholder com raridade nula, `getAllAttributes(ItemStack, Level): List<ItemAttribute>` para enumerar candidatos e `appliesTo(ItemStack, Level): boolean` para avaliar. Nenhuma guarda de lado ou cast próprio; Level não é utilizado no predicado/enumeração.

## 3. Efeitos e resultado

`AffixHelper.getRarity(stack)` produz `DynamicHolder<LootRarity>`. Se o holder do item não está vinculado, o predicado retorna falso. Caso vinculado, compara por **identidade de referência** (`==`) o LootRarity obtido do holder e o valor selecionado pelo atributo. Não usa comparação ordinal, nome, ID textual ou `equals` no predicado. Enumeração retorna lista vazia para holder não vinculado e lista unitária com a raridade resolvida quando vinculado. Não altera raridade, stack, entidades, dano, mundo ou progressão.

## 4. Parâmetros, targeting e custos

Parâmetro funcional: referência de LootRarity. Resultado booleano `bound && referência_do_item == referência_selecionada`; quantidade de candidatos 0 ou 1. Não há threshold de raridade, escalonamento, chance, raio, área, projétil, duração, cooldown, mana, cargas, dano ou custo de ativação próprios (N/A: somente classificação de ItemStack fornecido por Create). Configuração do filtro e uso de itens Create pertencem ao host.

## 5. Grafo técnico e consumidores

Classes aninhadas públicas `ApotheoticCreation.RarityAttribute implements ItemAttribute` e `RarityAttribute.Type implements ItemAttributeType`.
- Campo final `rarity: LootRarity`; construtor `RarityAttribute(LootRarity)`.
- `appliesTo(ItemStack, Level): boolean` → `AffixHelper.getRarity` → `DynamicHolder.isBound` → `DynamicHolder.get` → comparação de identidade.
- `Type.getAllAttributes(ItemStack, Level): List<ItemAttribute>` → mesma resolução de holder, lista vazia/unitária.
- `getType(): ItemAttributeType` lê registry com `RARITY_ID`; `getTranslationKey(): String` retorna `item_rarity`; `getTranslationParameters(): Object[]` retorna `rarity.toComponent()` quando não nulo, senão array vazio.
- `equals(Object): boolean` e `hashCode(): int` usam `Objects.equals`/hash da raridade, distintos da comparação por identidade usada para matching.
- `Type.codec(): MapCodec<? extends ItemAttribute>`; `Type.streamCodec(): StreamCodec<? super RegistryFriendlyByteBuf, ? extends ItemAttribute>`. Create consome esses contratos; nenhuma API de máquina extra constatada.

## 6. Autoria, estado e persistência

Valor final do objeto é LootRarity resolvido. `CODEC: MapCodec<RarityAttribute>` usa `LootRarity.CODEC`, campo `rarity`; `STREAM_CODEC: StreamCodec<ByteBuf, RarityAttribute>` usa `RarityRegistry.INSTANCE.holderStreamCodec()`: decode resolve holder com `get()`, encode obtém holder do valor selecionado via `RarityRegistry.INSTANCE.holder`. Não possui container próprio, payload, SavedData, caster/owner de dano ou lifecycle de entidade. Host Create persiste/sincroniza envelope do filtro. Como o atributo guarda referência de LootRarity, identidade depois de reload não deve ser presumida; placeholder nulo não é valor de filtro persistido comprovado.

## 7. Interoperabilidade e perks

Contrato observável de classificação de ItemStack, não atributo numérico de entidade ou ativador de perk. Não cria cast, proc, Mastery ou recurso. Apotheosis é authority dos dados; Create é authority da composição de filtros, persistência externa, sincronização e logística. O addon detém somente registro, adaptação e codecs do valor. Pontos de leitura observáveis: implementação de `appliesTo` e enumeração em `Type.getAllAttributes`; não são hooks mutadores homologados. Não duplicar classificação, não inferir equivalência por nome visual, não alterar ItemStack ou registry. `NO_MUTATION` / fail-closed para integrações futuras.

## 8. Validação e pendências

Fonte oficial integral no pin e evidência histórica do PR #161, revisão da modlist e dossiê, fecham o comportamento estático do addon no grau declarado. Comandos e limites em [SOURCE-CATALOG-CLOSURE-2.0.0.md](SOURCE-CATALOG-CLOSURE-2.0.0.md). Nenhum teste físico executado nesta sessão: `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`. Paridade binária, composição AND/OR/negação do Create, comportamento em máquina específica, dados customizados e reload em runtime não homologados. Não inferir resultado final de roteamento a partir do predicado isolado.
