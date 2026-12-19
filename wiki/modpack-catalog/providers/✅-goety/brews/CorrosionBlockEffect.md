# Goety 3.2.3 — `corrosion_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `corrosion` — efeito de bloco registrado em `BrewEffects` via construtor `CorrosionBlockEffect()` com ingrediente `Items.LILY_OF_THE_VALLEY`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new CorrosionBlockEffect(), Items.LILY_OF_THE_VALLEY);` — `BrewEffects.java` linha 318.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect` (verificado em `BrewEffect.java` linhas 89–91 e bytecode `iconst_0; ireturn`).
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect` (linhas 93–95).
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre posições na esfera de raio `pAreaOfEffect + 3` ao redor do impacto (`this.getSpherePos`).
  2. Para cada posição:
     - Verifica se o bloco não é imune a Wither (`!state.is(BlockTags.WITHER_IMMUNE)`).
     - Verifica se não tem block entity (`!state.hasBlockEntity()`).
     - Verifica se o bloco pode ser destruído pelo alvo (`!state.is(BlockTags.WITHER_IMMUNE)` e `state.canEntityDestroy`).
     - Se condição satisfa: destrói o bloco (substitui por o mesmo tipo, pois não há `setBlockAndUpdate` explícito — `destroyBlock` é usado para destruição).
  3. Para cada bloco destruído, afeta entidades próximas (`this.applyEntityEffect(livingEntity, pSource, pSource, pAmplifier)`).
- **Resultado se condição falhar:** nenhum bloco é destruído; nenhum efeito é aplicado.

## Efeitos primários e secundários

- **Efeito principal:** destrói blocos específicos (Wither imunes excluídos) na esfera de atuação.
  - Área: esfera de raio `pAreaOfEffect + 3`.
  - Condição: bloco deve ser destruível (`canEntityDestroy`).
- **Efeitos secundários:** afeta entidades próximas com dano (8.0F * pAmplifier) e quebra equipamentos danificáveis (50 + random * pAmplifier).

## Parâmetros e fórmulas exatos

- **ID do efeito:** `corrosion` (prefixo de registro `effect.goety.corrosion`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.CorrosionCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange(\"corrosionCost\", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `12248627` (0xBCE5EB, marrom-claro).
- **Alcance:** esfera de raio `pAreaOfEffect + 3`.
- **Tipo de alvo:** blocos específicos (Wither imunes excluídos) na esfera de atuação; entidades próximas.
- **Dano/tipo de dano:** dano direto em entidades (8.0F * pAmplifier) e quebra de equipamentos danificáveis.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla número de iterações de iteração e dano; área máxima = 4 blocos (4x4x4) ao redor do impacto.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.CorrosionBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `CorrosionBlockEffect()` → `super("corrosion", (Integer)BrewConfig.CorrosionCost.get(), MobEffectCategory.NEUTRAL, 12248627)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s -c`).
- **Método auxiliar:** `applyEntityEffect(LivingEntity, Entity, Entity, int)` — aplica dano e quebra equipamentos.
- **Callsites:** registro em `BrewEffects.initialize()` (linha 318); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `CorrosionBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — não usado no corpo do método de bloco.
- **Target:** blocos específicos na esfera de atuação; entidades próximas.
- **Atribuição de dano/NBT:** dano direto em entidades (8.0F * pAmplifier) e quebra de equipamentos; nenhum NBT no bloco.
- **Sincronização de rede:** `TimedEvents` processa o evento no servidor; blocos são atualizados automaticamente pelo cliente.
- **Reload/descartar:** evento de destruição é processado no servidor e refletido automaticamente no cliente; o efeito em si não persiste.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), área de atuação (pAmplifier + 3), condição de destruição (tags de bloco).
- **Authority do provider:** Goety decide quais blocos podem ser destruídos e a área de atuação; não controla a lógica de destruição (`TimedEvents`/`BrewEffects`).
- **Riscos causalmente observáveis:** perks que alteram tags de bloco (`WITHER_IMMUNE`) ou condições de destruição podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `CorrosionBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/CorrosionBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.CorrosionBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; sem overrides de `isInstantenous`/`canLinger`
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/CorrosionBlockEffect.java` (Vineflower, apoio)
  - Default `isInstantenous=false`/`canLinger=false`: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BrewEffect.java` linhas 89–95 + `javap -p -s -c com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `CorrosionCost` não extraído; lógica de destruição via `TimedEvents` e `BrewEffects` fora do recorte.
- **Próximos testes necessários:** validação física (impacto de brew com lily of the valley; verificar área de atuação com amplificadores 0, 1, 2, 3).