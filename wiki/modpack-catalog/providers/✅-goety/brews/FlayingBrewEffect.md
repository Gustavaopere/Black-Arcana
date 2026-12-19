# Goety 3.2.3 — `flaying_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `flaying` — efeito de brew registrado em `BrewEffects` via construtor `FlayingBrewEffect()` com ingrediente `Items.LEATHER`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de poção/brew ou consumo de bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~430): `this.register(new FlayingBrewEffect(), Items.LEATHER);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**
  - Executa somente no servidor: `!pTarget.level().isClientSide`.
  - Verifica se alvo é `Animal`: `pTarget instanceof Animal`.
  - Para cada iteração (`i < pAmplifier + 1`), rola para soltar itens via loot table do animal.
  - Constrói contexto de loot usando `MobUtil.createLootContext(damageSource, animal).withLuck(pAmplifier)`.
  - Se o item solto não tiver componente de FOOD e o animal sofrer dano (`animal.hurt(damageSource, maxHealth / 4)`), a itemStack conta 1 e é droppada via `ItemHelper.itemEntityDrop`.
  - O item droppado tem `setDefaultPickUpDelay()` aplicado e é adicionado ao nível como `ItemEntity`.

## Efeitos primários e secundários

- **Efeito principal:** faz animais soltar itens quando "degolados" pelo brew flaying.
  - Loop: `for (int i = 0; i < pAmplifier + 1; i++)` itera `amplifier + 1` vezes.
  - Cada iteração sorteia itens da loot table do animal.
  - Itens sem componente de FOOD e que passam no teste de dano são droppados.
  - Cada item droppado ganha atraso de coleta padrão.
- **Efeitos secundários:** dano aplicado ao animal (`animal.getMaxHealth() / 4.0F`) se o item for solto; não causa efeito de status além do dano direto.
- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = golpe/impacto do brew; efeito aplicado = animal solta itens e toma dano conforme sorteio.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `flaying` (prefixo de registro `effect.goety.flaying`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.FlayingCost.get()` — valor padrão **25** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** não aplicável (construtor sem capacityExtra; valor -1 implícito ou default do BrewEffect).
- **Categoria:** `MobEffectCategory.BENEFICIAL` (benéfico).
- **Cor do efeito:** `10373418` (0x63BE7E) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** toque/consumo (bebida).
- **Tipo de alvo:** Animal (verificado via `instanceof Animal`).
- **Dano/tipo de dano:** causa dano de `maxHealth / 4.0F` ao animal se item for droppado; dano indireto via soltar itens.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0-255) controla número de iterações de soltar itens (amplifier + 1 itens máximos).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.FlayingBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `FlayingBrewEffect()` chama `super("flaying", (Integer)BrewConfig.FlayingCost.get(), MobEffectCategory.BENEFICIAL, 10373418)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:
  - Verifica `!pTarget.level().isClientSide && pTarget instanceof Animal`.
  - Loop `i < pAmplifier + 1` para soltar itens via loot table.
  - `MobUtil.createLootContext` + `withLuck(pAmplifier)` para contexto de sorteio.
  - `loottable.getRandomItems(ctx)` para obter itens soltos.
  - `animal.hurt(damageSource, maxHealth / 4.0F)` para aplicar dano.
  - `ItemHelper.itemEntityDrop` para droppar item.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.FlayingCost`; `Items.LEATHER` como ingrediente catalisador.
- **Callsites relevantes:** consumo de brew → `FlayingBrewEffectInstance` aplica efeito → `FlayingBrewEffect.applyEntityEffect` → soltar itens via loot table.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc "flaying"`, `getstatic BrewConfig.FlayingCost`, `checkcast Integer`, `intValue`, `getstatic MobEffectCategory.BENEFICIAL`, `ldc 10373418`, `invokespecial BrewEffect(...)`, `return`.
  - `applyEntityEffect`: `aload_1.level().isClientSide`, `ifne` (skip se cliente), `aload_1 instanceof Animal`, `ifne` (continua se for animal), `aload_4`, `ldc 1`, `iadd`, `istore`, loop `for`, `getServer()`, `getLootTable()`, `MobUtil.createLootContext`, `withLuck`, `create(LootContextParamSets.ENTITY)`, `getRandomItems`, `iterator`, nextItem, verificar `!hasFood`, `hurt`, `itemEntityDrop`, `addFreshEntity`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** Animal alvo (não cliente).
- **Atribuição de dano/NBT:** dano direto (`maxHealth / 4`) e soltar itens; NBT do animal pode ser alterado se item consumido.
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; droppados de itens são entidades mundiais completas.
- **Reload/descartar:** itens droppados persistem enquanto o mundo durar; o efeito não tem persistência após aplicação.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (25), raio/quantidade de itens droppados (amplifier + 1), chance de droppado (via sorteio de loot table).
- **Authority do provider:** Goety é a autoridade sobre quais animais são afetados e a tabela de loot usada.
- **Riscos causalmente observáveis:** perks que alteram IA de animal ou comportamento de soltar itens podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `FlayingBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma presença de `FlayingBrewEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.FlayingBrewEffect` — confere assinaturas e offsets (confirmado: construtor sem parâmetros, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)
  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/FlayingBrewEffect.java`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** comportamento de diferentes tipos de animal não investigado; interação com perks que alteram loot table não testada.
- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew flaying, verificar se animal solta itens e toma dano); teste com diferentes amplificadores; verificação de compatibilidade com outros brews que afetam animais.
