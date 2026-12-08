# Generation Constraint Gates

**✅ Contrato técnico estático — seleção condicional e comportamento de GameStages no contexto nativo.**

## Identidade e proveniência

Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte release 7dd7cec26830074f1745529eb8f1f533092733d0; JAR previamente identificado SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist publicada ainda declara 8.8.0 (SHA-1 1e4837fcaf24fe73dba1082656736d872690b303). Sem nova prova binária ou instalação atual reconciliada. `Constraints`, `GenContext`, `GameStagesCompat`, `TieredDynamicRegistry`; não é spell ou nova entrada de loot. Escopo explícito do filtro consumido por GemRegistry.getRandomItem, sem afirmar que todas as rotas de geração chamam esse filtro.

## Ativação, parâmetros e comportamento

Constraints.CODEC: quatro campos opcionais, defaults vazios: tiers (set WorldTier.CODEC), dimensions (set Level.RESOURCE_KEY_CODEC), biomes (homogeneousList BIOME), stages (set de strings comprimento 1..256). EMPTY contém os quatro vazios. test(GenContext) retorna false se tier ou dimensão não vazios e sem correspondência, ou biomas não vazio sem correspondência. Caso contrário retorna stages vazio OU qualquer stage do filtro presente em ctx.stages(). Portanto AND entre dimensões de restrição, OR dentro de cada conjunto. Não confundir filtro de elegibilidade com peso aleatório.

GenContext.forPlayerAtPos usa tier e luck do player, dimensão e bioma na posição fornecida, stages de GameStagesCompat.getStages. forPlayer usa posição própria; forLoot seleciona primeiro Player de THIS_ENTITY, ATTACKING_ENTITY, DIRECT_ATTACKING_ENTITY, LAST_DAMAGE_PLAYER, nessa ordem; sem player retorna null. Para loot usa RNG e luck do LootContext, dimensão do level do loot e bioma na posição do player. standalone recebe RNG/tier/luck/level/posição e stages vazio; dummy usa HAVEN, luck 0, OVERWORLD, PLAINS e stages vazio.

GameStagesCompat.getStages retorna Set.of() se mod ausente e Inner.getStages (também Set.of(), TODO) se presente. Logo stages não vazio falha para todos esses produtores nativos, independentemente de STAGES_LOADED, nesta fonte. Um contexto explicitamente construído por terceiro com stages não vazio não está sujeito à mesma impossibilidade. Separadamente hasStage retorna !STAGES_LOADED OU stages.isEmpty OU Inner.hasStage (false nesta fonte); não é equivalente a Constraints.test. IStaged documenta null/empty com semântica incompatível com hasStage: não presumir contrato de null (com mod carregado, stages.isEmpty pode falhar) nem que empty significa nunca disponível.

## Consumidor, targeting e custos

GemRegistry.getRandomItem(ctx) chama Constraints.eval(ctx); TieredDynamicRegistry.getRandomItem(ctx, Predicate...) filtra registry, aplica wrap(tier,luck) e WeightedRandom; sem candidato retorna null. createRandomGemStack devolve ItemStack.EMPTY se null, senão Purity.random e gem.toStack (clamp ao mínimo). O overload com Set de pool tem fallback aleatório de pool/registry quando seleção ponderada retorna null, não equivale ao overload predicado. Não inferir bloqueio universal de toda rota que cria gemas. Alvo do gate é candidato do registry em relação ao contexto; não uma entidade atingida, dano, área, custo, duração ou cooldown próprios. Resultado binário da elegibilidade, não alteração de peso, recurso, tier ou estágios do player.

## Integração e validação

Perks não devem assumir GameStages funcional por presença do compat ou contornar predicados com overload de pool. Authority do contexto e filtro nativos; sem escrita de stages, alteração de loot ou hook externo. `NO_MUTATION / NOT_VERIFIED / NOT_TESTED`. [Dossiê e reprodução](../EVIDENCE-8.9.0-GEM-OVERLAYS-AND-GENERATION-GATES.md).

## Versão declarada 8.8.0 — contrato estático ativo

Constraints, GenContext, TieredDynamicRegistry e GameStagesCompat com corpos iguais no dossiê EVIDENCE-8.9.0-GEM-OVERLAYS-AND-GENERATION-GATES.md; gate de estágio permanece stub; condições de reload Placebo 9.9.2 delimitadas. Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Prova `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; histórico 8.9.0 preservado em `baef61e`. Não promove equivalência binária, hook mutador nem QA física. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
