# Goety 3.2.3 — `flood_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `flood` — efeito de bloco registrado em `BrewEffects` via construtor `FloodBlockEffect(int soulCost, int cap)` com ingrediente `Items.WET_SPONGE`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new FloodBlockEffect((Integer)BrewConfig.FloodingCost.get(), (Integer)BrewConfig.FloodingCapacity.get()), Items.WET_SPONGE);` — `BrewEffects.java` linha 324.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre `getSpherePos(pPos, pAreaOfEffect + 3)` (esfera com raio `pAreaOfEffect + 3`).
  2. Para cada posição: se `getBlockState(canBeReplaced(Fluids.WATER))` E (`bloco abaixo é sólido render` OU `fluido abaixo é WATER`).
  3. Substitui o bloco por `Blocks.WATER.defaultBlockState()`.
  4. Para cada `LivingEntity` na AABB da posição: chama `applyEntityEffect(livingEntity, pSource, pAmplifier)`.
- **Resultado se condição falhar:** bloco não substituído.

## Efeitos primários e secundários

- **Efeito principal:** converte blocos substituíveis na esfera de `(pAreaOfEffect + 3)` em água de origem (bloco `WATER`), desde que haja suporte sólido ou água abaixo.
- **Efeitos secundários:** 
  - Entidades vivas na posição do novo bloco d'água recebem `applyEntityEffect`.
  - `applyEntityEffect`: se o alvo `isSensitiveToWater()` (ex. Enderman), sofre dano `drown()` de `pAmplifier + 5.0F`.
- **Área de atuação:** esfera de raio `(pAreaOfEffect + 3)` ao redor do ponto de impacto.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `flood`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.FloodingCost.get()` — default **100** (range [1, Integer.MAX_VALUE], `.defineInRange("floodingCost", 100, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** configurado via `BrewConfig.FloodingCapacity.get()` — default **2** (range [0, Integer.MAX_VALUE], `.defineInRange("floodingCapacity", 2, 0, Integer.MAX_VALUE)`).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `4159204` (0x3F7C34).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** esfera de raio `(pAreaOfEffect + 3)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos substituíveis por água (`canBeReplaced(WATER)`).
- **Dano/tipo de dano:** `drown()` de `pAmplifier + 5.0F` para entidades sensíveis à água.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla o dano a entidades; `pAreaOfEffect` controla o raio da esfera (+3).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.FloodBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `FloodBlockEffect(int soulCost, int cap)` → `super("flood", soulCost, cap, MobEffectCategory.NEUTRAL, 4159204)`; descriptor bytecode `(II)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Método secundário:** `applyEntityEffect(LivingEntity, @Nullable Entity, int)` — dano `drown()` para entidades sensíveis à água.
- **Callsites:** registro em `BrewEffects.initialize()` (linha 324); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `FloodBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — passado para `applyEntityEffect`.
- **Target:** blocos na esfera de raio `(pAreaOfEffect + 3)` e entidades neles.
- **Atribuição de dano/NBT:** dano de afogamento (`drown()`) para entidades sensíveis à água; sem NBT.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** efeito de bloco pontual; não persiste além da execução de `applyBlockEffect`.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost/capacidade (via config), raio da esfera (`pAreaOfEffect + 3`), amplificador do dano.
- **Authority do provider:** Goety decide custo, capacidade, categoria e cor; não controla lógica de fluidos do Minecraft além de `setBlockAndUpdate(WATER)`.
- **Riscos causalmente observáveis:** alterações em `Fluids.WATER`, `canBeReplaced` ou tags de bloco podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `FloodBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/FloodBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.FloodBlockEffect` — construtor `(II)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/FloodBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `FloodingCost`/`FloodingCapacity` extraído de `BrewConfig.java` linhas 228-282.
- **Próximos testes necessários:** validação física (impacto de brew com wet sponge); verificar substituição de blocos com suporte sólido/água abaixo e dano a entidades sensíveis à água.
