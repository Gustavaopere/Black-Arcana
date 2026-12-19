# Goety 3.2.3 — `infest_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `infest` — efeito de bloco registrado em `BrewEffects` via construtor `InfestBlockEffect(int soulCost)` com ingrediente `blockItem` (item do bloco `InfestedBlock` no loop `BuiltInRegistries.ITEM`).
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new InfestBlockEffect((Integer)BrewConfig.InfestCost.get()), blockItem);` — `BrewEffects.java` linha 378 (dentro do loop `BuiltInRegistries.ITEM`, filtro `blockItem.getBlock() instanceof InfestedBlock`).

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre `getCubePos(pPos, pAreaOfEffect + 1)` (cubo com raio `pAreaOfEffect + 1`).
  2. Para cada posição: se `blockState.getBlock() == Blocks.STONE`:
     - converte para `Blocks.INFESTED_STONE.defaultBlockState()`.
     - Se for `STONE_BRICKS`: converte para `INFESTED_STONE_BRICKS`.
     - Se for `CRACKED_STONE_BRICKS`: converte para `INFESTED_CRACKED_STONE_BRICKS`.
     - Se for `MOSSY_STONE_BRICKS`: converte para `INFESTED_MOSSY_STONE_BRICKS`.
     - Se for `CHISELED_STONE_BRICKS`: converte para `INFESTED_CHISELED_STONE_BRICKS`.
     - Se for `COBLESTONE`: converte para `INFESTED_COBBLESTONE`.
     - Se for `DEEPSLATE`: converte para `INFESTED_DEEPSLATE`.
  3. Não há tratamento de entidades neste snippet (a classe pode ter mais métodos).
- **Resultado se condição falhar:** nenhum bloco é processado; efeito não aplicado.

## Efeitos primários e secundários

- **Efeito principal:** infesta blocos de pedra (STONE, STONE_BRICKS, CRACKED_STONE_BRICKS, MOSSY_STONE_BRICKS, CHISELED_STONE_BRICKS, COBLESTONE, DEEPSLATE) convertendo-os em INFESTED_STONE variants.
- **Efeitos secundários:** nenhuma (apenas conversão de bloco).
- **Área de atuação:** cubo de `(pAreaOfEffect + 1)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos de pedra específicos listados acima.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `infest`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.InfestCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange("infestCost", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor com apenas soulCost).
- **Categoria:** `MobEffectCategory.HARMFUL`.
- **Cor:** `7835290` (0x62D5F10).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** cubo de raio `(pAreaOfEffect + 1)`.
- **Tipo de alvo:** blocos de pedra especificados.
- **Dano/tipo de dano:** HARMFUL (conversão de pedra em infestado).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.InfestBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `InfestBlockEffect(int soulCost)` → `super("infest", soulCost, MobEffectCategory.HARMFUL, 7835290)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `InfestBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew).
- **Target:** blocos de pedra especificados acima.
- **Atribuição de dano/NBT:** HARMFUL — transformação de pedra em infestado.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** não registrada; não persiste.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost, tipo de pedra (STONE, STONE_BRICK, etc.), capacidade de infestação.
- **Authority do provider:** Goety define custo e tipos de pedra; não controla lógica de infestação do Minecraft.
- **Riscos causalmente observáveis:** alterações nos tipos de pedra afetam quais blocos são infestados; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `InfestBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/InfestBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.InfestBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/InfestBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `InfestCost` extraído de `BrewConfig.java` linha 240.
- **Próximos testes necessários:** validação física (impacto de brew com pedra infestada); verificar conversão de pedra em infestado.
