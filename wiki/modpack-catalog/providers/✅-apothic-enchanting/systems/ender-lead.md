# Ender Lead — captura, transporte e alteração de spawner

**Estado:** contrato técnico N2 de fonte delimitada; `technical_perk_dossier: 1`. Hook mutador `NOT_VERIFIED`; QA físico `NOT_TESTED`; `NO_MUTATION`. As três variantes pertencem a esta família de itens; não são três magias Black Arcana. A ficha não concede homologação de runtime por si só.

## 1. Identidade e proveniência

Apothic Enchanting **1.6.2**, Minecraft 1.21.1 / NeoForge / Java 21. Artefato de referência `ApothicEnchanting-1.21.1-1.6.2.jar`, SHA-1 físico histórico **`2623af251d3ddeae1d8e710afa76afe753834bab`**. Fonte oficial `Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`. Isso delimita os métodos examinados; não prova equivalência integral source↔JAR, configuração implantada ou execução física. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md) · [evidência estruturada](../EXACT-1.6.2-N2-EVIDENCE.json) · [proveniência](../EVIDENCE-AND-PROVENANCE.md).

Owner de implementação: `dev.shadowsoffire.apothic_enchanting.objects.EnderLeadItem extends Item`. Registros no namespace `apothic_enchanting`: `flimsy_ender_lead`, `ender_lead` e `occult_ender_lead`; enum interno `Type.FLIMSY`, `NORMAL`, `REINFORCED`, respectivamente. Nenhuma variante registra cast, escola, ritual, mana ou cooldown próprios ([classe][lead], [itens][items]).

## 2. Ativação e condições

**Captura por interação com entidade:** `interactLivingEntity(ItemStack,Player,LivingEntity,InteractionHand)` exige `canLeash(target)` e item sem `LEASHED_ENTITY_TYPE`. `canLeash(Entity)` exige **Mob vivo**, não removido, não passageiro, tipo serializável, fora de `Tags.EntityTypes.BOSSES` e `Tags.EntityTypes.CAPTURING_NOT_SUPPORTED`, mais o predicado da variante. FLIMSY aceita `Animal`, `AmbientCreature` ou `WaterAnimal`; NORMAL/REINFORCED aceitam `Mob`. Os comentários “all entities” não ampliam esse filtro para jogadores ou qualquer Entity ([captura][capture], [variantes][variants]).

No servidor lógico, somente `target.save(tag)==true` permite armazenar dados/tipo/nome e depois `target.discard()`. Som e `InteractionResult.sidedSuccess` são solicitados quando os gates externos passam, mesmo se `save` retornar false; resposta de interação não comprova captura concluída. O código não tem teste próprio de dono, tame, equipe, permissão de região, alvo com passageiros, distância ou linha de visão. A exclusão `isPassenger()` trata o alvo montado, não um veículo que carrega outros ([captura][capture]).

`ApothEnchEvents.captureMobs(PlayerInteractEvent.EntityInteract)` encaminha Ender Lead + alvo LivingEntity ao mesmo método, inclusive para mobs que não chamariam a interação do item, como aldeões. Se o resultado consome a ação, cancela o evento e fixa esse resultado. Listener sem prioridade explícita, registrado no bus de gameplay no common setup; ele não implementa uma segunda captura independente ([evento][event], [registro do evento][event-init]).

**Uso em bloco:** `useOn(UseOnContext)` retorna PASS se falta o componente de tipo. Com tipo presente, lê bloco, face, jogador e mão, solicita som; fora de `ServerLevel` retorna SUCCESS sem efetuar a mutação. No servidor, REINFORCED sobre qualquer block entity que implemente `Spawner` segue o ramo de conversão; as demais combinações seguem liberação de entidade. `ctx.getPlayer()` é usado sem guarda própria de null, inclusive no som; não afirmar compatibilidade com um chamador sem jogador ([uso][use]).

