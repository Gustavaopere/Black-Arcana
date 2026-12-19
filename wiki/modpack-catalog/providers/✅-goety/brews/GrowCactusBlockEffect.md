# Goety 3.2.3 — `grow_cactus_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `grow_cactus` — efeito de bloco registrado em `BrewEffects` via construtor `GrowCactusBlockEffect(int soulCost)` com ingrediente `Items.CACTUS`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new GrowCactusBlockEffect((Integer)BrewConfig.GrowCactusCost.get()), Items.CACTUS);` — `BrewEffects.java` linha 327.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Verifica se `Blocks.CACTUS.defaultBlockState().canSurvive(pLevel, pPos.above())`.
  2. Para cada incremento `i` de `0` até `pAmplifier + 2`:
     - Calcula `blockPos = pPos.offset(0, i + 1, 0)`.
     - Se `pLevel.getBlockState(blockPos).isAir() || BlockFinder.canBeReplaced(pLevel, blockPos)`, substitui por `Blocks.CACTUS.defaultBlockState()`.
- **Resultado se condição falhar:** bloco não cresce.

## Efeitos primários e secundários

- **Efeito principal:** cresce cactos acima da posição de impacto conforme `pAmplifier + 2` incrementos, desde que haja espaço e permita substituição.
- **Efeitos secundários:** nenhum efeito direto em entidades; apenas crescimento de blocos.
- **Área de atuação:** verticalmente acima da posição de impacto (até `pAmplifier + 2` blocos).
- **Tipo de alvo:** blocos de cacto (`Blocks.CACTUS`) e espaço vazio/permitido para crescimento.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `grow_cactus`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.GrowCactusCost.get()` — default **10** (range [1, Integer.MAX_VALUE], `.defineInRange("growCactusCost", 10, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor com apenas soulCost, sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `6592562` (0x647D42).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** verticalmente acima da posição de impacto (até `pAmplifier + 2` blocos).
- **Tipo de alvo:** blocos de cacto e espaço vazio/permitido para crescimento.
- **Dano/tipo de dano:** N/A — nenhum.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla número de crescimento (até `pAmplifier + 2` cactos); `pAreaOfEffect` não é usado (não é esfera, é vertical).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.GrowCactusBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `GrowCactusBlockEffect(int soulCost)` → `super("grow_cactus", soulCost, MobEffectCategory.NEUTRAL, 6592562)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Método secundário:** `applyEntityEffect(LivingEntity, @Nullable Entity, int)` — não implementado (herda comportamento padrão).
- **Callsites:** registro em `BrewEffects.initialize()` (linha 327); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `GrowCactusBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — passado para `applyBlockEffect`.
- **Target:** blocos de cacto e espaço vazio/permitido para crescimento acima da posição de impacto.
- **Atribuição de dano/NBT:** nenhum dano; apenas substituição de blocos.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** efeito de bloco pontual; não persiste além da execução de `applyBlockEffect`.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), número de crescimento (`pAmplifier + 2`), validade de crescimento (`canSurvive`).
- **Authority do provider:** Goety decide custo e condições de crescimento; não controla lógica de crescimento de cactos do Minecraft.
- **Riscos causalmente observáveis:** alterações em `canSurvive` ou condições de espaço podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `GrowCactusBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/GrowCactusBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.GrowCactusBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/GrowCactusBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `GrowCactusCost` extraído de `BrewConfig.java` linha 232.
- **Próximos testes necessários:** validação física (impacto de brew com cacto); verificar crescimento vertical conforme amplificador.