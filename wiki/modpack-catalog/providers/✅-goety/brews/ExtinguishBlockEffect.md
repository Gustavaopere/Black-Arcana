# Goety 3.2.3 — `extinguish_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `extinguish` — efeito de bloco registrado em `BrewEffects` via construtor `ExtinguishBlockEffect()` com ingrediente `Items.SEAGRASS`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new ExtinguishBlockEffect(), Items.SEAGRASS);` — `BrewEffects.java` linha 321.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect` (verificado em `BrewEffect.java` linhas 89–91 e bytecode `iconst_0; ireturn`).
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect` (linhas 93–95).
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre posições no cubo de raio `pAreaOfEffect + 2` ao redor do impacto (`this.getCubePos`).
  2. Para cada posição: verifica se o bloco atual é fogo (`pLevel.getBlockState(blockPos).is(BlockTags.FIRE)`).
  3. Se bloco for fogo:
     - Substitui por ar (`Blocks.AIR.defaultBlockState`) via `pLevel.setBlockAndUpdate`.
     - Emite evento de nível `1009` (som de queima) para o jogador (ou null).
  4. Para entidades na posição do bloco destruído, afeta via `applyEntityEffect(livingEntity, pSource, pSource, pAmplifier)`.
- **Resultado se condição falhar:** nenhum bloco é destruído; nenhum efeito é aplicado.

## Efeitos primários e secundários

- **Efeito principal:** remove blocos de fogo na área de atuação.
  - Área: cubo de raio `pAreaOfEffect + 2`.
- **Efeitos secundários:** afeta entidades próximas via `applyEntityEffect` (ignite/queima Blaze).

## Parâmetros e fórmulas exatos

- **ID do efeito:** `extinguish` (prefixo de registro `effect.goety.extinguish`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.ExtinguishCost.get()`.
- **Capacidade extra:** 0 (construtor sem capacidade extra).
- **Categoria:** `MobEffectCategory.BENEFICIAL`.
- **Cor:** `16774598` (0xFFFE1E, amarelo-claro).
- **Alcance:** cubo de raio `pAreaOfEffect + 2`.
- **Tipo de alvo:** blocos de fogo na área de atuação; entidades próximas.
- **Dano/tipo de dano:** N/A; ignição de Blaze via damage source `indirectMagic`/`magic`.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla número de posições no cubo e intensidade da ignição de entidades.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.ExtinguishBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `ExtinguishBlockEffect()` → `super("extinguish", (Integer)BrewConfig.ExtinguishCost.get(), MobEffectCategory.BENEFICIAL, 16774598)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s -c`).
- **Método auxiliar:** `applyEntityEffect(LivingEntity, Entity, Entity, int)` — ignição/queima de entidades (Blaze).
- **Callsites:** registro em `BrewEffects.initialize()` (linha 321); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `ExtinguishBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — não usado no corpo do método de bloco.
- **Target:** blocos de fogo na área de atuação; entidades próximas.
- **Atribuição de dano/NBT:** ignição de Blaze via damage source; nenhum NBT no bloco.
- **Sincronização de rede:** blocos são atualizados automaticamente pelo cliente.
- **Reload/descartar:** efeito aplicado pontualmente no servidor; blocos removidos são refletidos automaticamente no cliente; o efeito em si não persiste.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), área de atuação (pAmplifier + 2), intensidade da ignição de entidades (pAmplifier).
- **Authority do provider:** Goety decide quais blocos podem ser apagados e a área de atuação; não controla a lógica de queima (`TimedEvents`/`BrewEffects`).
- **Riscos causalmente observáveis:** perks que alteram tags de bloco (`FIRE`) ou condições de remoção podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `ExtinguishBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/ExtinguishBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.ExtinguishBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; sem overrides de `isInstantenous`/`canLinger`
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/ExtinguishBlockEffect.java` (Vineflower, apoio)
  - Default `isInstantenous=false`/`canLinger=false`: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BrewEffect.java` linhas 89–95 + `javap -p -s -c com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `ExtinguishCost` não extraído; lógica de remoção via `TimedEvents`/`BrewEffects` fora do recorte.
- **Próximos testes necessários:** validação física (impacto de brew com seagrass; verificar área de atuação com amplificadores 0, 1, 2, 3).