## 3. Efeitos primários e secundários

| Caminho | Ordem observada no source | Limite causal |
|---|---|---|
| Capturar | Salvar NBT → gravar `ENTITY_DATA`, tipo e nome no stack → descartar o mob | Só servidor e save aceito. Não cobra durabilidade aqui; não cria owner Black Arcana nem leash vanilla. |
| Liberar | Escolher posição → copiar NBT e substituir `id` pelo tipo registrado → `EntityType.loadEntityRecursive` → tentar inserir entidade(s) → game event → solicitar 1 de durabilidade → remover os três componentes | Mesmo carregamento null não impede a cobrança/limpeza posteriores. `addFreshEntity` não tem seu booleano testado. Não há rollback ou resultado de sucesso retornado por entidade ([liberação][release]). |
| Converter spawner | REINFORCED + `Spawner` → testar blacklist → `setEntityId(type,random)` → `sendBlockUpdated(...,3)` → `BLOCK_CHANGE` → solicitar 1 de durabilidade → limpar componentes | Blacklist retorna FAIL antes dessas escritas; som já foi solicitado. Copia **tipo**, não NBT completo, atributos ou owner do mob capturado ([spawner][spawner]). |

Na liberação, bloco clicado com collision shape vazio usa sua posição; caso contrário usa o bloco adjacente à face clicada. O root é posicionado em `(x+0,5, y, z+0,5)`, yaw/pitch **0/0**. Não há busca própria de chão, caixa livre, fluido seguro, claim ou dimensão permitida. A lambda percorre `getSelfAndPassengers()`, mas usa a variável externa **`entity`**, não o parâmetro `ent`, tanto em `absMoveTo` quanto em `addFreshEntity`: a intenção de restaurar uma árvore completa de passageiros não substitui essa expressão literal. Não concluir duplicação ou restauração correta sem prova do host e QA ([liberação][release]).

Som `ENDERMAN_TELEPORT`, categoria AMBIENT, volume/pitch 1/1; liberação também emite `ENTITY_PLACE`. Nome, tooltip e brilho são apresentação: tipo presente produz foil; nome usa componente salvo ou descrição do tipo, com cor por `MobCategory` e fallback branco para categorias não listadas. `isEnchantable` retorna false. Nenhum desses sinais comprova spawn ou conversão bem-sucedidos ([apresentação][presentation]).

## 4. Parâmetros, custos e receitas

| Variante | Filtro adicional | Stack / durabilidade declarada | Uso especial |
|---|---|---|---|
| Flimsy | Animal, AmbientCreature ou WaterAnimal | 1 / 8 | Captura e liberação |
| Normal | Mob | 1 / 64 | Captura e liberação |
| Occult / REINFORCED | Mob | 1 / 1024, com `DataComponents.UNBREAKABLE = new Unbreakable(true)` | Também altera spawner |

Liberação e conversão solicitam `hurtAndBreak(1,player,slotDaMão)`; captura não chama esse método. O Occult tem simultaneamente durabilidade nominal e componente unbreakable: não tratá-lo como 1024 usos consumíveis nem inferir desgaste efetivo ignorando o host. Mana, XP, cooldown, chance aleatória de captura, cast time, duração máxima de armazenamento e limite espacial próprio são **N/A nesta classe**, pois não são definidos. A escolha de RNG no spawner pertence ao contrato `Spawner`, não a uma chance de captura ([itens][items], [uso][use]).

Receitas exatas do pin, uma unidade de output cada; overrides do pack não capturados:

