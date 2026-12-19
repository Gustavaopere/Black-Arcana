# Goety 3.2.3 — `pulverize_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `pulverize` — efeito de bloco registrado em `BrewEffects` via construtor `PulverizeBlockEffect()` com ingrediente `Items.IRON_BLOCK`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new PulverizeBlockEffect(), Items.IRON_BLOCK);` — `BrewEffects.java` linha 336.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect`.
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Percorre `getSpherePos(pPos, pAreaOfEffect + 3)` (esfera com raio `pAreaOfEffect + 3`).
  2. Para cada posição, chama `new PulverizeSpell().pulverize(serverLevel, pSource, blockPos)`.
- **Resultado se condição falhar:** nenhum bloco é processado; efeito não aplicado.

## Efeitos primários e secundários

- **Efeito principal:** pulveriza blocos na esfera de `(pAreaOfEffect + 3)` ao redor do ponto de impacto, usando `PulverizeSpell`.
- **Efeitos secundários:** nenhum efeito direto em entidades; apenas pulverização de blocos.
- **Área de atuação:** esfera de raio `(pAreaOfEffect + 3)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos na esfera definida.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `pulverize`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.PulverizeCost.get()` — default **25** (range [1, Integer.MAX_VALUE], `.defineInRange(\"pulverizeCost\", 25, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** 0 (construtor sem capacidade extra).
- **Categoria:** `MobEffectCategory.NEUTRAL`.
- **Cor:** `12248627` (0xBCE7EB).
- **Duração:** N/A — efeito de bloco pontual.
- **Alcance:** esfera de raio `(pAreaOfEffect + 3)` ao redor do ponto de impacto.
- **Tipo de alvo:** blocos na esfera definida.
- **Dano/tipo de dano:** N/A — nenhum.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) não altera o comportamento; `pAreaOfEffect` controla o raio da esfera (+3).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.PulverizeBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `PulverizeBlockEffect()` → `super(\"pulverize\", (Integer)BrewConfig.PulverizeCost.get(), 2, MobEffectCategory.NEUTRAL, 12248627)`; descriptor bytecode `()V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `PulverizeBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew).
- **Target:** blocos na esfera de raio `(pAreaOfEffect + 3)`.
- **Atribuição de dano/NBT:** nenhum dano; pulverização de blocos; sem NBT próprio.
- **Sincronização de rede:** atualizações de bloco no servidor refletidas automaticamente no cliente.
- **Reload/descartar:** efeito de bloco pontual; não persiste além da execução de `applyBlockEffect`.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost (via config), raio da esfera (`pAreaOfEffect + 3`), capacidade de pulverização (implícita no `PulverizeSpell`).
- **Authority do provider:** Goety decide custo e condições de pulverização; não controla lógica de `PulverizeSpell` do Minecraft.
- **Riscos causally observáveis:** alterações em `PulverizeSpell` ou `getSpherePos` podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `PulverizeBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/PulverizeBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.PulverizeBlockEffect` — construtor `()V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/PulverizeBlockEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `PulverizeCost` extraído de `BrewConfig.java` linha 252.
- **Próximos testes necessários:** validação física (impacto de brew com ferro); verificar pulverização de blocos e efeitos no `PulverizeSpell`.