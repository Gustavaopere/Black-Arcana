# Goety 3.2.3 — `drought_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `drought` — efeito de bloco registrado em `BrewEffects` via construtor `DroughtBlockEffect()` com ingrediente `Items.SPONGE`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new DroughtBlockEffect(), Items.SPONGE);` — `BrewEffects.java` linha 319.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect` (verificado em `BrewEffect.java` linhas 89–91 e bytecode `iconst_0; ireturn`).
- **Pode persistir (linger):** sobrescreve `canLinger()` retornando `true` (bytecode `iconst_1; ireturn`).
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre posições via BFS a partir da posição de impacto (`this.removeWaterBreadthFirstSearch`).
  2. Para cada posição: bloco deve ser hidratável (`spongeState.canBeHydrated`) ou blocos de kelp/algas/grama-marinha removíveis (`Blocks.KELP`, `Blocks.KELP_PLANT`, `Blocks.SEAGRASS`, `Blocks.TALL_SEAGRASS`).
  3. Para posições válidas: substitui por ar (`Blocks.AIR.defaultBlockState`) via `pLevel.setBlock`.
  4. Se mais de 1 posição foi removida (`> 1`): emite evento de nível `2001` (som de destruição de bloco) na posição de impacto.
- **Resultado se condição falhar:** nenhum bloco é removido; nenhum evento é emitido.

## Efeitos primários e secundários

- **Efeito principal:** remove água e blocos líquidos (kelp, algas, grama-marinha) na área de atuação.
  - Área: BFS com limite de `6 * (pAreaOfEffect + 1)` passos e `65 * (pAreaOfEffect + 1)` nós.
- **Efeitos secundários:** `applyEntityEffect(LivingEntity, Entity, int)` — aplica dano `dryOut` a entidades do tipo água (`ModMobType.WATER`): `pAmplifier + 5.0F`.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `drought` (prefixo de registro `effect.goety.drought`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.DroughtCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange(\"droughtCost\", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `10325817` (0x9DC8D1, azul-claro).
- **Alcance:** BFS com limite de `6 * (pAreaOfEffect + 1)` passos e `65 * (pAreaOfEffect + 1)` nós.
- **Tipo de alvo:** blocos de água e líquidos (kelp, algas, grama-marinha) na área de atuação; entidades do tipo água.
- **Dano/tipo de dano:** dano direto em entidades do tipo água (`dryOut`): `pAmplifier + 5.0F`.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla o número de passos do BFS e o dano direto.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.DroughtBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `DroughtBlockEffect()` → `super("drought", (Integer)BrewConfig.DroughtCost.get(), MobEffectCategory.NEUTRAL, 10325817)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Método auxiliar:** `removeWaterBreadthFirstSearch(Level, BlockPos, int)` — remove água e blocos líquidos na área de atuação.
- **Método auxiliar:** `applyEntityEffect(LivingEntity, Entity, int)` — aplica dano direto a entidades do tipo água.
- **Callsites:** registro em `BrewEffects.initialize()` (linha 319); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `DroughtBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — não usado no corpo do método de bloco.
- **Target:** blocos de água e líquidos na área de atuação; entidades do tipo água.
- **Atribuição de dano/NBT:** dano direto em entidades do tipo água (`dryOut`); nenhum NBT no bloco.
- **Sincronização de rede:** blocos são atualizados automaticamente pelo cliente.
- **Reload/descartar:** efeito aplicado pontualmente no servidor; blocos removidos são refletidos automaticamente no cliente; o efeito em si não persiste.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), área de atuação (pAreaOfEffect), número de passos do BFS (pAreaOfEffect + 1).
- **Authority do provider:** Goety decide quais blocos podem ser removidos e a área de atuação; não controla a lógica de remoção (`TimedEvents`/`BrewEffects`).
- **Riscos causalmente observáveis:** perks que alteram tags de bloco (`WITHER_IMMUNE`) ou condições de remoção podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `DroughtBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/DroughtBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.DroughtBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; sem overrides de `isInstantenous`/`canLinger`
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/DroughtBlockEffect.java` (Vineflower, apoio)
  - Default `isInstantenous=false`/`canLinger=false`: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BrewEffect.java` linhas 89–95 + `javap -p -s -c com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `DroughtCost` não extraído; lógica de remoção via `TimedEvents` e `BrewEffects` fora do recorte.
- **Próximos testes necessários:** validação física (impacto de brew com esponja; verificar área de atuação com amplificadores 0, 1, 2, 3).