| Receita / tipo | Entrada | Requisitos Eterna / Quanta / Arcana |
|---|---|---|
| `flimsy_ender_lead`, shapeless | `c:ender_pearls` + `minecraft:lead` + `minecraft:gold_ingot` | N/A: crafting comum ([receita Flimsy][recipe-flimsy]) |
| `infusion/ender_lead`, `apothic_enchanting:infusion` | Flimsy Ender Lead | mínimos **45 / 25 / 40**; máximos **−1 / −1 / −1**, sentinelas de ausência de teto ([receita Normal][recipe-normal]) |
| `infusion/occult_ender_lead`, `apothic_enchanting:infusion` | Normal Ender Lead cujo componente `leashed_entity_type` corresponde a `minecraft:witch` | mínimos **75 / 85 / 60**; máximos **−1 / −1 / 85**, portanto Arcana entre **60 e 85 inclusive** ([receita Occult][recipe-occult]) |

`InfusionRecipe.matches` aplica mínimos inclusivos e rejeita valor superior a cada máximo ativo; −1 não é um teto negativo. As duas infusões usam **`infusion`**, não `keep_nbt_infusion`: `InfusionRecipe.assemble` devolve cópia do output declarado, sem copiar o component patch da entrada. Assim, as receitas não prometem conservar a entidade capturada nem o desgaste do lead de entrada; o requisito de witch é um teste de componente da entrada. Não restaurar esse NBT paralelamente em um adapter. Custo/seleção/settlement da mesa continuam na família de infusão do provider ([matching e output][infusion], [alternativa keep-NBT][keep-nbt]).

## 5. Grafo técnico, targeting e consumidores

`Ench.Items` → três `EnderLeadItem(properties,Type)`; `ApothicEnchanting.init` → `ApothEnchEvents` → `captureMobs` → `interactLivingEntity` → `canLeash`/`Type.test`. Uso de bloco → `useOn` → ramo `Spawner` ou `EntityType.loadEntityRecursive`/inserção. Estado exibido por `appendHoverText`, `getName`, `isFoil`; componente de tipo é o teste real de ocupação em `containsEntity`, independentemente de `ENTITY_DATA` estar vazio ([classe][lead], [evento][event]).

O blacklist de conversão é **`apothic_spawners:blacklisted_from_spawners`**, declarado em `Ench.Tags.BLACKLISTED_FROM_SPAWNERS`. É um contrato de tag externo e recarregável, não uma lista hardcoded de espécies neste item; não confundir com os dois gates de captura NeoForge. Sem valores de tag efetivos, não afirmar que todo mob capturável é conversível em spawner ([tag][tag], [spawner][spawner]).

## 6. Autoria, estado, persistência e cleanup

O estado acompanha o **ItemStack**: `DataComponents.ENTITY_DATA` contém `CustomData` do save do alvo; `apothic_enchanting:leashed_entity_type` tem codec de registry e stream codec sincronizado; `leashed_entity_name` tem codec persistente e sincronização de Component. A restauração usa o tipo desse componente para reescrever o `id` no NBT. O item não mantém campo de jogador captor, posse exclusiva, dimensão original, timer ou ledger separado; nomes/ownership internos que o mob salva continuam sujeitos à serialização do host e dos addons ([componentes][components], [captura][capture], [liberação][release]).

A captura só descarta após gravar os três componentes. Liberação/conversão removem **tipo, nome e ENTITY_DATA** depois de seus efeitos; no ramo de liberação essa limpeza também ocorre se o load retorna null ou uma tentativa de spawn não é aceita. Enquanto retido no stack, não há tick de entidade dessa família, autoexpiração ou rotina própria que solte o mob ao perder/destruir o item. Não presumir cleanup de NBT, passageiros, UUIDs, pets de outro jogador, logout ou troca de dimensão por fora das operações citadas. Persistência declarada de componentes é prova de formato estático, não teste de save/reload do pack.

## 7. Interoperabilidade e matriz para perks

`API_OBSERVADA` descreve uma superfície real, sem homologar sua mutação. Apothic Enchanting mantém captura, NBT, descarte, liberação, conversão e cobrança. Minecraft/NeoForge mantêm interação, serialização, inserção, durabilidade e contrato Spawner. Black Arcana mantém sua própria política de mundo e não intercepta automaticamente essas chamadas.

