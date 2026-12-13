# Arcanum in a Jar

**`apprenticecodex:arcanum_in_a_jar`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.arcanum_in_a_jar`). Interpretação funcional em português — converte material em produtos por tempo de mundo e libera o estoque em lote.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/arcanum_in_a_jar.json` produz 1 por operação. Padrão `GAG/GRG/GGG` com A = `irons_spellbooks:arcane_ingot`, G = `minecraft:glass_pane`, R = `minecraft:redstone`.

`ArcanumInAJarServerConfig` fixa os IDs ao carregar a configuração de servidor. Os padrões de `materialItemId` e `productItemId` são `minecraft:redstone` e `apprenticecodex:crystalline_arcane_shard`. Ambos devem resolver no registro de itens, com namespace e diferentes de ar. Na interação com material na mão principal, o cliente antecipa e o servidor insere uma unidade se houver capacidade. `instabuild` dispensa a redução na mão. Há limites separados de oito materiais e oito produtos.

### Conversão e retirada

`ArcanumInAJarBlockEntity.updateProduction` funciona com saldo de entrada M positivo e estoque P menor que 8. Inicia o relógio ao poder processar. Com T = `ticksPerStoredParameter`, padrão 3600 ticks (1–2147483647), converte `min(int((gameTime − início) / T), M, 8 − P)` unidades se o resultado for positivo. A divisão inteira precede a conversão para int. Cada unidade consome um material e gera um produto. Havendo trabalho, avança o início pelo número de períodos pagos, senão limpa o relógio. Pode recuperar tempo decorrido em chunk descarregado. O comparador emite P limitado a 0–8 e a luz do bloco é 8.

`useWithoutItem` exige configuração válida, sequência inativa, bloco superior sem `canOcclude` e P positivo. Para ServerPlayer solicita os avanços de retirada e, se P = 8, de carga plena **antes** da liberação. Abre `OPEN` e agenda +10 ticks. O servidor atualiza produção primeiro e, no prazo, tenta lançar todo o estoque então presente em entidades de item unitárias, no centro do bloco superior com velocidade zero. Não repete o teste de obstrução. `spawnProducts` exige produto válido e quantidade positiva, mas ignora o retorno de cada `addFreshEntity`. Portanto o débito e fechamento podem ocorrer sem entrega integral. Zerar o estoque libera capacidade para outra conversão.

### Persistência

Sem dono ou reserva individual. A atualização da entidade de bloco replica `StoredParameterCount` e `RemainingOperationCount` (limitados a 0–8), `ProgressStartGameTime`, `Dispensing` e `NextReleaseGameTime`. Saneia início futuro e prazo anômalo com `PersistentGameTimeSanitizer`. O legado `PlacedGameTime` migra para períodos completos limitados a 0–8, sem material pendente. Trocar IDs reinterpreta também quantidades salvas. Configuração inválida bloqueia interação e cancela a liberação, sem impedir por si só o cálculo numérico de produção. Ao quebrar, `getDrops` usa a entidade e contabiliza períodos completos pendentes antes de acrescentar materiais e produtos em unidades. IDs inválidos impedem esses drops extras.

Dano, alvo vivo, nível de magia, mana, recarga, duração de status e projétil próprios são N/A nesta operação de inventário.

## Interoperabilidade

A configuração do servidor fornece T e IDs. Uma perk de velocidade teria de considerar o relógio também em `getRemovalDropCounts`. Não atribuir Mastery pela abertura ou avanço. Correlacionar no máximo uma entrega confirmada por lote e posição, pois coletor e fornecedor podem divergir. Black Arcana define a política de Mastery, RPG Skill Tree controla a progressão e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [ArcanumInAJar](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/arcanuminajar/ArcanumInAJar.java) · `useItemOn(ItemStack, BlockState, Level, BlockPos, Player, InteractionHand, BlockHitResult)` · 158 → `insertMaterial`, 186 → `shrink`.
- [ArcanumInAJar](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/arcanuminajar/ArcanumInAJar.java) · `useWithoutItem(BlockState, Level, BlockPos, Player, BlockHitResult)` · 188 → `award`, 206 → `award`, 211 → `startDispenseSequence`.
- [ArcanumInAJarBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/arcanuminajar/ArcanumInAJarBlockEntity.java) · `serverTick(Level, BlockPos, BlockState, ArcanumInAJarBlockEntity)` · 48 → `updateProduction`, 117 → `spawnProducts`, 132 → `consumeStoredParameters`.
- [ArcanumInAJarBlockEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/arcanuminajar/ArcanumInAJarBlockEntity.java) · `spawnProducts(ServerLevel, int)` · 82 → `addFreshEntity`.

Cenários em `ArcanumInAJarGameTests`. Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Testar troca de IDs com saldo, relógio recuado, quebra no prazo, teto durante espera e veto ao spawn.
