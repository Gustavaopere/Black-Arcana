# Goety 3.2.3 — `growth_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `growth` — efeito de bloco registrado em `BrewEffects` via construtor `GrowBlockEffect(int soulCost)` com ingrediente `Items.BONE_MEAL`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new GrowBlockEffect((Integer)BrewConfig.GrowthCost.get()), Items.BONE_MEAL);` — `BrewEffects.java` linha 326.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre `getCubePos(pPos, pAreaOfEffect + 1)` (cubo com raio `pAreaOfEffect + 1`).
  2. Para cada posição: se `getBlockState().getBlock() instanceof BonemealableBlock bonemealableBlock` E `isValidBonemealTarget()` E nível é `ServerLevel`.
  3. Chama `bonemealableBlock.performBonemeal(serverLevel, serverLevel.random, blockPos, blockState)` — aplica efeito de farinha de osso no bloco.
  4. Para cada `LivingEntity` na AABB da posição: chama `applyEntityEffect(livingEntity, pSource, pAmplifier)`.
- **Resultado se condição falhar:** bloco não processado (não é `BonemealableBlock`, não é alvo válido ou nível não é servidor).

## Efeitos primários e secundários

- **Efeito principal:** aplica farinha de osso (`performBonemeal`) em blocos `BonemealableBlock` válidos dentro do cubo de `(pAreaOfEffect + 1)` ao redor do impacto.
- **Efeitos secundários:** 
  - `applyEntityEffect`: se alvo é `AbstractVine`, `Whisperer` ou `Leapleaf`, cura `5.0F` e envia 7 partículas `HEAL_EFFECT` ao redor do alvo (apenas no servidor).
- **Área de atuação:** cubo de raio `(pAreaOfEffect + 1)` ao redor do ponto de impacto.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `growth`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.GrowthCost.get()` — default **50** (range [1, Integer.MAX_VALUE], `.defineInRange("growthCost", 50, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor com apenas soulCost, sem capacidade extra).
- **Categoria:** `MobEffectCategory.BENEFICIAL`.
- **Cor:** `38417` (0x9619).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** cubo de raio `(pAreaOfEffect + 1)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos `BonemealableBlock` (plantas, mudas, cultivos etc.) válidos para farinha de osso.
- **Dano/tipo de dano:** N/A — não causa dano (cura entidades qualificadas em vez disso).
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) não altera o comportamento de crescimento de blocos; usado apenas para curar entidades qualificadas (`heal(5.0F)` constante).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.GrowBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `GrowBlockEffect(int soulCost)` → `super("growth", soulCost, MobEffectCategory.BENEFICIAL, 38417)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Método secundário:** `applyEntityEffect(LivingEntity, @Nullable Entity, int)` — cura `5.0F` e partículas de cura para `AbstractVine`/`Whisperer`/`Leapleaf`.
- **Callsites:** registro em `BrewEffects.initialize()` (linha 326); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `GrowBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — passado para `applyEntityEffect`.
- **Target:** blocos `BonemealableBlock` no cubo de raio `(pAreaOfEffect + 1)` e entidades qualificadas neles.
- **Atribuição de dano/NBT:** nenhum dano; cura `5.0F` para aliados vegetais; sem NBT.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** efeito de bloco pontual; não persiste além da execução de `applyBlockEffect`.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), raio do cubo (`pAreaOfEffect + 1`), validade de `BonemealableBlock`.
- **Authority do provider:** Goety decide custo, categoria e cor; não controla lógica de `performBonemeal` do Minecraft.
- **Riscos causalmente observáveis:** alterações em registros de blocos bonemealable ou tags de planta podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `GrowBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/GrowBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.GrowBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/GrowBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `GrowthCost` extraído de `BrewConfig.java` linha 231.
- **Próximos testes necessários:** validação física (impacto de brew com bone meal); verificar crescimento de blocos bonemealable no raio do cubo.
