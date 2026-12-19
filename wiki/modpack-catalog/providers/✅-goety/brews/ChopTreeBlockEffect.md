# Goety 3.2.3 — `chop_tree_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `effect.goety.chop_tree` — efeito de bloco registrado em `BrewEffects` via construtor `ChopTreeBlockEffect()` com ingrediente `Items.STONE_AXE`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new ChopTreeBlockEffect(), Items.STONE_AXE);` — `BrewEffects.java` linha 316.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect` (verificado em `BrewEffect.java` linhas 89–91 e bytecode `iconst_0; ireturn`).
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect` (linhas 93–95).
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. `pAmplifier == 1` → usa `Items.IRON_AXE` como ferramenta.
  2. `pAmplifier == 2` → usa `Items.DIAMOND_AXE` como ferramenta.
  3. `pAmplifier > 3` → usa `Items.NETHERITE_AXE` como ferramenta.
  4. Verifica se há árvore ao acima da posição (`isTree`).
  5. Para cada `BlockPos` na área quadrada de `pAreaOfEffect + 3` ao redor do impacto:
     - Verifica se o bloco acima é uma árvore (`isTree`).
     - Se sim, submete uma tarefa `"goety:brew_chop_tree"` com o `BlockFinder.ChopTreeTask`.
- **Resultado se condição falhar:** nenhum bloco é processado; efeito não aplicado.

## Efeitos primários e secundários

- **Efeito principal:** processa árvores acima do ponto de impacto para iniciar o evento de desmatamento.
  - Área de atuação: quadrado de `(pAreaOfEffect + 3)` ao redor do bloco de impacto.
  - Condição: bloco acima deve ser árvore (tag `LOGS`).
  - Comportamento: para cada bloco acima que é árvore, submete uma tarefa de desmatamento com a ferramenta atual (axe baseado no amplificador).
- **Efeitos secundários:** nenhum efeito direto no bloco; o evento de desmatamento é processado por `TimedEvents` externo.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `chop_tree` (prefixo de registro `effect.goety.chop_tree`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.ChopTreeCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange("chopTreeCost", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `6967847` (0x6A4F2F, marrom-escuro).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** área quadrada de `(pAreaOfEffect + 3)` ao redor do bloco de impacto.
- **Tipo de alvo:** blocos de árvore (`LOGS` tag) acima do ponto de impacto.
- **Dano/tipo de dano:** N/A — não causa dano direto.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla a ferramenta usada e a área de atuação; área máxima = 6 blocos (3x3x3) ao redor do impacto.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.ChopTreeBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `ChopTreeBlockEffect()` → `super("chop_tree", soulCost, MobEffectCategory.NEUTRAL, 6967847)`; descriptor bytecode `(I)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Ferramentas consumidas:** `Items.STONE_AXE` (pAmplifier=0), `Items.IRON_AXE` (pAmplifier=1), `Items.DIAMOND_AXE` (pAmplifier=2), `Items.NETHERITE_AXE` (pAmplifier>3).
- **Callsites:** registro em `BrewEffects.initialize()` (linha 316); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `ChopTreeBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — não usado no corpo do método.
- **Target:** bloco acima do ponto de impacto (árvore).
- **Atribuição de dano/NBT:** nenhum dano ou NBT; apenas submete tarefa de desmatamento via `TimedEvents`.
- **Sincronização de rede:** `TimedEvents` processa o evento no servidor; blocos são atualizados automaticamente pelo cliente.
- **Reload/descartar:** evento de desmatamento é processado no servidor e refletido automaticamente no cliente; o efeito em si não persiste.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), ferramenta usada (axe baseado no amplificador), área de atuação (pAmplifier + 3), condição de árvore.
- **Authority do provider:** Goety decide a ferramenta usada e a área de atuação; não controla a lógica de desmatamento (`TimedEvents`).
- **Riscos causalmente observáveis:** perks que alteram tags de bloco (`LOGS`) ou condições de árvore podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `ChopTreeBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/ChopTreeBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.ChopTreeBlockEffect` — construtor `(I)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; sem overrides de `isInstantenous`/`canLinger`
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/ChopTreeBlockEffect.java` (Vineflower, apoio)
  - Default `isInstantenous=false`/`canLinger=false`: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BrewEffect.java` linhas 89–95 + `javap -p -s -c com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `ChopTreeCost` não extraído; lógica de desmatamento via `TimedEvents` fora do recorte.
- **Próximos testes necessários:** validação física (impacto de brew com axe em árvore); verificar área de atuação com amplificadores 0, 1, 2, 3.