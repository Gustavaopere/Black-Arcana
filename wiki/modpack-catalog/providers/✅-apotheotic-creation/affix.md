# Affix — apotheoticcreation:affix

Filtro de presença de um affix do Apotheosis em um item, disponibilizado ao Attribute Filter do Create. Contrato estático limitado ao predicado/enumeração/serialização do addon.

## 1. Identidade e proveniência

- Provider: Apotheotic Creation; mod ID `apotheoticcreation`; versão 2.0.0; Minecraft 1.21.1, NeoForge 21.1.250 (modlist vigente), Java 21.
- JAR `apotheoticcreation-2.0.0.jar`; SHA-1 físico histórico `6bbb91aea834941b47a6af3318b091f64e4375ab` (dossiê #031). CurseForge [file 8391265](https://www.curseforge.com/minecraft/mc-mods/apotheotic-creation/files/8391265).
- [Fonte oficial fixada](https://github.com/maxpowa/ApotheoticCreation/blob/ed56ccf54e1be132c983c524597300e852098840/src/main/java/us/maxpowa/apc/ApotheoticCreation.java), blob `60513b00c0e24ee2d04af6594c9082ae9cfd4c0b`, reconsultada nesta sessão. Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`: sem prova de equivalência byte a byte ou SHA-256 recalculado.
- Host instalado declarado: Create 6.0.10, Apotheosis 8.8.0. Registro Create `CreateBuiltInRegistries.ITEM_ATTRIBUTE_TYPE`; classe de entrada `us.maxpowa.apc.ApotheoticCreation`. [Proveniência histórica](EVIDENCE-AND-PROVENANCE.md); [fechamento e reprodução](SOURCE-CATALOG-CLOSURE-2.0.0.md).

## 2. Ativação, causalidade e condições

O construtor `ApotheoticCreation(IEventBus)` registra listener `registerHandler(RegisterEvent): void`. Somente quando a chave do evento é a própria chave do registry de ItemAttributeType (comparação de identidade), registra `AFFIX_ID` com supplier `AffixAttribute.Type::new`. A chamada posterior pertence ao host Create: `Type.createAttribute(): ItemAttribute` cria placeholder com holder nulo; `getAllAttributes(ItemStack, Level): List<ItemAttribute>` enumera candidatos; `appliesTo(ItemStack, Level): boolean` avalia um candidato. Nenhuma guarda de lado ou cast próprio no addon; o Level não é lido nesses métodos. Não atribuir ao addon o modo de seleção do consumidor.

## 3. Efeitos e resultado

`AffixHelper.getAffixes(stack)` produz `Map<DynamicHolder<Affix>, AffixInstance>`; `appliesTo` consulta se a chave do holder selecionado pertence ao mapa. Retorna verdadeiro para presença da chave, falso para ausência; valor AffixInstance e potência não são consultados. Não escreve no stack, não aplica o efeito do affix, não altera dano/vida, entidades ou mundo. Enumeração: usa as chaves do mapa, mantém apenas holders vinculados cujo path do resource ID não seja `socket` nem `durable`, mapeia cada chave restante a um atributo. O filtro de exclusão é **apenas** na enumeração; não existe guarda equivalente em `appliesTo`. Não afirmar proibição universal de valores deserializados desses IDs.

## 4. Parâmetros, targeting e custos

Único parâmetro funcional: holder de Affix. Predicado booleano por presença no mapa; sem comparação de nível, valor ou potência. Cardinalidade dos candidatos = quantidade de chaves vinculadas após as duas exclusões por path, inclusive independentemente de namespace; sem limite numérico adicional na classe. Enumeração usa stream paralelo e coleta em lista; ordem não prometida. Alvo: ItemStack fornecido pelo host; nenhum raio, seleção de entidades, projétil, área, duração, dano, cooldown, carga, mana, consumo de item, escala por nível, probabilidade ou fórmula numérica própria (N/A: apenas leitura/classificação). O custo de criar/usar filtro Create não pertence ao addon.

## 5. Grafo técnico e consumidores

Classes aninhadas públicas `ApotheoticCreation.AffixAttribute implements ItemAttribute` e `AffixAttribute.Type implements ItemAttributeType`.
- Campo final `affix: DynamicHolder<Affix>`; construtor `AffixAttribute(DynamicHolder<Affix>)`; conjunto estático `HIDDEN_AFFIXES` com dois paths.
- `appliesTo(ItemStack, Level): boolean` → `AffixHelper.getAffixes` → `Map.containsKey`.
- `Type.getAllAttributes(ItemStack, Level): List<ItemAttribute>` → `AffixHelper.getAffixes` → `keySet` → filtro de bound/path → novos atributos.
- `getType(): ItemAttributeType` lê registry com `AFFIX_ID`; `getTranslationKey(): String` retorna `item_affix`; `getTranslationParameters(): Object[]` retorna componente de tradução `affix.<resource-id>` quando o holder não é nulo, senão array vazio. `equals(Object): boolean` e `hashCode(): int` usam o holder; não usam texto traduzido.
- `Type.codec(): MapCodec<? extends ItemAttribute>`; `Type.streamCodec(): StreamCodec<? super RegistryFriendlyByteBuf, ? extends ItemAttribute>`. Create consome estes contratos; nenhuma API de máquina extra constatada.

## 6. Autoria, estado e persistência

Valor final do objeto é o holder selecionado; `CODEC: MapCodec<AffixAttribute>` usa `AffixRegistry.INSTANCE.holderCodec()`, campo `affix`; `STREAM_CODEC: StreamCodec<ByteBuf, AffixAttribute>` usa `holderStreamCodec()`, mapeando holder ao atributo e vice-versa. A classe não define payload, SavedData, attachment, lifecycle de entidade, jogador/caster/owner de dano nem ticking. O host controla envelope do filtro e quando serializa/transporta. O placeholder nulo não deve ser presumido válido para persistência; validade de holder após reload não foi testada.

## 7. Interoperabilidade e perks

Contrato observável de classificação de ItemStack, não atributo numérico de entidade ou ativador de perk. Não cria cast, proc, Mastery ou recurso. Apotheosis é authority dos dados; Create é authority da composição de filtros, persistência externa, sincronização e logística. O addon detém somente registro, adaptação e codecs do valor. Pontos de leitura observáveis: implementação de `appliesTo` e enumeração em `Type.getAllAttributes`; não são hooks mutadores homologados. Não duplicar classificação, não inferir equivalência por nome visual, não alterar ItemStack ou registry. `NO_MUTATION` / fail-closed para integrações futuras.

## 8. Validação e pendências

Fonte oficial integral no pin e evidência histórica do PR #161, revisão da modlist e dossiê, fecham o comportamento estático do addon no grau declarado. Comandos e limites em [SOURCE-CATALOG-CLOSURE-2.0.0.md](SOURCE-CATALOG-CLOSURE-2.0.0.md). Nenhum teste físico executado nesta sessão: `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`. Paridade binária, composição AND/OR/negação do Create, comportamento em máquina específica, dados customizados e reload em runtime não homologados. Não inferir resultado final de roteamento a partir do predicado isolado.