| Eixo | Superfície real | Estado / limite |
|---|---|---|
| Elegibilidade | `canLeash(Entity)` público e `Type.test(Entity)` | `API_OBSERVADA`; override ou alteração por perk `NOT_VERIFIED`. Não ignorar bosses, capturing-not-supported, serialização, vida ou estado montado. |
| Input/posse | Componentes persistentes e `interactLivingEntity` público | `NOT_VERIFIED` para adapter; tipo/nome/NBT não são autorização de captura de pets nem prova de transação concluída. |
| Capacidade/alcance/tempo | Uma entidade retida pelo componente de tipo; nenhuma coleção, raio ou prazo próprios | Alteração de capacidade ou range **N/A como setter nativo**; não fabricar cargas, aura, limite de duração ou cooldown de cast. |
| Custo/resistência do item | Propriedades de registro e `hurtAndBreak(1,...)` nos ramos citados | `API_OBSERVADA`; fórmula de desgaste particular por perk `NOT_VERIFIED`. Respeitar unbreakable e composição do host, sem segunda cobrança. |
| Liberação e spawner | `useOn`, `Spawner.setEntityId`, tag blacklist, load/inserção | `WORLD_AFFECTED`; hook mutador `NOT_VERIFIED`. Captura/descarte, spawn e edição de bloco exigem política e estado final válidos; sem segundo spawn ou cópia de dados. |
| Receitas/estatísticas | JSONs de crafting/infusão e `InfusionRecipe.matches/assemble` | `API_OBSERVADA` para datapack/provider; valores implantados e alteração de perks `NOT_VERIFIED`. Eterna/Quanta/Arcana não viram recursos Black Arcana. |
| Dano, cast e Mastery | Nenhum dano direto, escola, projétil, cast token ou callback de progresso próprios | **N/A** nesta família. Som, sidedSuccess, game event e remoção de componentes não são ações independentes para crédito de Mastery. |

## 8. Validação e pendências

Inspeção estática do source oficial fixado: registro das três variantes; todos os métodos de `EnderLeadItem`; listener `captureMobs`; componentes; tag externa; três receitas; matching e montagem da infusão. Não houve execução do provider, cópia de implementação/assets ou alteração de runtime. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED` permanecem independentes da documentação N2.

QA pendente: capturas que passam/falham no save; clientes/servidor dedicado; aldeões, bosses, tags alteradas, custom MobCategory, mobs montados e com passageiros; NBT/UUID/ownership de pets; mão principal/secundária; alvo que não pode serializar; load null e spawn recusado; colisão/fluido/destino/claims; spawner blacklist e atualização de bloco; item unbreakable/creative/quebra; reload, morte, perda do stack, troca de dimensão e upgrade das receitas com entidade armazenada. Re-gate imediatamente antes da mutação final do mundo em qualquer integração futura. Nenhuma dessas condições foi certificada fisicamente nesta ficha.

[lead]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/EnderLeadItem.java#L43-L217
[capture]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/EnderLeadItem.java#L52-L77
[variants]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/EnderLeadItem.java#L200-L215
[use]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/EnderLeadItem.java#L79-L145
[spawner]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/EnderLeadItem.java#L99-L112
[release]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/EnderLeadItem.java#L113-L143
[presentation]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/EnderLeadItem.java#L147-L198
[event]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L355-L367
[event-init]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothicEnchanting.java#L84-L89
[items]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L477-L485
[components]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L240-L252
[tag]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L537-L546
[recipe-flimsy]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/recipe/flimsy_ender_lead.json#L1-L20
[recipe-normal]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/infusion/ender_lead.json#L1-L20
[recipe-occult]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/infusion/occult_ender_lead.json#L1-L24
[infusion]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/infusion/InfusionRecipe.java#L47-L79
[keep-nbt]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/infusion/KeepNBTInfusionRecipe.java#L17-L27
