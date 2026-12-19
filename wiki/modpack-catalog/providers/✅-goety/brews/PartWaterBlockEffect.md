# Goety 3.2.3 — `part_water_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `part_water` — efeito de bloco registrado em `BrewEffects` via construtor `PartWaterBlockEffect()` com ingrediente `Items.BUCKET`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new PartWaterBlockEffect(), Items.BUCKET);` — `BrewEffects.java` linha 335.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pDuration, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto com duração.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre `getSpherePos(pPos, pAreaOfEffect + 5)` (esfera com raio `pAreaOfEffect + 5`).
  2. Para cada posição com `getFluidState(isSourceOfType(FluidTags.WATER))`:
     - Se for `WATER`, substitui por `PART_LIQUID` com `setStats` usando `pDuration` e `pAmplifier`.
  3. Para cada `PartLiquidBlockEntity` encontrado, aplica estatísticas com `setStats`.
- **Resultado se condição falhar:** nenhum bloco de água fonte é convertido.

## Efeitos primários e secundários

- **Efeito principal:** converte blocos de água fonte na esfera de `(pAreaOfEffect + 5)` em `PART_LIQUID` (parte líquida) com estatísticas definidas por `pDuration` e `pAmplifier`.
- **Efeitos secundários:** nenhum efeito direto em entidades; apenas transformação de bloco e atualização de estatísticas no `PartLiquidBlockEntity`.
- **Área de atuação:** esfera de raio `(pAreaOfEffect + 5)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos de água fonte (`WATER`).

## Parâmetros e fórmulas exatos

- **ID do efeito:** `part_water`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.PartWaterCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange(\"partWaterCost\", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `4218082` (0x405F82).
- **Duração:** `MathHelper.secondsToTicks(30)` (30 segundos).
- **Alcance:** esfera de raio `(pAreaOfEffect + 5)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos de água fonte (`WATER`).
- **Dano/tipo de dano:** N/A — nenhum.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) não altera o comportamento; `pDuration` controla tempo de vida do `PartLiquidBlockEntity`; `pAreaOfEffect` controla raio da esfera (+5).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.PartWaterBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `PartWaterBlockEffect()` → `super(\"part_water\", (Integer)BrewConfig.PartWaterCost.get(), MobEffectCategory.NEUTRAL, 4218082)`; `this.duration = MathHelper.secondsToTicks(30)`; descriptor bytecode `()V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;III)V` (confirmado via `javap -p -s`).
- **Método secundário:** `applyEntityEffect` — não implementado (herda comportamento padrão).
- **Callsites:** registro em `BrewEffects.initialize()` (linha 335); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `PartWaterBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew).
- **Target:** blocos de água fonte na esfera de raio `(pAreaOfEffect + 5)`.
- **Atribuição de dano/NBT:** nenhum dano; atualização de estatísticas no `PartLiquidBlockEntity`; sem NBT próprio.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** efeito de bloco pontual com duração; não persiste além da execução de `applyBlockEffect`.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), raio da esfera (`pAreaOfEffect + 5`), capacidade de `PartLiquidBlockEntity` via `pAmplifier`.
- **Authority do provider:** Goety decide custo e condições de conversão; não controla lógica de `setBlockAndUpdate` ou `PartLiquidBlockEntity` do Minecraft.
- **Riscos causalmente observáveis:** alterações em `WATER`, `FluidTags.WATER` ou `ModBlocks.PART_LIQUID` podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `PartWaterBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/PartWaterBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.PartWaterBlockEffect` — construtor `()V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;III)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/PartWaterBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `PartWaterCost` extraído de `BrewConfig.java` linha 250.
- **Próximos testes necessários:** validação física (impacto de brew com bucket de água); verificar conversão de água fonte em parte líquida com estatísticas definidas.