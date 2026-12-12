# Affix Blacklist — política de exclusão do pool de afixos

**✅ Contrato técnico estático — 2.0.2.** `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `STATIC_TECHNICAL_CATALOG_ONLY`, `NO_MUTATION`, `NOT_VERIFIED`, `NOT_TESTED`.

## 1. Identidade e proveniência

Provider Apothic Compat (Apothic Category Compat no distribuidor), mod ID `apothic_compat`, versão 2.0.2, Minecraft 1.21.1, NeoForge 21.1.250 declarado na modlist #001, Java 21. JAR declarado `apothic_compat-2.0.2.jar`, SHA-1 físico histórico `868506b8367be2c155acde0ef186b5a3e6ba8db9`; SHA-256 informado pelo asset da release `eaee4ee2be65b95fe10ee749dc2d023b90fb63338825f5ba0b697124f42295de`. Fonte oficial imutável `Nightwielder23/apothic-category-compat@cebf69a37f8c6573fc0c0295e627f4636e7bd026`; host declarado Apotheosis 8.8.0, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. [Proveniência, inventário e reprodução](SOURCE-CATALOG-CLOSURE-2.0.2.md). Nenhuma igualdade binária fonte/JAR local é alegada.

Identidade funcional: chave `affix_blacklist` de `config/apothic_compat-common.toml`. Não há registry ID próprio de afixo, item ou spell; a chave seleciona IDs de afixos do host. Resumo interpretativo: restringe o pool de candidatos para novas seleções, preservando o registry de afixos.

## 2. Ativação e condições

- `ApothicCompat#ApothicCompat()` registra a instância no NeoForge EVENT_BUS. `onServerStarted(ServerStartedEvent):void` e `onDatapackSync(OnDatapackSyncEvent):void` chamam `ApothicCompatConfig.loadAffixBlacklist():int`; no segundo evento apenas quando `getPlayer()==null`. Sync individual não reaplica.
- `onRegisterCommands(RegisterCommandsEvent):void` chama `ReloadCommand.register(CommandDispatcher<CommandSourceStack>):void`. Raiz `/apothiccompat reload` e alias `/ac reload` exigem permissão 2. O alias redireciona à mesma raiz. Não são dois objetos. Handler executa `ApothicCompatConfig.reload():ReloadResult`, envia mensagem via sendSuccess com broadcast=true e retorna count ao Brigadier. Não recarrega o data map.
- `loadAffixBlacklist()` resolve FMLPaths.CONFIGDIR + FILE_NAME, cria o arquivo default se inexistente (falhas I/O registradas), carrega NightConfig síncrono, lê a chave, envia conjunto ao filtro e chama apply. Exceção de leitura é registrada e a seleção fica vazia; ParsingException com mensagem contendo "Not enough data available" é tolerada pelo loader; outras são propagadas ao catch externo. Não alegar recuperação integral de qualquer TOML inválido.

## 3. Efeito e resolução causal

`AffixBlacklist.setBlacklist(Set<ResourceLocation>):void`: null vira conjunto vazio, caso contrário cópia imutável. `apply():int` retorna 0 se lista vazia ou registry vazio (sem substituir pool). Obtém `AffixRegistry.INSTANCE.getValues()`; para cada affix, lê `id()`; se selecionado, registra ID distinto em matched e omite; caso contrário agrupa por `affix.definition().type()` o holder obtido com `AffixRegistry.INSTANCE.holder(affix)`. Throwable por elemento é capturado, logado e o elemento defeituoso pode ficar fora do pool; IDs não encontrados geram aviso. Constrói ImmutableMultimap, obtém `AffixRegistry.class.getDeclaredField("byType")`, habilita acesso e substitui o campo da instância. ReflectiveOperationException ou RuntimeException nessa operação retorna 0 com aviso; sucesso retorna tamanho de matched (não quantidade de entradas da configuração). Não altera registry, holders existentes, componentes de stacks ou o efeito de um afixo já armazenado.

Host 8.8.0 comprovado na fonte: `AffixRegistry.byType:Multimap<AffixType,DynamicHolder<Affix>>` privado não final; `beginReload(ReloadType)` esvazia, `onReload(ReloadType)` reconstrói a partir de registry.values; `getTypeMap()` devolve byType. `AffixHelper.byType(AffixType):Collection<DynamicHolder<Affix>>` consulta esse mapa; `LootController.getAvailableAffixes(ItemStack,LootRarity,AffixType):Stream<DynamicHolder<Affix>>` filtra candidatos pela categoria, canApplyTo e compatibilidade com afixos da stack. Este caminho perde os IDs selecionados; não implica bloqueio de toda atribuição direta de afixos por terceiros, de operações que não consultam o mapa, ou alteração de dados de affixos existentes. `AffixHelper.getAffixes(ItemStack)`/getAffixesImpl resolve componentes da stack e holders vinculados, não o pool byType; continua sujeito a categoria/raridade e canApplyTo.

## 4. Parâmetros, targeting, custos e limites

