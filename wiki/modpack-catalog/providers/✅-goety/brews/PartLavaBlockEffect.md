# Goety 3.2.3 — `part_lava_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `part_lava` — efeito de bloco registrado em `BrewEffects` via construtor `PartLavaBlockEffect()` com ingrediente `Items.CAULDRON`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new PartLavaBlockEffect(), Items.CAULDRON);` — `BrewEffects.java` linha 334.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pDuration, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto com duração.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre `getSpherePos(pPos, pAreaOfEffect + 5)` (esfera com raio `pAreaOfEffect + 5`).
  2. Para cada posição com `getFluidState(isSourceOfType(FluidTags.LAVA))`:
     - Se for `LAVA`, substitui por `PART_LIQUID` com `setStats` usando `pDuration` e `pAmplifier`.
  3. Para cada `PartLiquidBlockEntity` encontrado, aplica estatísticas com `setStats`.
- **Resultado se condição falhar:** nenhum bloco de lava fonte é convertido.

## Efeitos primários e secundários

- **Efeito principal:** converte blocos de lava fonte na esfera de `(pAreaOfEffect + 5)` em `PART_LIQUID` (parte líquida) com estatísticas definidas por `pDuration` e `pAmplifier`.
- **Efeitos secundários:** nenhum efeito direto em entidades; apenas transformação de bloco e atualização de estatísticas no `PartLiquidBlockEntity`.
- **Área de atuação:** esfera de raio `(pAreaOfEffect + 5)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos de lava fonte (`LAVA`).

## Parâmetros e fórmulas exatos

- **ID do efeito:** `part_lava`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.PartLavaCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange(\"partLavaCost\", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `14927991` (0xE387F7).
- **Duração:** `MathHelper.secondsToTicks(30)` (30 segundos).
- **Alcance:** esfera de raio `(pAreaOfEffect + 5)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos de lava fonte (`LAVA`).
- **Dano/tipo de dano:** N/A — nenhum.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) não altera o comportamento; `pDuration` controla tempo de vida do `PartLiquidBlockEntity`; `pAreaOfEffect` controla raio da esfera (+5).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.PartLavaBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `PartLavaBlockEffect()` → `super(\"part_lava\", (Integer)BrewConfig.PartLavaCost.get(), MobEffectCategory.NEUTRAL, 14927991)`; `this.duration = MathHelper.secondsToTicks(30)`; descriptor bytecode `()V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;III)V` (confirmado via `javap -p -s`).
- **Método secundário:** `applyEntityEffect` — não implementado (herda comportamento padrão).
- **Callsites:** registro em `BrewEffects.initialize()` (linha 334); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `PartLavaBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew).
- **Target:** blocos de lava fonte na esfera de raio `(pAreaOfEffect + 5)`.
- **Atribuição de dano/NBT:** nenhum dano; atualização de estatísticas no `PartLiquidBlockEntity`; sem NBT próprio.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** efeito de bloco pontual com duração; não persiste além da execução de `applyBlockEffect`.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), raio da esfera (`pAreaOfEffect + 5`), capacidade de `PartLiquidBlockEntity` via `pAmplifier`.
- **Authority do provider:** Goety decide custo e condições de conversão; não controla lógica de `setBlockAndUpdate` ou `PartLiquidBlockEntity` do Minecraft.
- **Riscos causalmente observáveis:** alterações em `LAVA`, `FluidTags.LAVA` ou `ModBlocks.PART_LIQUID` podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `PartLavaBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/PartLavaBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.PartLavaBlockEffect` — construtor `()V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;III)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/PartLavaBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `PartLavaCost` extraído de `BrewConfig.java` linha 248.
- **Próximos testes necessários:** validação física (impacto de brew com lava); verificar conversão de lava fonte em parte líquida com estatísticas definidas.