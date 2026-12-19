# Goety 3.2.3 — `combust_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `combust` — efeito de bloco registrado em `BrewEffects` via construtor `CombustBlockEffect(int soulCost, int cap)` com ingrediente `Items.FIRE_CHARGE`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new CombustBlockEffect((Integer)BrewConfig.CombustCost.get(), (Integer)BrewConfig.CombustCapacity.get()), Items.FIRE_CHARGE);` — `BrewEffects.java` linha 317.

## Ativação, causalidade e condições

- **Efeito instantâneo:** sobrescreve `isInstantenous()` retornando `true` (bytecode `iconst_1; ireturn`).
- **Pode persistir (linger):** sobrescreve `canLinger()` retornando `true` (bytecode `iconst_1; ireturn`).
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado na posição de impacto do brew.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre posições na esfera de raio `pAreaOfEffect + 2` ao redor do impacto (`this.getSpherePos`).
  2. Para cada posição: bloco deve ser substituível (`BlockFinder.canBeReplaced`); fluido deve estar vazio; bloco de fogo (`Blocks.FIRE.defaultBlockState()`) deve conseguir sobreviver na posição.
  3. Se condição satisfa: substitui o bloco por `Blocks.FIRE` (`BaseFireBlock.getState`) via `pLevel.setBlockAndUpdate`.
- **Resultado se condição falhar:** nenhum bloco é transformado; nenhuma entidade é afetada.

## Efeitos primários e secundários

- **Efeito principal:** coloca blocos de fogo em posição(es) de impacto substituíveis sem fluido.
  - Área: esfera de raio `pAreaOfEffect + 2`.
- **Efeitos secundários:** `applyEntityEffect(LivingEntity, Entity, Entity, int)` — acende o alvo por `5.0F * (pAmplifier + 1)` segundos (`igniteForSeconds`), se aplicado a entidades.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `combust` (prefixo de registro `effect.goety.combust`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.CombustCost.get()`.
- **Capacidade extra:** configurado via `BrewConfig.CombustCapacity.get()` (construtor com `cap`).
- **Categoria:** `MobEffectCategory.HARMFUL`.
- **Cor:** `16766976` (0xFF6800, laranja-vermelho).
- **Alcance:** esfera de raio `pAreaOfEffect + 2`.
- **Tipo de alvo:** blocos substituíveis sem fluido (posição de impacto); entidades próximas.
- **Dano/tipo de dano:** ignição por `5.0 * (amplificador + 1)` segundos (entidade).
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla duração de ignição da entidade.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.CombustBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `CombustBlockEffect(int soulCost, int cap)` → `super("combust", soulCost, cap, MobEffectCategory.HARMFUL, 16766976)`; descriptor bytecode `(II)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Método auxiliar:** `applyEntityEffect(LivingEntity, Entity, Entity, int)` — ignição da entidade.
- **Callsites:** registro em `BrewEffects.initialize()` (linha 317); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `CombustBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — não usado no corpo do método de bloco.
- **Target:** bloco na posição de impacto (substituído por fogo); entidades na esfera.
- **Atribuição de dano/NBT:** ignição da entidade via `igniteForSeconds`; nenhum NBT no bloco.
- **Sincronização de rede:** blocos são atualizados automaticamente pelo cliente.
- **Reload/descartar:** efeito aplicado pontualmente no servidor; fogo é refletido automaticamente no cliente; o efeito em si não persiste.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost/capacity (via config), raio de aplicação (pAreaOfEffect), duração de ignição da entidade (pAmplifier).
- **Authority do provider:** Goety decide condições de sobrevivência do fogo e duração de ignição; não controla propagação do fogo pelo Minecraft vanilla (engine).
- **Riscos causalmente observáveis:** perks que alteram tags de substituição de bloco ou fluido podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `CombustBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/CombustBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.CombustBlockEffect` — construtor `(II)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; sobrescritas `isInstantenous`/`canLinger` confirmadas
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/CombustBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** defaults exatos de `CombustCost`/`CombustCapacity` não extraídos (ler `BrewConfig.java`); lógica de propagação de fogo do Minecraft vanilla fora do recorte.
- **Próximos testes necessários:** validação física (impacto de brew com fire charge; verificar fogo gerado e duração de ignição da entidade por amplificador).