Default `[]`; array de strings convertido via ResourceLocation.tryParse; entradas não string/invalidáveis ignoradas com aviso; LinkedHashSet elimina duplicatas. Ausente ou tipo diferente de lista produz vazio. Sem máximo explícito, nível, potência, RNG próprio, raio, alcance, duração, dano, cura, status ou projétil. Alvo é o conjunto global de candidatos do host por ID e AffixType, não jogador, entidade ou área. Sem mana, charges, cooldown ou custo de item próprio; comando administrativo, não perk. Complexidade de construção proporcional ao número de afixos carregados e IDs configurados.

`reload():ReloadResult` calcula mtime em ms (erro -1) e `Arrays.hashCode(Files.readAllBytes(path))` int (erro 0). Se snapshot previamente capturado, mtime e hash iguais, retorna mensagem de ausência de mudança e **lastAppliedBlacklist.size()**, não matched.size(): IDs desconhecidos podem inflar o retorno do no-op; colisões de hash não provam igualdade byte a byte. Caso contrário, guarda seleção anterior, aplica, calcula added/removed por diferenças direcionais entre conjuntos, armazena mtime/hash e flag e retorna disabled. `loadAffixBlacklist()` atualiza lastAppliedBlacklist antes de apply, inclusive se falhar; o snapshot mtime/hash é atualizado apenas por reload. Portanto retorno não é confirmação universal de efeito. `ReloadResult(String message,int count)` é record auxiliar.

## 5. Grafo e consumidores

- [ApothicCompat.java](https://github.com/Nightwielder23/apothic-category-compat/blob/cebf69a37f8c6573fc0c0295e627f4636e7bd026/src/main/java/com/nightwielder/apothiccompat/ApothicCompat.java): constructor, onRegisterCommands, onServerStarted, onDatapackSync.
- [ApothicCompatConfig.java](https://github.com/Nightwielder23/apothic-category-compat/blob/cebf69a37f8c6573fc0c0295e627f4636e7bd026/src/main/java/com/nightwielder/apothiccompat/config/ApothicCompatConfig.java): loadAffixBlacklist, reload, reloadMessage, countMissing, readAffixBlacklist, loadTolerant, ensureDefaultFile, fileMtime, fileHash; FILE_NAME, DEFAULT_CONTENTS, lastFileHash, lastFileMtime, reloadStateCaptured, lastAppliedBlacklist.
- [ReloadCommand.java](https://github.com/Nightwielder23/apothic-category-compat/blob/cebf69a37f8c6573fc0c0295e627f4636e7bd026/src/main/java/com/nightwielder/apothiccompat/command/ReloadCommand.java): register, buildRoot(String):LiteralArgumentBuilder<CommandSourceStack>.
- [AffixBlacklist.java](https://github.com/Nightwielder23/apothic-category-compat/blob/cebf69a37f8c6573fc0c0295e627f4636e7bd026/src/main/java/com/nightwielder/apothiccompat/compat/AffixBlacklist.java): setBlacklist, apply, blacklist, BY_TYPE_FIELD.
- Host: [AffixRegistry.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AffixRegistry.java), [AffixHelper.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AffixHelper.java), [LootController.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/LootController.java).

## 6. Autoria, estado e persistência

Arquivo global do servidor e campos estáticos em memória, sem owner/caster, NBT ou pacote próprio. Reaplicação no início do servidor e sync completo. Transição não vazio→vazio por comando **não restaura** pool já filtrado, pois apply retorna cedo. Uma reconstrução normal do host (beginReload/onReload) restaura mapa original antes de uma eventual reaplicação vazia. Config inválida também pode produzir seleção vazia sem restaurar mapa anterior. Ordem real de eventos, sincronização entre threads, configuração instalada e resultado da reflexão no JAR físico não testados. O campo e sua assinatura são comprovados na fonte exata 8.8.0, não no binário.

## 7. Interoperabilidade

Pontos observáveis: chave TOML, lifecycle, getTypeMap, getAvailableAffixes. CONFIG_NATIVE global administrativo não é autorização por jogador. Reflexão em byType é detalhe privado, proibida como hook de perk; alteração de candidato pode afetar todas as fontes que usam o pool. Perks não devem reaplicar filtro em on-hit, substituir registry ou duplicar geração. Dano/alcance/área/projétil/tempo/custos/summons/mundo: N/A para este filtro; alterações nos afixos efetivos são autoridade do host. Black Arcana, RPG Skill Tree e Enshrouded preservam autoridades próprias. Sem hook mutador homologado: NO_MUTATION/fail-closed.

## 8. Validação

Blobs e comandos reproduzíveis na [prova de fechamento](SOURCE-CATALOG-CLOSURE-2.0.2.md); [evidência histórica](EVIDENCE-AND-PROVENANCE.md) e [inventário](DATA-MAP-AND-AFFIX-BLACKLIST.md) reutilizados. QA futura de nível 3: filtro com IDs válidos/desconhecidos, transições para vazio, no-op, reload normal, falha reflexiva, itens existentes e concorrência. Nenhuma QA física, mutação externa ou compatibilidade binária aprovada.
