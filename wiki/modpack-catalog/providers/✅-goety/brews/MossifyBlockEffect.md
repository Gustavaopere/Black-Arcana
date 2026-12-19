# Goety 3.2.3 — `mossify_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `mossify` — efeito de bloco registrado em `BrewEffects` via construtor `MossifyBlockEffect()` com ingrediente `Items.MOSS_BLOCK`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new MossifyBlockEffect(), Items.MOSS_BLOCK);` — `BrewEffects.java` linha 333.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre `getCubePos(pPos, pAreaOfEffect + 1)` (cubo com raio `pAreaOfEffect + 1`).
  2. Para cada posição com bloco que não for `MOSS_REPLACEABLE` nem `MOSS_BLOCK`:
     - Se `COBBLESTONE`: substitui por `MOSSY_COBBLESTONE`.
     - Se `COBBLESTONE_SLAB`: substitui por `MOSSY_COBBLESTONE_SLAB` (copiando propriedades de estado).
     - Se `COBBLESTONE_STAIRS`: substitui por `MOSSY_COBBLESTONE_STAIRS`.
     - Se `COBBLESTONE_WALL`: substitui por `MOSSY_COBBLESTONE_WALL`.
     - Se `STONE_BRICKS`: substitui por `MOSSY_STONE_BRICKS`.
     - Se `STONE_BRICK_SLAB`: substitui por `MOSSY_STONE_BRICK_SLAB`.
     - Se `STONE_BRICK_STAIRS`: substitui por `MOSSY_STONE_BRICK_STAIRS`.
     - Se `STONE_BRICK_WALL`: substitui por `MOSSY_STONE_BRICK_WALL`.
  3. Se o bloco acima for `air`, tenta colocar `CaveFeatures.MOSS_PATCH_BONEMEAL` (feature configurada) na posição acima.
- **Resultado se condição falhar:** bloco não modificado.

## Efeitos primários e secundários

- **Efeito principal:** converte blocos de pedra (cobblestone, stone bricks e variantes) em `MOSSY` variantes dentro do cubo de `(pAreaOfEffect + 1)` ao redor do ponto de impacto. Se houver espaço acima, tenta gerar um musgo com ossos.
- **Efeitos secundários:** geração condicional de musgue patch usando `CaveFeatures.MOSS_PATCH_BONEMEAL` quando há ar acima do bloco.
- **Área de atuação:** cubo de raio `(pAreaOfEffect + 1)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos de pedra específicos listados acima; geração condicional de musgue.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `mossify`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.MossifyCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange(\"mossifyCost\", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `6582835` (0x643D7B).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** cubo de raio `(pAreaOfEffect + 1)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos de pedra específicos listados nas condições de substituição; geração condicional de musgue patch com `CaveFeatures.MOSS_PATCH_BONEMEAL`.
- **Dano/tipo de dano:** N/A — nenhum.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) não altera o comportamento; `pAreaOfEffect` controla o raio do cubo (+1).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.MossifyBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `MossifyBlockEffect()` → `super(\"mossify\", (Integer)BrewConfig.MossifyCost.get(), MobEffectCategory.NEUTRAL, 6582835)`; descriptor bytecode `()V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Métodos auxiliares:** `getCubePos` para geração de posições no cubo.
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `MossifyBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew).
- **Target:** blocos de pedra (cobblestone, stone bricks e variantes) dentro do cubo de raio `(pAreaOfEffect + 1)`, e tentativa de geração de musgue patch acima dos blocos.
- **Atribuição de dano/NBT:** nenhum dano; conversão de bloco e geração condicional de musgue; sem NBT próprio.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** efeito de bloco pontual; não persiste além da execução de `applyBlockEffect`.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), raio do cubo (`pAreaOfEffect + 1`), tipos de bloco afetados.
- **Authority do provider:** Goety decide custo e condições de substituição; não controla lógica de `setBlockAndUpdate` ou `CaveFeatures` do Minecraft.
- **Riscos causalmente observáveis:** alterações em registros de blocos, tags `MOSS_REPLACEABLE` ou `CaveFeatures` podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `MossifyBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/MossifyBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.MossifyBlockEffect` — construtor `()V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/MossifyBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `MossifyCost` extraído de `BrewConfig.java` linha 246.
- **Próximos testes necessários:** validação física (impacto de brew com pedra); verificar conversão cobblestone→mossy e geração condicional de musgue patch acima.