# Goety 3.2.3 — `pruning_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `pruning` — efeito de bloco registrado em `BrewEffects` via construtor `PruningBlockEffect(int soulCost)` com ingrediente `Items.STONE_HOE`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new PruningBlockEffect((Integer)BrewConfig.PruningCost.get()), Items.STONE_HOE);` — `BrewEffects.java` linha 359.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre `getCubePos(pPos, pAreaOfEffect + 2)` (cubo com raio `pAreaOfEffect + 2`).
  2. Para cada posição:
     - Se o bloco for um `LeavesBlock`, é `BlockTags.LEAVES`, ou `WebBlock`, ou `Blocks.AIR`:
       - Se `GameRules.RULE_DOBLOCKDROPS && !restoringBlockSnapshots`: cria um `ItemEntity` com delay de pick-up e adiciona como fresh entity.
       - Se `pAmplifier > 0`: remove o bloco (destrói).
     - Senão: destrói o bloco (`serverLevel.destroyBlock(blockPos, true, pSource)`).
- **Resultado se condição falhar:** bloco não processado (não é `BonemealableBlock`, não é alvo válido ou nível não é servidor).

## Efeitos primários e secundários

- **Efeito principal:** remove blocos de folha (LeavesBlock, WebBlock, etc.) e cria entidades `ItemEntity` com delay de pick-up; para `pAmplifier>0` destrói o bloco.
- **Efeitos secundários:** cria entidade do tipo `ItemEntity` com posição aleatória dentro do cubo; para `pAmplifier>0` adiciona item stack reduzido em 1.
- **Área de atuação:** cubo de raio `(pAreaOfEffect + 2)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos acima do impacto que podem ser substituídos ou são ar.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `pruning`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.PruningCost.get()` — default **10** (range [1, Integer.MAX_VALUE], `.defineInRange(\"pruningCost\", 10, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor com apenas soulCost).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `3820582` (0x476B02).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** cubo de raio `(pAreaOfEffect + 2)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos acima do impacto (condição de sobrevivência/replace).
- **Dano/tipo de dano:** N/A — nenhum.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla se destruir ou criar entidades; `pAreaOfEffect` controla raio do cubo (+2).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.PruningBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `PruningBlockEffect(int soulCost)` → `super("pruning", soulCost, MobEffectCategory.NEUTRAL, 3820582)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Métodos auxiliares:** `getCubePos` para geração de posições no cubo.
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `PruningBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew).
- **Target:** blocos acima do impacto (condição de sobrevivência/replace).
- **Atribuição de dano/NBT:** nenhum dano; cura entidades qualificadas via `addFreshEntity`; sem NBT próprio.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** efeito de bloco pontual; não persiste além da execução de `applyBlockEffect`.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), raio do cubo (`pAreaOfEffect + 2`), validade de `getBlockState`/`canSurvive`.
- **Authority do provider:** Goety decide custo e condições de remoção/criacao; não controla lógica de `TreeGrower.growTree` do Minecraft.
- **Riscos causally observáveis:** alterações em `getCubePos`, `canSurvive` ou `BlockFinder.canBeReplaced` podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `PruningBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/PruningBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.PruningBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/PruningBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `PruningCost` extraído de `BrewConfig.java` linha 257.
- **Próximos testes necessários:** validação física (impacto de brew com folhas); verificar remoção de blocos e criação de entidades.
