# Goety 3.2.3 — `transpose_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `transpose` — efeito de brew registrado em `BrewEffects` via construtor `TransposeBrewEffect()` com ingrediente `Items.POPPED_CHORUS_FRUIT`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de bloco ou aplicação em esfera.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~591): `this.register(new TransposeBrewEffect(), Items.POPPED_CHORUS_FRUIT);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** aplicação em bloco via `applyBlockEffect`; entidades dentro da esfera são teleportadas para a posição do bloco.
- **Condições e filtros de alvo:**\n  - Executa no nível (`Level`).\n  - Para cada posição no raio (sphere) ao redor do bloco:\n    - Pega entidades da classe `Entity` dentro da AABB.\n    - Se entidade for `ItemEntity` ou `LivingEntity`, tenta teleportá-la.\n    - Verifica evento `EventHooks.onEnderTeleport` para LivingEntity; se cancelado, quebra o loop.\n    - Teleporta com `entity.teleportTo(pPos.getX(), pPos.getY() + 1, pPos.getZ())`.\n    - Dispara `GameEvent.TELEPORT` e toca som `SoundEvents.ENDERMAN_TELEPORT` (se não silencioso).\n    - Transmite evento `byte 46` para o nível.\n- **Resultado se condição falhar:** se o evento EnderEntity for cancelado, para o loop atual mas continua para posições restantes.

## Efeitos primários e secundários

- **Efeito principal:** teletransposição de entidades (itens e LivingEntidades) para a posição do bloco alvo.\n  - Área: esfera ao redor do bloco com raio `pAreaOfEffect + 4`.\n  - Cada entidade dentro da AABB da posição da esfera tenta teleportar.\n- **Efeitos secundários:** partículas e sons de teletransposição (som de Enderman) são reproduzidos; `GameEvent.TELEPORT` é disparado.\n- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = consumo do brew ou aplicação de bloco; efeito aplicado = teletransposição das entidades encontradas na esfera.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `transpose` (prefixo de registro `effect.goety.transpose`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.TransposeCost.get()` — valor padrão **25** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** não aplicável (construtor sem parâmetros de capacity).
- **Categoria:** `MobEffectCategory.BENEFICIAL` (benéfico).
- **Cor do efeito:** `2818424` (0x2AFB18) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pelo bloco/registro.
- **Alcance:** aplicação em bloco (sphere ao redor).
- **Tipo de alvo:** entidades dentro da área de efeito (ItemEntity, LivingEntity).
- **Dano/tipo de dano:** N/A — não causa dano direto.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** esfera raio `pAreaOfEffect + 4`; cada posição da esfera processa entidades; loop sobre `Direction.values()` implicitamente via getSpherePos.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.TransposeBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `TransposeBrewEffect()` chama `super("transpose", (Integer)BrewConfig.TransposeCost.get(), MobEffectCategory.BENEFICIAL, 2818424)`.
- **Método principal:** `applyBlockEffect(Level pLevel, BlockPos pPos, LivingEntity pSource, int pAmplifier, int pAreaOfEffect)`:\n  - Loop sobre posições `getSpherePos(pPos, pAreaOfEffect + 4)` (esfera ao redor do bloco).\n  - Para cada posição, pega entidades da classe `Entity` dentro da AABB.\n  - Se entidade for LivingEntity, verifica `EventHooks.onEnderTeleport(livingEntity, pPos.getX(), pPos.getY() + 1, pPos.getZ())`; se cancelado, `break`.\n  - Teleport via `entity.teleportTo(pPos.getX(), pPos.getY() + 1, pPos.getZ())`.\n  - Dispara `GameEvent.TELEPORT` e toca som `SoundEvents.ENDERMAN_TELEPORT`.\n- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.TransposeCost`; `Items.POPPED_CHORUS_FRUIT` como ingrediente catalisador; `EventHooks.onEnderTeleport` para compatibilidade.
- **Callsites relevantes:** consumo/aplicação de brew → `TransposeBrewEffectInstance` aplica efeito → `TransposeBrewEffect.applyBlockEffect` → teletransposição de entidades na esfera.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc \"transpose\"`, `getstatic BrewConfig.TransposeCost`, `checkcast Integer`, `intValue`, `getstatic MobEffectCategory.BENEFICIAL`, `ldc 2818424`, `invokespecial BrewEffect(...)`, `return`.\n  - `applyBlockEffect`: loop sobre `getSpherePos`, `pLevel.getEntitiesOfClass(Entity.class, AABB)`, `instanceof LivingEntity`, `EventHooks.onEnderTeleport`, `entity.teleportTo`, `GameEvent.TELEPORT`, `playSound`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew ou aplicar bloco).
- **Target:** Entidades (ItemEntity, LivingEntity) dentro da esfera ao redor do bloco alvo.
- **Atribuição de dano/NBT:** nenhum dano; apenas teletransposição da entidade para nova posição.
- **Sincronização de rede:** teletransposição executada no servidor; entidades são sincronizadas automaticamente.
- **Reload/descartar:** teletransposição imediata; sem persistência após aplicação.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (25), raio da esfera (pAreaOfEffect + 4), condição de EnderEntity cancelado, quais entidades são afetadas.
- **Authority do provider:** Goety é a autoridade sobre o evento `onEnderTeleport` e a lógica de teletransposição.
- **Riscos causalmente observáveis:** perks que interceptam `EnderEntity` ou alteram teletransposição podem bloquear ou redirecionar o efeito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `TransposeBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `TransposeBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.TransposeBrewEffect` — confere assinaturas e offsets (confirmado: construtor sem parâmetros, applyBlockEffect `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V`)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/TransposeBrewEffect.java`\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento de cancelamento do evento `onEnderTeleport` não testado; interação com outras entidades não verificado.\n- **Próximos testes necessários:** validação física em ambiente modpack (aplicar brew transpose, verificar teletransposição de entidades); teste com diferentes raios (pAreaOfEffect) e amplificadores.