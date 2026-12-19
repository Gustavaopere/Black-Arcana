# Goety 3.2.3 — `grow_tree_block_effect`

Status: **🟡 EM CATALOGAÇÃO (classe presente no artefato, não registrada)** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `effect.goety.grow_tree` (descrição customizada em `getDescriptionId()`) — classe `GrowTreeBlockEffect` presente em `com/Polarice3/Goety/common/effects/brew/block/GrowTreeBlockEffect.class`, porém NÃO registrada em `BrewEffects.initialize()` (verificado: sem chamada de `new GrowTreeBlockEffect` em `BrewEffects.java`).
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — não há registro de efeito (catalisador/sacrifício) para esta classe.
- **Aquisição documental:** nenhuma — `GrowTreeBlockEffect` não é instanciado em `BrewEffects.initialize()`; constructor exige `Block` e `TreeGrower`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect` (verificado em `BrewEffect.java` linhas 89–91).
- **Pode persistir (linger):** sobrescreve `canLinger()` — retorna `true`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. `pLevel instanceof ServerLevel`.
  2. `blockState = pLevel.getBlockState(pPos.above())`.
  3. `this.treeGrower != null` E (`this.block.defaultBlockState().canSurvive(pLevel, pPos.above())` OU `BlockFinder.canBeReplaced(pLevel, pPos)`).
  4. Chama `this.treeGrower.growTree(serverLevel, serverLevel.getChunkSource().getGenerator(), pPos.above(), blockState, serverLevel.random)`.
- **Resultado se condição falhar:** árvore não cresce (condições de sobrevivência do bloco ou null do TreeGrower).

## Efeitos primários e secundários

- **Efeito principal:** cultiva uma árvore cujo tipo é definido pelo `Block` do construtor (ex.: bloco de árvore), usando o `TreeGrower` associado.
- **Efeitos secundários:** nenhum efeito direto no bloco/árvore além do crescimento.
- **Área de atuação:** posição acima do ponto de impacto (bloco acima do impacto).
- **Tipo de alvo:** bloco acima do impacto.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `effect.goety.grow_tree` (via override de `getDescriptionId()`); o ID padrão da superclasse não é usado.
- **Custo de alma (soul cost):** configurado via `BrewConfig.GrowTreeCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange("growTreeCost", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (passado `0` no `super(...)`).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `5914398` (0x59A0D6).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** bloco acima do ponto de impacto.
- **Tipo de alvo:** bloco acima do impacto (condição de sobrevivência/replace).
- **Dano/tipo de dano:** N/A — nenhum.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** construtor exige `Block` e `TreeGrower`; `pAmplifier`/`pAreaOfEffect` não são usados no corpo do `applyBlockEffect`.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.GrowTreeBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `GrowTreeBlockEffect(Block block, TreeGrower treeGrower)` → `super(block.getDescriptionId(), (Integer)BrewConfig.GrowTreeCost.get(), 0, MobEffectCategory.NEUTRAL, 5914398, true)`; descriptor bytecode `(Lnet/minecraft/world/level/block/Block;Lnet/minecraft/world/level/block/grower/TreeGrower;)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Método secundário:** `getDescriptionId()` sobrescrito (retorna `"effect.goety.grow_tree"`); `getDisplayName()` sobrescrito.
- **Callsites:** NENHUM — classe presente no artefato (confirmado via `jar tf` + grep em `BrewEffects.java`) mas sem instancição/registro em `BrewEffects.initialize()`.
- **Consumidor notável:** nenhum consumidor interno adicional (sem registro em nenhum mapa de `BrewEffects`).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — não usado no corpo do método.
- **Target:** bloco acima do ponto de impacto.
- **Atribuição de dano/NBT:** nenhum dano ou NBT.
- **Sincronização de rede:** cultivo é uma operação de servidor; blocos atualizados no servidor (fora do recorte).
- **Reload/descartar:** não registrada; não há estado persistente.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), bloco de destino (`Block`), `TreeGrower`.
- **Authority do provider:** Goety define bloco e TreeGrower; não controla lógica de `TreeGrower.growTree` do Minecraft.
- **Riscos causalmente observáveis:** alterações em `TreeGrower`, `canSurvive` ou `BlockFinder.canBeReplaced` podem interferir; sem registro ativo não há ponto de entrada de runtime.
- **Como localizar o ponto no código:** classe `GrowTreeBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/GrowTreeBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.GrowTreeBlockEffect` — construtor `(Lnet/minecraft/world/level/block/Block;Lnet/minecraft/world/level/block/grower/TreeGrower;)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/GrowTreeBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** não registrada em `BrewEffects` — ficha registra a classe presente e a ausência de registro; default de `GrowTreeCost` extraído de `BrewConfig.java` linha 236.
- **Próximos testes necessários:** nenhum impacto de brew possível (sem registro); registrar em caso de uso futuro descoberto por outras fontes.