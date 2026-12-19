# Goety 3.2.3 — `blind_jump_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `blind_jump` — efeito de brew registrado em `BrewEffects` via construtor `BlindJumpBrewEffect(soulCost)` com ingrediente `Items.CHORUS_FRUIT`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de poção/brew ou consumo de bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~376): `this.register(new BlindJumpBrewEffect((Integer)BrewConfig.BlindJumpCost.get()), Items.CHORUS_FRUIT);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**
  - Só executa no servidor: `!pTarget.level().isClientSide`.
  - Loop de até 128 tentativas de teleportação aleatória.
  - Cada tentativa: `d = pAmplifier + 1`; alvo sorteado dentro de raio `16.0 * d` em X/Z e `16 * d` em Y (clampado pelos limites do mundo).
  - Evento `EventHooks.onEnderTeleport(pTarget, d0, d1, d2)` — se cancelado, interrompe o loop.
  - Teleportação ocorre se `pTarget.randomTeleport(x, y, z, true)` tiver sucesso; caso contrário, continua para próxima tentativa.
- **Resultado se condição falhar:** se não houver tentativa válida entre as 128, o alvo permanece no local.

## Efeitos primários e secundários

- **Efeito principal:** teleportação aleatória do alvo (blind jump).
  - Amostra de posição: `d0 = pTarget.getX() + (random.nextDouble() - 0.5) * (16.0 * d)`; `d1 = clamp(pTarget.getY() + (random.nextInt(16 * d) - 8.0 * d), minBuildHeight, minBuildHeight + logicalHeight - 1)`; `d2 = pTarget.getZ() + (random.nextDouble() - 0.5) * (16.0 * d)`.
  - Loop máximo: 128 iterações.
  - Evento `EnderEntity` permite cancelamento por outros mods.
  - Ao sucesso: dispara `GameEvent.TELEPORT`, toca som `SoundEvents.ENDERMAN_TELEPORT` (se não silencioso).
- **Efeitos secundários:** nenhum efeito além da teleportação; amplificador aumenta o raio da amostra.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `blind_jump` (prefixo de registro `effect.goety.blind_jump`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.BlindJumpCost.get()` — valor padrão **10** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** não aplicável (construtor com apenas soulCost).
- **Categoria:** `MobEffectCategory.BENEFICIAL` (benéfico).
- **Cor do efeito:** `16713305` (0xFFB4E9) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** toque/consumo (bebida).
- **Tipo de alvo:** LivingEntity.
- **Dano/tipo de dano:** N/A — não causa dano direto.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0-255) controla o raio de salto (16 * (amplifier + 1) blocos); loop de 128 tentativas.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.BlindJumpBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `BlindJumpBrewEffect(int soulCost)` chama `super("blind_jump", soulCost, MobEffectCategory.BENEFICIAL, 16713305)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:
  - Verifica `!pTarget.level().isClientSide`.
  - Loop de 128 tentativas com sorteio de posição aleatória em raio crescente com amplifier.
  - `EventHooks.onEnderTeleport` para compatibilidade com outros mods.
  - `pTarget.randomTeleport(x, y, z, true)` efetua o teleport.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.BlindJumpCost` (configuração de custo).
- **Callsites relevantes:** consumo de brew → `BlindJumpBrewEffectInstance` aplica efeito → `BlindJumpBrewEffect.applyEntityEffect` → teleporte aleatório.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc "blind_jump"`, `iload_1`, `getstatic MobEffectCategory.BENEFICIAL`, `ldc 16713305`, `invokespecial BrewEffect(...)`, `return`.
  - `applyEntityEffect`: `aload_1.level().isClientSide` → `ifne` (skip se cliente); `iconst_0`, `sipush 128`, `if_icmpge` (fim do loop); sorteio via `getRandom().nextDouble()`/`nextInt()`, `Mth.clamp`, `EventHooks.onEnderTeleport`, `randomTeleport`, `gameEvent`, `playSound`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** LivingEntity alvo (apenas servidor).
- **Atribuição de dano/NBT:** nenhum dano direto; apenas teleportação.
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; a teleportação é executada no servidor e sincronizada com o cliente automaticamente.
- **Reload/descartar:** a teleportação é imediata; sem persistência.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (10), raio do salto (amplifier + 1), número máximo de tentativas (128).
- **Authority do provider:** Goety é a autoridade sobre o evento `onEnderTeleport` e a lógica de teleporte.
- **Riscos causalmente observáveis:** perks que interceptam `EnderEntity` ou alteram teleporte podem bloquear ou redirecionar o salto; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `BlindJumpBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma presença de `BlindJumpBrewEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.BlindJumpBrewEffect` — confere assinaturas e offsets (confirmado: construtor `(I)V`, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)
  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BlindJumpBrewEffect.java`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** comportamento de cancelamento do evento `onEnderTeleport` não testado; comportamento em clientes não-client-side não verificado.
- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew blind_jump, verificar teleporte aleatório); teste com diferentes amplificadores; verificação de cancelamento de teleporte por outros mods.
