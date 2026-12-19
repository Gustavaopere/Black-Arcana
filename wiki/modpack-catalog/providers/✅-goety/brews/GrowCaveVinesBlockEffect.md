# Goety 3.2.3 — `grow_cave_vines_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `effect.goety.grow_cave_vines` — efeito de bloco registrado em `BrewEffects` (linha 328) via construtor `GrowCaveVinesBlockEffect(int soulCost)` com ingrediente `Items.GLOW_BERRIES` e custo `BrewConfig.GrowCaveVinesCost.get()`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito aplicado a bloco (`applyBlockEffect`), tipicamente por arremesso/impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new GrowCaveVinesBlockEffect((Integer)BrewConfig.GrowCaveVinesCost.get()), Items.GLOW_BERRIES);` — `BrewEffects.java` linha 328.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect` (verificado em `BrewEffect.java` linhas 89–91 e bytecode `iconst_0; ireturn`).
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect` (linhas 93–95).
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):**
  1. `blockPos0 = pPos.below()` — posição imediatamente abaixo do ponto de impacto.
  2. Exige `pLevel.getBlockState(blockPos0).isAir()`.
  3. Exige que `Blocks.CAVE_VINES.defaultBlockState().canSurvive(pLevel, blockPos0)` OU `Blocks.CAVE_VINES_PLANT.defaultBlockState().canSurvive(pLevel, blockPos0)` (cave vines vanilla só sobrevivem penduradas sob teto sólido).
- **Resultado se condição falhar:** nada é colocado; efeito não aplicado.

## Efeitos primários e secundários

- **Efeito principal:** cria uma vinha de caverna pendurada abaixo do ponto de impacto.
  - Passo 1: coloca `Blocks.CAVE_VINES_PLANT.defaultBlockState()` em `blockPos0` (cabeça da vinha, um bloco abaixo do impacto).
  - Passo 2: sorteia o comprimento: `int j = 3 + pLevel.getRandom().nextInt(pAmplifier + 1)` (de 3 a `3 + pAmplifier`).
  - Passo 3: laço `for (int i = 0; i > -j; i--)` desce verticalmente; em cada `blockPos0.offset(0, i, 0)` coloca `Blocks.CAVE_VINES.defaultBlockState()` se a posição for ar e o bloco acima for `CAVE_VINES` ou `CAVE_VINES_PLANT`.
  - Comportamento: corpo de até `j-1` blocos `CAVE_VINES` abaixo da cabeça `CAVE_VINES_PLANT` (total pendurado até `j` blocos abaixo do impacto).
- **Efeitos secundários:** nenhum som/partícula próprio no bytecode observado; a vinha colocada é bloco vanilla (`CAVE_VINES`/`CAVE_VINES_PLANT`) que pode produzir glow berries e dano de berries maduros conforme comportamento vanilla.
- **Solicitação de efeito vs. efeito aplicado:** solicitação = impacto em posição com ar abaixo e teto válido; aplicado = vinha colocada somente quando `canSurvive` e as checagens de ar/acontecimento de cadeia vertical são satisfeitas posição a posição.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `"grow_cave_vines"` com prefixo de registro `effect.goety.grow_cave_vines` (construtor da superclasse adiciona o prefixo).
- **Custo de alma (soul cost):** `BrewConfig.GrowCaveVinesCost.get()` (default em `BrewConfig.java` — recorte consultado; valor default **NÃO VERIFICADO** nesta ficha).
- **Capacidade extra:** 0 (construtor de 3 args delega ao de 4 com `capacityExtra=0`).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `7110705` (0x6C8B11, verde-oliva).
- **Duração:** N/A — efeito de bloco pontual; campo `duration` público default 0.
- **Alcance:** 1 bloco abaixo do ponto de impacto + crescimento vertical descendente.
- **Tipo de alvo:** blocos de ar sob teto válido.
- **Dano/tipo de dano:** N/A — não causa dano direto (vinha vanilla pode causar dano próprio).
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) entra apenas em `nextInt(pAmplifier + 1)`; `pAreaOfEffect` e `pSource` são ignorados no corpo do método.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.GrowCaveVinesBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto — não existe classe "BlockEffect" no JAR).
- **Construtor:** `GrowCaveVinesBlockEffect(int)` → `super("grow_cave_vines", soulCost, MobEffectCategory.NEUTRAL, 7110705)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Blocos vanilla consumidos:** `Blocks.CAVE_VINES`, `Blocks.CAVE_VINES_PLANT`.
- **Callsites:** registro em `BrewEffects.initialize()` (linha 328); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte desta ficha).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `GrowCaveVinesBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) recebido mas não usado no corpo.
- **Target:** blocos (`blockPos0` e cadeia vertical abaixo).
- **Atribuição de dano/NBT:** nenhum dano ou NBT; apenas troca de block states.
- **Sincronização de rede:** `setBlockAndUpdate` no servidor sincroniza blocos automaticamente.
- **Reload/descartar:** blocos colocados persistem no mundo como blocos vanilla comuns; o efeito em si não persiste.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), comprimento sorteado (`3 + nextInt(pAmplifier+1)`), condição `canSurvive`, blocos usados (CAVE_VINES/CAVE_VINES_PLANT).
- **Authority do provider:** Goety decide a cabeça ser sempre `CAVE_VINES_PLANT` e o corpo `CAVE_VINES`.
- **Riscos causalmente observáveis:** usar vanilla `BonemealableBlock`/crescimento de cave vines de outros mods pode interagir com as vinhas criadas; perks que interceptam colocação de blocos observam `setBlockAndUpdate`.
- **Como localizar o ponto no código:** classe `GrowCaveVinesBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/GrowCaveVinesBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.GrowCaveVinesBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; sem overrides de `isInstantenous`/`canLinger`
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/GrowCaveVinesBlockEffect.java` (Vineflower, apoio)
  - Default `isInstantenous=false`/`canLinger=false`: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BrewEffect.java` linhas 89–95 + `javap -p -s -c com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `GrowCaveVinesCost` não extraído; comportamento do runtime de impacto (quem chama `applyBlockEffect`) fora do recorte.
- **Próximos testes necessários:** validação física (impacto de brew com glow berries sob teto de caverna); verificar comprimento da vinha com amplificadores 0, 1, 5.
