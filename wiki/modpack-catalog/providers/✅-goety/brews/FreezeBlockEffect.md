# Goety 3.2.3 — `freeze_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `freeze` — efeito de bloco registrado em `BrewEffects` via construtor `FreezeBlockEffect(int soulCost)` com ingrediente `Items.PACKED_ICE`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new FreezeBlockEffect((Integer)BrewConfig.FreezeCost.get()), Items.PACKED_ICE);` — `BrewEffects.java` linha 325.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** sobrescreve `canLinger()` — retorna `true`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre `getSpherePos(pPos, pAreaOfEffect + 2)` (esfera com raio `pAreaOfEffect + 2`).
  2. Para cada posição com `getFluidState(isSourceOfType(Fluids.WATER))`:
     - se `pAmplifier < 1`: substitui por `Blocks.ICE.defaultBlockState()`.
     - se `pAmplifier < 2`: substitui por `Blocks.PACKED_ICE.defaultBlockState()`.
     - se `random.nextFloat() <= 0.1 + pAmplifier / 10.0F`: substitui por `Blocks.BLUE_ICE.defaultBlockState()`.
     - senão: substitui por `Blocks.PACKED_ICE.defaultBlockState()`.
  3. Para cada `LivingEntity` na AABB da posição: chama `applyEntityEffect(livingEntity, pSource, pAmplifier)`.
- **Resultado se condição falhar:** bloco de água fonte não convertido.

## Efeitos primários e secundários

- **Efeito principal:** converte blocos de água fonte na esfera de `(pAreaOfEffect + 2)` em gelo (ICE/PACKED_ICE/BLUE_ICE conforme amplificador e aleatoriedade).
- **Efeitos secundários:** 
  - `applyEntityEffect`: se `getType().is(EntityTypeTags.FREEZE_HURTS_EXTRA_TYPES)`, sofre dano `freeze()` de `pAmplifier + 5.0F`.
- **Persistência:** `canLinger() == true` — efeito pode permanecer após aplicação.
- **Área de atuação:** esfera de raio `(pAreaOfEffect + 2)` ao redor do ponto de impacto.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `freeze`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.FreezeCost.get()` — default **10** (range [1, Integer.MAX_VALUE], `.defineInRange("freezeCost", 10, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor com apenas soulCost, sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `9615870` (0x92B7DE).
- **Duração:** N/A — efeito de bloco pontual, mas `canLinger()` true.
- **Alcance:** esfera de raio `(pAreaOfEffect + 2)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos de água fonte (`isSourceOfType(Fluids.WATER)`).
- **Dano/tipo de dano:** `freeze()` de `pAmplifier + 5.0F` para entidades em `EntityTypeTags.FREEZE_HURTS_EXTRA_TYPES`.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla tipo de gelo (0 → ICE, 1 → PACKED_ICE, ≥2 → BLUE_ICE com chance `0.1 + pAmplifier/10`) e dano.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.FreezeBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `FreezeBlockEffect(int soulCost)` → `super("freeze", soulCost, MobEffectCategory.NEUTRAL, 9615870)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Método secundário:** `applyEntityEffect(LivingEntity, @Nullable Entity, int)` — dano `freeze()` para entidades com tag `FREEZE_HURTS_EXTRA_TYPES`.
- **Callsites:** registro em `BrewEffects.initialize()` (linha 325); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `FreezeBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — passado para `applyEntityEffect`.
- **Target:** blocos de água fonte na esfera e entidades neles.
- **Atribuição de dano/NBT:** dano de congelamento (`freeze()`) para entidades qualificadas; sem NBT.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** `canLinger() == true`; efeito pode permanecer ativo até ser removido pelo runtime de brew (fora do recorte).

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), amplificador, raio da esfera (`pAreaOfEffect + 2`), tipo de gelo resultante.
- **Authority do provider:** Goety decide custo, categoria e cor; não controla lógica de gelo/fluidos do Minecraft além de `setBlockAndUpdate`.
- **Riscos causalmente observáveis:** alterações em `Fluids.WATER`, `EntityTypeTags.FREEZE_HURTS_EXTRA_TYPES` ou blocos de gelo podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `FreezeBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/FreezeBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.FreezeBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; `canLinger()` sobrescrito (returns true).
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/FreezeBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `FreezeCost` extraído de `BrewConfig.java` linha 230.
- **Próximos testes necessários:** validação física (impacto de brew com packed ice); verificar conversão de água fonte em gelo conforme amplificador e dano a entidades com tag de congelamento.
