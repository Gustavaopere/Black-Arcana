# Capturing · Captura

**Apothic Spawners 1.4.0** · `apothic_spawners:capturing` · encantamento e componente de efeito · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

“Captura” é o nome em `assets/apothic_spawners/lang/pt_br.json`. Leitura técnica do efeito — uma morte elegível pode acrescentar **um ovo do tipo da vítima** à coleção de drops. O ovo é um item novo, sem cópia de equipamento, UUID, dono, atributos ou NBT individual da criatura.

## Aquisição e nível efetivo

| Campo | Valor no [JSON da edição][json] |
|---|---|
| Itens | `primary_items=#minecraft:enchantable/sword`, `supported_items=#minecraft:enchantable/sharp_weapon` |
| Slot, peso e nível máximo | `mainhand`, 2, III |
| Custo de seleção | mínimo `15 + 10 × (L − 1)` (15, 25, 35), máximo 200 em todos os níveis |
| Bigorna e disponibilidade | `anvil_cost=1`. A tag `data/minecraft/tags/enchantment/non_treasure.json` inclui o encantamento com `replace=false`. |
| Efeito | `effects.apothic_spawners:capturing={}`. [ASObjects][objects] registra `CAPTURING` via `DeferredHelper.enchantmentEffect` com `Unit.CODEC` persistente. A chance vem da configuração. |

A rota base `LivingEntity.die(DamageSource)` sai por cancelamento de `CommonHooks.onLivingDeath`, remoção anterior ou estado já morto. No servidor, o fluxo de loot exige causador ausente ou `causador.killedEntity(serverLevel, vítima)` verdadeiro. Em `LivingEntity.dropAllDeathLoot(ServerLevel,DamageSource)`, o host chama `CommonHooks.onLivingDrops` depois de fechar a coleta. O teste `shouldDropLoot && RULE_DOMOBLOOT` delimita a tabela e os drops personalizados nesse método. O disparo do evento fica fora desse teste. Verificar fisicamente o resultado com a regra desligada e outros mods ativos.

1. [ASEvents.handleCapturing(LivingDropsEvent)][event] toma o causador de `DamageSource.getEntity()` e a vítima de `event.getEntity()`. Exige causador `LivingEntity`. Pode ser um mob. Não há filtro local por jogador, golpe direto, origem de spawn, distância ou categoria hostil.
2. `EnchantmentHelper.getHighestLevel(living.getWeaponItem(), ASObjects.CAPTURING)` procura o maior nível de um encantamento com esse componente. A implementação base de `LivingEntity.getWeaponItem()` lê a mão principal **na consulta**. `runIterationOnItem` parte de `DataComponents.ENCHANTMENTS` e no host usa `getAllEnchantments` quando resolve o lookup. É o componente que habilita o consumidor, sem soma de níveis ou teste adicional de slot nesse overload. Ausência do par ou vítima na [tag de exclusão](../systems/entity-selection.md) encerra antes do sorteio.
3. Uma leitura `killed.level().random.nextFloat()` deve ser **menor** que `L × ASConfig.capturingDropChance`. [Capturing Drop Chance][config] em `general` solicita 0,005 por nível, intervalo de configuração 0,001–1. Os limiares padrão são 0,5%, 1% e 1,5%. Não há clamp local do produto nem do nível lido. Com limiar ≥ 1 todo sorteio em [0, 1) passa, ainda sujeito à existência do ovo.
4. `SpawnEggItem.byId(killed.getType())` tenta a associação diferida NeoForge e depois `BY_ID`. Sem ovo, retorna. Com ovo, cria um `ItemStack` unitário e um `ItemEntity` em X/Y/Z da vítima. `getDrops().add` descarta o retorno. O host só tenta inserir os drops se o evento final permitir. A criação do item, sua entrada no mundo e sua coleta são resultados distintos.

## Estado e integração

O encantamento reside no item. O callback não cria contador, não cobra durabilidade extra e não consome recursos mágicos. Dano, projétil, raio de área, duração e cooldown próprios são N/A para este sorteio de loot. [Echoing](../stats/echoing.md) chama a tabela diretamente e não contém outro disparo explícito de `LivingDropsEvent`. O avanço [Capturado!](../systems/progression.md) observa a stack recebida na alteração do inventário e não comprova a procedência do ovo.

O construtor de `ItemEntity` usado pelo provider recebe o nível da vítima. No host, a velocidade inicial em X e Z é `0,2 × nextDouble() − 0,1` por eixo e em Y é 0,2 bloco/tick. O listener não reserva o item para o causador nem configura atraso de coleta. A vida útil vem do item, com padrão de 6.000 ticks em `IItemExtension.getEntityLifespan`, sujeito a alterações no evento de expiração. O save do host registra `Item`, `Age`, `Lifespan` e `PickupDelay`, além de `Owner` e `Thrower` quando presentes. Na coleta por jogador, `ItemEntity.playerTouch` processa `ItemEntityPickupEvent.Pre`, verifica atraso e destinatário salvo permissão explícita e tenta inserir no inventário. A inserção aceita leva ao evento `Post`. Outra pessoa pode recolher o ovo.

`ASEvents.reload` recarrega a [configuração](../systems/configuration.md) no servidor. `sync` envia a chance em `apothic_spawners:config` ao cliente. `SpawnerJEIPlugin.registerRecipes` usa `chance × 100` como informação por nível. **NÃO VERIFICADO** no pack em execução, incluindo overrides de tags, dados do encantamento e configuração efetiva. O servidor controla a resolução de loot. `LivingDropsEvent` é API observável, enquanto `Collection.add` é uma chamada interna. O nível lido e o limiar antes de `fcmpg` são candidatos técnicos para uma perk de chance. A opção de configuração é global. Uma futura leitura pelo Black Arcana deveria confirmar o resultado e a autoria uma única vez por morte, sem novo sorteio, crédito cumulativo por drop/avanço ou duplicação de XP. RPG Skill Tree decide perk e Mastery, Enshrouded apenas apresenta.

## Evidência e QA

No JAR, `ASObjects.<clinit>@50` registra o efeito. `ASEvents.handleCapturing` resolve o nível em `@28–34`, filtra a tag em `@44–57`, sorteia e compara em `@65–87`, busca o ovo em `@94` e solicita a adição em `@145`. `ASConfig.load@56–66` contém os parâmetros. No host mapeado, `LivingEntity.dropAllDeathLoot@36/93` separa gamerule e evento. [Reprodução e escopo](../EXACT-1.4.0-N2-SCOPE.md) · [Evidência](../EXACT-1.4.0-N2-EVIDENCE.json).

Testar em servidor mortes indiretas com troca de mão, mob causador, tag recarregada, tipo sem ovo, nível acima do padrão, cancelamento, Echoing e titularidade em multiplayer. `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.

Para conferir as chamadas, defina `JAR` com o caminho da distribuição 1.4.0 e execute o comando abaixo.

```bash
javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.ASEvents' 'dev.shadowsoffire.apothic_spawners.ASConfig' 'dev.shadowsoffire.apothic_spawners.ASObjects'
```

[json]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/resources/data/apothic_spawners/enchantment/capturing.json
[objects]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASObjects.java#L27-L33
[event]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASEvents.java#L67-L85
[config]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASConfig.java#L33-L54
