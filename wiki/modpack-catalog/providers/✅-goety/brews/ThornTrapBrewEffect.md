# Goety 3.2.3 — `thorn_trap_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `thorn_trap` — efeito de brew registrado em `BrewEffects` via construtor `ThornTrapBrewEffect(int soulCost)` com ingrediente `Items.ROSE_BUSH`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de poção/brew ou consumo de bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~590): `this.register(new ThornTrapBrewEffect((Integer)BrewConfig.ThornTrapCost.get()), Items.ROSE_BUSH);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** NÃO VERIFICADO — a classe não sobrescreve `canLinger()`; valor herdado de `BrewEffect` não confirmado neste recorte.
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**\n  - Loop sobre todas as direções horizontais (`Direction.values()` com `direction.getAxis().isHorizontal()`).\n  - Para cada direção horizontal (Norte, Sul, Leste, Oeste):\n    - Calcula posição relativa ao alvo (`pTarget.blockPosition().relative(direction)`).\n    - Desc para o chão com `BlockFinder.moveBlockDownToGround(level, blockPos)`.\n    - Verifica se `ModBlocks.MAGIC_THORN.defaultBlockState().canSurvive(level, blockPos1)`.\n    - Se pode sobreviver, para `i < pAmplifier + 1`:\n      - Verifica se posição é ar ou `BlockFinder.canBeReplaced`.\n      - Se sim, posiciona `MAGIC_THORN` no bloco.
- **Resultado se condição falhar:** espinhos não são posicionados (canSurvive falhou, posição não é ar/substituível).

## Efeitos primários e secundários

- **Efeito principal:** posiciona espinhos mágicos (MAGIC_THORN) horizontalmente ao redor do alvo.\n  - Direções: Norte, Sul, Leste, Oeste (4 horizontais).\n  - Altura: `pAmplifier + 1` blocos por direção (empilhados verticalmente).\n  - Altura descida ao chão: `BlockFinder.moveBlockDownToGround` (procura o chão abaixo da posição relativa).
- **Efeitos secundários:** os espinhos posicionados são do tipo `MAGIC_THORN` (bloco do Goety que pode causar dano a entidades que os tocam — comportamento do bloco documentado separadamente).
- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = impacto/consumo do brew; efeito aplicado = posicionamento de espinhos mágicos conforme loops.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `thorn_trap` (prefixo de registro `effect.goety.thorn_trap`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.ThornTrapCost.get()` — valor padrão **50** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** não aplicável (construtor com apenas soulCost).
- **Categoria:** `MobEffectCategory.HARMFUL` (prejudicial).
- **Cor do efeito:** `5076550` (0x4D6F66) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** 1 bloco horizontal ao redor do alvo (direções N/S/L/O).
- **Tipo de alvo:** LivingEntity e blocos ao redor.
- **Dano/tipo de dano:** N/A (efeito em si não causa dano; o bloco MAGIC_THORN posicionado pode causar dano, documentado separadamente).
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0-255) controla altura da pilha de espinhos por direção (`amplifier + 1` blocos).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.ThornTrapBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `ThornTrapBrewEffect(int soulCost)` chama `super("thorn_trap", soulCost, MobEffectCategory.HARMFUL, 5076550)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:\n  - Loop `Direction.values()` com filtro `isHorizontal()`.\n  - Para cada direção: `blockPos = pTarget.blockPosition().relative(direction)`; `blockPos1 = BlockPos.containing(x, moveBlockDownToGround(level, blockPos), z)`.\n  - Se `MAGIC_THORN.canSurvive(level, blockPos1)`, loop `i < pAmplifier + 1` posicionando espinhos verticalmente.\n  - Posiciona apenas se posição é ar ou pode ser substituída.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.ThornTrapCost`; `Items.ROSE_BUSH` como ingrediente catalisador; `ModBlocks.MAGIC_THORN` (bloco do Goety); `BlockFinder` (utilitário para descida ao chão).
- **Callsites relevantes:** consumo de brew → `ThornTrapBrewEffectInstance` aplica efeito → `ThornTrapBrewEffect.applyEntityEffect` → posicionamento de espinhos mágicos.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc \"thorn_trap\"`, `iload_1`, `getstatic MobEffectCategory.HARMFUL`, `ldc 5076550`, `invokespecial BrewEffect(...)`, `return`.\n  - `applyEntityEffect`: `Direction.values()`, `isHorizontal()`, `relative(direction)`, `moveBlockDownToGround`, `canSurvive`, `loop i < pAmplifier+1`, `isAir`, `canBeReplaced`, `setBlockAndUpdate`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** LivingEntity alvo e blocos ao redor (horizontal).
- **Atribuição de dano/NBT:** nenhum dano direto; posiciona blocos MAGIC_THORN no mundo.
- **Sincronização de rede:** posicionamento de blocos é sincronizado automaticamente.
- **Reload/descartar:** espinhos persistem no mundo até serem removidos; efeito não tem persistência após aplicação.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (50), altura da pilha (amplifier + 1), direções consideradas (apenas horizontais), condição de posicionamento (canSurvive/isAir/canBeReplaced).
- **Authority do provider:** Goety é a autoridade sobre o bloco MAGIC_THORN e as condições de posicionamento.
- **Riscos causalmente observáveis:** perks que alteram posicionamento de blocos ou comportamento do MAGIC_THORN podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `ThornTrapBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `ThornTrapBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.ThornTrapBrewEffect` — confere assinaturas e offsets (confirmado: construtor `(I)V`, isInstantenous `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`; `canLinger` não sobrescrito)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/ThornTrapBrewEffect.java`\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento do bloco MAGIC_THORN (dano a entidades) não documentado neste recorte; interação com perks não testada.\n- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew thorn_trap, verificar posicionamento de espinhos); teste com diferentes amplificadores; documentação separada do bloco MAGIC_THORN.