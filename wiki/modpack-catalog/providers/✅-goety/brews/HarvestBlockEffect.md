# Goety 3.2.3 — `harvest_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `harvest` — efeito de bloco registrado em `BrewEffects` via construtor `HarvestBlockEffect()` com ingrediente `Items.WOODEN_HOE`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new HarvestBlockEffect(), Items.WOODEN_HOE);` — `BrewEffects.java` linha 329.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. `pLevel instanceof ServerLevel serverLevel`.
  2. Percorre `getSpherePos(pPos, pAreaOfEffect + 4)` (esfera com raio `pAreaOfEffect + 4`).
  3. Para cada posição: se `isMatureAndValid(state)`:
     - se `resetState(state) != state` (já atingiu idade máxima / era jovem): substitui o bloco por `resetState(state)` (reinicía a planta, por exemplo `CocoaBlock.AGE = 0`, `CropBlock.getStateForAge(0)`) e chama `dropStacks`.
     - senão: destrói o bloco (`serverLevel.destroyBlock(blockPos, true, pSource)`).
  4. `isMatureAndValid`: `CocoaBlock` com `AGE >= 2`; `CropBlock` com `isMaxAge`; `NetherWartBlock` com `AGE >= 3`; ou `SpecialPlantable`.
- **Resultado se condição falhar:** planta não madura ou não é válida; nada acontece.

## Efeitos primários e secundários

- **Efeito principal:** colhe plantas maduras (cocoas com idade ≥ 2, crops no máximo de idade, nether wart com idade ≥ 3, ou plantas `SpecialPlantable`) dentro da esfera de `(pAreaOfEffect + 4)`, restando a planta e dropando blocos.
- **Efeitos secundários:** 
  - `dropStacks`: drop dos blocos da planta; se `pAmplifier > 0`, adiciona `Enchantments.FORTUNE` ao `fakeHoe` (ferramenta `Items.IRON_HOE` modificada) com nível `pAmplifier`; a primeira stack correspondente ao item antigo é reduzida em 1; `Block.popResource` aplica; `state.spawnAfterBreak` registra break (break do plant após colheita).
- **Área de atuação:** esfera de raio `(pAreaOfEffect + 4)` ao redor do ponto de impacto.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `harvest`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.HarvestCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange("harvestCost", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `6791460` (0x68A0D4).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** esfera de raio `(pAreaOfEffect + 4)` ao redor do ponto de impacto.
- **Tipo de alvo:** plantas maduras: `CocoaBlock` (AGE ≥ 2), `CropBlock` (max age), `NetherWartBlock` (AGE ≥ 3), `SpecialPlantable`.
- **Dano/tipo de dano:** N/A — nenhum dano.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla nível de Fortune no ferreiro de drops; `pAreaOfEffect` controla raio da esfera (+4).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.HarvestBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `HarvestBlockEffect()` → `super("harvest", (Integer)BrewConfig.HarvestCost.get(), MobEffectCategory.NEUTRAL, 6791460)`; descriptor bytecode `()V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Métodos auxiliares:** `isMatureAndValid(BlockState)`, `resetState(BlockState)`, `dropStacks(BlockState, ServerLevel, BlockPos, int, Entity)`.
- **Callsites:** registro em `BrewEffects.initialize()` (linha 329); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `HarvestBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew).
- **Target:** plantas maduras dentro da esfera de raio `(pAreaOfEffect + 4)`.
- **Atribuição de dano/NBT:** nenhum dano; redefinição de idade e spawnAfterBreak; sem NBT próprio.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** efeito de bloco pontual; não persiste além da execução de `applyBlockEffect`.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), nível de Fortune (`pAmplifier`) no ferreiro de drops, raio da esfera (`pAreaOfEffect + 4`), condições de maturidade por tipo de planta.
- **Authority do provider:** Goety decide custo, categoria e cor; as condições de maturidade são as do Minecraft (`CocoaBlock.AGE`, `CropBlock.isMaxAge`, `NetherWartBlock.AGE`, interfaces).
- **Riscos causalmente observáveis:** alterações em `isMaxAge`, `getStateForAge`, `spawnAfterBreak` ou atributos de idade podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `HarvestBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/HarvestBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.HarvestBlockEffect` — construtor `()V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/HarvestBlockEffect.java` (Vinefoil, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `HarvestCost` extraído de `BrewConfig.java` linha 238.
- **Próximos testes necessários:** validação física (impacto de brew com wooden hoe em plantas maduras); verificar drops e reinício de idade com amplificadores > 0.